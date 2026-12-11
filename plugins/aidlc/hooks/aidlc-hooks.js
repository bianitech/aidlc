#!/usr/bin/env node
// AIDLC plugin hooks. Usage: node aidlc-hooks.js <session-start|pre-tool-use|post-tool-use|stop>
// Reads JSON input from stdin, prints JSON output to stdout. Any error → exit 0 silently so the session is never blocked.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const __dirname = path.dirname(fileURLToPath(import.meta.url));

const DOC_EXT = new Set(['.md', '.mdx', '.txt']);
const EDIT_TOOLS = new Set(['Write', 'Edit', 'MultiEdit', 'NotebookEdit']);

const norm = (p) => String(p || '').replace(/\\/g, '/');
const out = (obj) => process.stdout.write(JSON.stringify(obj));

// Steering of the open repo: { abs, files }, or null if the repo has no steering directory.
function steeringInfo(cwd) {
  if (!cwd) return null;
  let rel = 'docs/steerings';
  try {
    const m = fs.readFileSync(path.join(cwd, 'aidlc.config.yml'), 'utf8').match(/^steering_dir:\s*["']?([^\s"'#]+)/m);
    if (m) rel = m[1];
  } catch (_) { /* no config → default */ }
  const abs = norm(path.resolve(cwd, rel)).replace(/\/$/, '');
  if (!fs.existsSync(abs)) return null;
  const files = [];
  for (const d of fs.readdirSync(abs, { withFileTypes: true })) {
    if (d.isFile() && d.name.endsWith('.md')) files.push(`${abs}/${d.name}`);
    else if (d.isDirectory()) {
      for (const f of fs.readdirSync(path.join(abs, d.name))) if (f.endsWith('.md')) files.push(`${abs}/${d.name}/${f}`);
    }
  }
  return { abs, files };
}

const STEERING_RULE =
  'Before analyzing, designing, choosing a solution or editing code for the project, you MUST read steering, even for small changes, ' +
  'following a mockup or Vibe code. Do not judge a request as "small" to skip it.';

const STEERING_READ =
  'The entry point is `{project}/product.md` (determine the project from overview.md); read the other steering files of the project per ' +
  'Section 0 (Steering Map) of product.md — when writing or changing code, always read both `tech.md` and `structure.md`.';

// Inject the AIDLC rules + steering (overview.md, file list) once per session start/compact, not again on every prompt.
function sessionStart(input) {
  let text = fs.readFileSync(path.join(__dirname, 'session-context.md'), 'utf8');
  const info = steeringInfo(input.cwd);
  if (info) {
    const overviewPath = `${info.abs}/overview.md`;
    const overview = fs.existsSync(overviewPath) ? fs.readFileSync(overviewPath, 'utf8').slice(0, 8000) : '';
    const others = info.files.filter((f) => f !== overviewPath);
    text +=
      `\nThis repo has steering at \`${info.abs}\`.\n` +
      `AIDLC steering: ${STEERING_RULE} If the request is unrelated to the project's code/docs, ignore this.\n` +
      `${STEERING_READ} Existing steering files: ${others.join(', ') || '(none yet)'}\n` +
      (overview ? `\n--- ${overviewPath} ---\n${overview}\n` : '');
  }
  out({ hookSpecificOutput: { hookEventName: 'SessionStart', additionalContext: text } });
}

// Last guard: editing a code file in the repo while the session has not read steering → block once per session.
function preToolUse(input) {
  const info = steeringInfo(input.cwd);
  const ti = input.tool_input || {};
  const raw = ti.file_path || ti.notebook_path;
  if (!info || !raw || !input.session_id || !input.transcript_path) return;
  const file = norm(path.resolve(input.cwd, raw)).toLowerCase();
  if (DOC_EXT.has(path.extname(file)) || !file.startsWith(norm(path.resolve(input.cwd)).toLowerCase() + '/')) return;
  const marker = path.join(os.tmpdir(), `aidlc-steering-gate-${String(input.session_id).replace(/[^\w-]/g, '')}`);
  if (fs.existsSync(marker) || steeringRead(readTranscript(input.transcript_path), info)) return;
  fs.writeFileSync(marker, '');
  out({
    hookSpecificOutput: {
      hookEventName: 'PreToolUse',
      permissionDecision: 'deny',
      permissionDecisionReason:
        `AIDLC: steering has not been read. ${STEERING_RULE} Read ${info.abs}/overview.md. ${STEERING_READ} ` +
        `Existing steering files: ${info.files.join(', ')}. Re-check the solution against steering, then edit the code.`,
    },
  });
}

function postToolUse(input) {
  const file = norm(input.tool_input && input.tool_input.file_path);
  if (!/\/details\/[^/]+\/tasks\.md$/.test(file)) return;
  const specDir = file.replace(/\/details\/[^/]+\/tasks\.md$/, '');
  out({
    hookSpecificOutput: {
      hookEventName: 'PostToolUse',
      additionalContext:
        `AIDLC: just created ${file}. After the user approves tasks.md, if ${specDir}/testcases/ has no test cases ` +
        'for this scope → ask the user one short question: do they want to create test cases with the aidlc:testcase skill. ' +
        'Ask only once; do not ask again if the user declines.',
    },
  });
}

const RETRO_LOG_GUIDE = norm(path.join(__dirname, '..', 'skills', 'retro', 'references', 'log.md'));

function readTranscript(transcriptPath) {
  const entries = [];
  if (!fs.existsSync(transcriptPath)) return entries; // first turn: the transcript may not exist yet
  for (const l of fs.readFileSync(transcriptPath, 'utf8').split('\n')) {
    if (!l) continue;
    try { entries.push(JSON.parse(l)); } catch (_) { /* skip broken lines */ }
  }
  return entries;
}

// The session has a tool call (other than a file edit) touching the steering directory: Read, Grep, Glob, Bash cat...
function steeringRead(entries, info) {
  const dir = info.abs.toLowerCase();
  return entries.some((e) => toolUses(e).some((b) =>
    !EDIT_TOOLS.has(b.name) && JSON.stringify(b.input).replace(/\\+/g, '/').toLowerCase().includes(dir)));
}

const toolUses = (e) =>
  e.type === 'assistant' && e.message && Array.isArray(e.message.content)
    ? e.message.content.filter((b) => b.type === 'tool_use' && b.input)
    : [];

// Files written/edited: before and since the user's latest message.
function editedFiles(entries) {
  const isUserPrompt = (e) => {
    if (e.type !== 'user' || e.isMeta || !e.message) return false;
    const c = e.message.content;
    return typeof c === 'string' || (Array.isArray(c) && c.some((b) => b.type === 'text'));
  };
  let start = 0;
  for (let i = entries.length - 1; i >= 0; i--) if (isUserPrompt(entries[i])) { start = i + 1; break; }
  const collect = (list) => {
    const files = new Set();
    for (const e of list) {
      for (const b of toolUses(e)) {
        if (!EDIT_TOOLS.has(b.name)) continue;
        const f = norm(b.input.file_path || b.input.notebook_path);
        if (f) files.add(f);
      }
    }
    return files;
  };
  return { before: collect(entries.slice(0, start)), thisTurn: [...collect(entries.slice(start))] };
}

// The session used an output-producing aidlc skill (develop/spec/testcase/review) — via the Skill tool or a /aidlc:* command.
const AIDLC_SKILL = /^\/?aidlc:(?!retro\b)/;
function usedAidlcSkill(entries) {
  return entries.some((e) => {
    if (toolUses(e).some((b) => b.name === 'Skill' && AIDLC_SKILL.test(String(b.input.skill)))) return true;
    const c = e.type === 'user' && e.message && e.message.content;
    const m = typeof c === 'string' && c.match(/<command-name>([^<]+)<\/command-name>/);
    return !!m && AIDLC_SKILL.test(m[1]);
  });
}

function stop(input) {
  if (input.stop_hook_active || !input.transcript_path) return; // avoid loops
  const entries = readTranscript(input.transcript_path);
  const { before, thisTurn: files } = editedFiles(entries);
  if (!files.length) return;
  const sid = String(input.session_id || '').replace(/[^\w-]/g, '');
  const code = files.filter((f) => !DOC_EXT.has(path.extname(f).toLowerCase()));
  const tasks = [];
  // Suggest review once per session: marker keyed by session_id, like preToolUse.
  const reviewMarker = sid && path.join(os.tmpdir(), `aidlc-review-${sid}`);
  if (code.length && !(reviewMarker && fs.existsSync(reviewMarker))) {
    if (reviewMarker) fs.writeFileSync(reviewMarker, '');
    const list = code.slice(0, 10).join(', ') + (code.length > 10 ? ` (+${code.length - 10} file)` : '');
    tasks.push(
      `Review: this turn edited code: ${list}. ` +
      'If the change is significant (not just text/copy, a single config, rename, format, log/comment, typo, or a small isolated function): add one line suggesting a review with the aidlc:review skill ' +
      '(recommend opening a new session to avoid bias), and if the spec has no test cases for this part, suggest aidlc:testcase.'
    );
  }
  const info = code.length && steeringInfo(input.cwd);
  if (info && !steeringRead(entries, info)) {
    tasks.push(
      `Steering: this turn edited code but the whole session has not read steering (${info.abs}). ` +
      `Read ${RETRO_LOG_GUIDE} and write a steering-violation retro log (session ${String(input.session_id || 'unknown').slice(0, 8)}), without asking the user; ` +
      'then read the project\'s steering, re-check the changes just made and tell the user if anything contradicts steering.'
    );
  }
  // Retro only when this turn re-edits a file edited in an earlier turn — a sign the user asked to redo the output.
  if (files.some((f) => before.has(f)) && usedAidlcSkill(entries)) {
    tasks.push(
      'Retro: this turn re-edited a file edited earlier; if the user\'s latest message corrects, criticizes or asks to redo output (documents/code) produced by an aidlc skill ' +
      `→ read ${RETRO_LOG_GUIDE} and write a retro log (session ${String(input.session_id || 'unknown').slice(0, 8)}), without asking the user.`
    );
  }
  if (!tasks.length) return;
  out({
    decision: 'block',
    reason: `AIDLC: ${tasks.map((t, i) => `(${i + 1}) ${t}`).join(' ')} Skip any item that does not apply; if none applies → end immediately, say nothing more.`,
  });
}

const handlers = {
  'session-start': sessionStart, 'pre-tool-use': preToolUse,
  'post-tool-use': postToolUse, stop,
};

let raw = '';
process.stdin.on('data', (d) => { raw += d; });
process.stdin.on('end', () => {
  try {
    const handler = handlers[process.argv[2]];
    if (handler) handler(raw.trim() ? JSON.parse(raw) : {});
  } catch (_) { /* never block the session when the hook fails */ }
  process.exit(0);
});
