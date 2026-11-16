#!/usr/bin/env node
// AIDLC plugin hooks. Usage: node aidlc-hooks.js <session-start|post-tool-use|stop>
// Reads JSON input from stdin, prints JSON output to stdout. Any error → exit 0 silently so the session is never blocked.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const __dirname = path.dirname(fileURLToPath(import.meta.url));

const DOC_EXT = new Set(['.md', '.mdx', '.txt']);
const EDIT_TOOLS = new Set(['Write', 'Edit', 'MultiEdit', 'NotebookEdit']);

const norm = (p) => String(p || '').replace(/\\/g, '/');
const out = (obj) => process.stdout.write(JSON.stringify(obj));

function sessionStart() {
  const text = fs.readFileSync(path.join(__dirname, 'session-context.md'), 'utf8');
  out({ hookSpecificOutput: { hookEventName: 'SessionStart', additionalContext: text } });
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
  for (const l of fs.readFileSync(transcriptPath, 'utf8').split('\n')) {
    if (!l) continue;
    try { entries.push(JSON.parse(l)); } catch (_) { /* skip broken lines */ }
  }
  return entries;
}

const toolUses = (e) =>
  e.type === 'assistant' && e.message && Array.isArray(e.message.content)
    ? e.message.content.filter((b) => b.type === 'tool_use' && b.input)
    : [];

// Files written/edited since the user's latest message.
function filesEditedThisTurn(entries) {
  const isUserPrompt = (e) => {
    if (e.type !== 'user' || e.isMeta || !e.message) return false;
    const c = e.message.content;
    return typeof c === 'string' || (Array.isArray(c) && c.some((b) => b.type === 'text'));
  };
  let start = 0;
  for (let i = entries.length - 1; i >= 0; i--) if (isUserPrompt(entries[i])) { start = i + 1; break; }
  const files = new Set();
  for (const e of entries.slice(start)) {
    for (const b of toolUses(e)) {
      if (!EDIT_TOOLS.has(b.name)) continue;
      const f = norm(b.input.file_path || b.input.notebook_path);
      if (f) files.add(f);
    }
  }
  return [...files];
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
  const files = filesEditedThisTurn(entries);
  if (!files.length) return;
  const code = files.filter((f) => !DOC_EXT.has(path.extname(f).toLowerCase()));
  const tasks = [];
  if (code.length) {
    const list = code.slice(0, 10).join(', ') + (code.length > 10 ? ` (+${code.length - 10} file)` : '');
    tasks.push(
      `Review: this turn edited code: ${list}. ` +
      'If the change is significant (not just text/copy, a single config, rename, format, log/comment, typo, or a small isolated function) ' +
      'and in this session it has not been suggested yet or the user has not declined: add one line suggesting a review with the aidlc:review skill ' +
      '(recommend opening a new session to avoid bias), and if the spec has no test cases for this part, suggest aidlc:testcase.'
    );
  }
  if (usedAidlcSkill(entries)) {
    tasks.push(
      'Retro: if the user\'s latest message corrects, criticizes or asks to redo output (documents/code) produced by an aidlc skill ' +
      `→ read ${RETRO_LOG_GUIDE} and write a retro log (session ${String(input.session_id || 'unknown').slice(0, 8)}), without asking the user.`
    );
  }
  if (!tasks.length) return;
  out({
    decision: 'block',
    reason: `AIDLC: ${tasks.map((t, i) => `(${i + 1}) ${t}`).join(' ')} Skip any item that does not apply; if none applies → end immediately, say nothing more.`,
  });
}

const handlers = { 'session-start': sessionStart, 'post-tool-use': postToolUse, stop };

let raw = '';
process.stdin.on('data', (d) => { raw += d; });
process.stdin.on('end', () => {
  try {
    const handler = handlers[process.argv[2]];
    if (handler) handler(raw.trim() ? JSON.parse(raw) : {});
  } catch (_) { /* never block the session when the hook fails */ }
  process.exit(0);
});
