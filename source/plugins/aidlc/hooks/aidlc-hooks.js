#!/usr/bin/env node
// AIDLC plugin hooks. Usage: node aidlc-hooks.js <session-start|pre-tool-use|post-tool-use|stop>
// Đọc JSON input từ stdin, in JSON output ra stdout. Lỗi bất kỳ → exit 0 im lặng để không chặn phiên.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const __dirname = path.dirname(fileURLToPath(import.meta.url));

const DOC_EXT = new Set(['.md', '.mdx', '.txt']);
const EDIT_TOOLS = new Set(['Write', 'Edit', 'MultiEdit', 'NotebookEdit']);

const norm = (p) => String(p || '').replace(/\\/g, '/');
const out = (obj) => process.stdout.write(JSON.stringify(obj));

// Steering của repo đang mở: { abs, files } hoặc null nếu repo không có thư mục steering.
function steeringInfo(cwd) {
  if (!cwd) return null;
  let rel = 'docs/steerings';
  try {
    const m = fs.readFileSync(path.join(cwd, 'aidlc.config.yml'), 'utf8').match(/^steering_dir:\s*["']?([^\s"'#]+)/m);
    if (m) rel = m[1];
  } catch (_) { /* không có config → mặc định */ }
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
  'Trước khi phân tích, thiết kế, lên giải pháp hoặc sửa code cho dự án, PHẢI đọc steering, kể cả với thay đổi nhỏ, ' +
  'làm theo mockup hay Vibe code. Không được tự đánh giá là "nhỏ" để bỏ qua.';

const STEERING_READ =
  'Điểm vào là `{project}/product.md` (xác định project theo overview.md); file steering khác của project đọc theo ' +
  'Section 0 (Bản đồ steering) của product.md — có viết hoặc sửa code thì luôn đọc cả `tech.md` và `structure.md`.';

// Nạp quy tắc AIDLC + steering (overview.md, danh sách file) một lần mỗi lần mở phiên/compact, không chèn lại mỗi prompt.
function sessionStart(input) {
  let text = fs.readFileSync(path.join(__dirname, 'session-context.md'), 'utf8');
  const info = steeringInfo(input.cwd);
  if (info) {
    const overviewPath = `${info.abs}/overview.md`;
    const overview = fs.existsSync(overviewPath) ? fs.readFileSync(overviewPath, 'utf8').slice(0, 8000) : '';
    const others = info.files.filter((f) => f !== overviewPath);
    text +=
      `\nRepo này có steering tại \`${info.abs}\`.\n` +
      `AIDLC steering: ${STEERING_RULE} Yêu cầu không liên quan đến code/tài liệu của dự án thì bỏ qua.\n` +
      `${STEERING_READ} File steering hiện có: ${others.join(', ') || '(chưa có)'}\n` +
      (overview ? `\n--- ${overviewPath} ---\n${overview}\n` : '');
  }
  out({ hookSpecificOutput: { hookEventName: 'SessionStart', additionalContext: text } });
}

// Chốt chặn cuối: sửa file code trong repo khi phiên chưa đọc steering → chặn một lần mỗi phiên.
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
        `AIDLC: chưa đọc steering. ${STEERING_RULE} Đọc ${info.abs}/overview.md. ${STEERING_READ} ` +
        `File steering hiện có: ${info.files.join(', ')}. Rà lại giải pháp theo steering rồi mới sửa code.`,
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
        `AIDLC: vừa tạo ${file}. Sau khi user duyệt tasks.md, nếu ${specDir}/testcases/ chưa có test case ` +
        'cho phạm vi này → hỏi user một câu ngắn: có muốn tạo test case bằng skill aidlc:testcase không. ' +
        'Chỉ hỏi một lần, không hỏi lại nếu user từ chối.',
    },
  });
}

const RETRO_LOG_GUIDE = norm(path.join(__dirname, '..', 'skills', 'retro', 'references', 'log.md'));

function readTranscript(transcriptPath) {
  const entries = [];
  if (!fs.existsSync(transcriptPath)) return entries; // lượt đầu: transcript có thể chưa được tạo
  for (const l of fs.readFileSync(transcriptPath, 'utf8').split('\n')) {
    if (!l) continue;
    try { entries.push(JSON.parse(l)); } catch (_) { /* bỏ qua dòng hỏng */ }
  }
  return entries;
}

// Phiên đã có tool (không phải sửa file) chạm vào thư mục steering: Read, Grep, Glob, Bash cat...
function steeringRead(entries, info) {
  const dir = info.abs.toLowerCase();
  return entries.some((e) => toolUses(e).some((b) =>
    !EDIT_TOOLS.has(b.name) && JSON.stringify(b.input).replace(/\\+/g, '/').toLowerCase().includes(dir)));
}

const toolUses = (e) =>
  e.type === 'assistant' && e.message && Array.isArray(e.message.content)
    ? e.message.content.filter((b) => b.type === 'tool_use' && b.input)
    : [];

// File được Write/Edit: trước và kể từ tin nhắn gần nhất của user.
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

// Phiên có dùng skill aidlc sinh output (develop/spec/testcase/review) — qua Skill tool hoặc lệnh /aidlc:*.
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
  if (input.stop_hook_active || !input.transcript_path) return; // tránh vòng lặp
  const entries = readTranscript(input.transcript_path);
  const { before, thisTurn: files } = editedFiles(entries);
  if (!files.length) return;
  const sid = String(input.session_id || '').replace(/[^\w-]/g, '');
  const code = files.filter((f) => !DOC_EXT.has(path.extname(f).toLowerCase()));
  const tasks = [];
  // Đề xuất review một lần mỗi phiên: marker theo session_id, giống preToolUse.
  const reviewMarker = sid && path.join(os.tmpdir(), `aidlc-review-${sid}`);
  if (code.length && !(reviewMarker && fs.existsSync(reviewMarker))) {
    if (reviewMarker) fs.writeFileSync(reviewMarker, '');
    const list = code.slice(0, 10).join(', ') + (code.length > 10 ? ` (+${code.length - 10} file)` : '');
    tasks.push(
      `Review: lượt này đã sửa code: ${list}. ` +
      'Nếu thay đổi đáng kể (không chỉ là text/copy, config đơn lẻ, rename, format, log/comment, typo, hoặc một hàm nhỏ isolated): thêm một dòng đề xuất review bằng skill aidlc:review ' +
      '(khuyên mở session mới để tránh thiên kiến), và nếu spec chưa có test case cho phần này thì đề xuất aidlc:testcase.'
    );
  }
  const info = code.length && steeringInfo(input.cwd);
  if (info && !steeringRead(entries, info)) {
    tasks.push(
      `Steering: lượt này đã sửa code nhưng cả phiên chưa đọc steering (${info.abs}). ` +
      `Đọc ${RETRO_LOG_GUIDE} và ghi retro log vi phạm steering (session ${String(input.session_id || 'unknown').slice(0, 8)}), không hỏi user; ` +
      'sau đó đọc steering của project, rà lại thay đổi vừa làm và báo user nếu có điểm trái steering.'
    );
  }
  // Retro chỉ khi lượt này sửa lại file đã sửa ở lượt trước — dấu hiệu user yêu cầu làm lại output.
  if (files.some((f) => before.has(f)) && usedAidlcSkill(entries)) {
    tasks.push(
      'Retro: lượt này sửa lại file đã sửa trước đó; nếu tin nhắn gần nhất của user sửa, chê hoặc yêu cầu làm lại output (tài liệu/code) do skill aidlc tạo ' +
      `→ đọc ${RETRO_LOG_GUIDE} và ghi retro log (session ${String(input.session_id || 'unknown').slice(0, 8)}), không hỏi user.`
    );
  }
  if (!tasks.length) return;
  out({
    decision: 'block',
    reason: `AIDLC: ${tasks.map((t, i) => `(${i + 1}) ${t}`).join(' ')} Việc nào không áp dụng thì bỏ qua; không việc nào áp dụng → kết thúc ngay, không nói gì thêm.`,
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
  } catch (_) { /* không chặn phiên khi hook lỗi */ }
  process.exit(0);
});
