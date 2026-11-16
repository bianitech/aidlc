#!/usr/bin/env node
// AIDLC plugin hooks. Usage: node aidlc-hooks.js <session-start|post-tool-use|stop>
// Đọc JSON input từ stdin, in JSON output ra stdout. Lỗi bất kỳ → exit 0 im lặng để không chặn phiên.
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
        `AIDLC: vừa tạo ${file}. Sau khi user duyệt tasks.md, nếu ${specDir}/testcases/ chưa có test case ` +
        'cho phạm vi này → hỏi user một câu ngắn: có muốn tạo test case bằng skill aidlc:testcase không. ' +
        'Chỉ hỏi một lần, không hỏi lại nếu user từ chối.',
    },
  });
}

const RETRO_LOG_GUIDE = norm(path.join(__dirname, '..', 'skills', 'retro', 'references', 'log.md'));

function readTranscript(transcriptPath) {
  const entries = [];
  for (const l of fs.readFileSync(transcriptPath, 'utf8').split('\n')) {
    if (!l) continue;
    try { entries.push(JSON.parse(l)); } catch (_) { /* bỏ qua dòng hỏng */ }
  }
  return entries;
}

const toolUses = (e) =>
  e.type === 'assistant' && e.message && Array.isArray(e.message.content)
    ? e.message.content.filter((b) => b.type === 'tool_use' && b.input)
    : [];

// File được Write/Edit kể từ tin nhắn gần nhất của user.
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
  const files = filesEditedThisTurn(entries);
  if (!files.length) return;
  const code = files.filter((f) => !DOC_EXT.has(path.extname(f).toLowerCase()));
  const tasks = [];
  if (code.length) {
    const list = code.slice(0, 10).join(', ') + (code.length > 10 ? ` (+${code.length - 10} file)` : '');
    tasks.push(
      `Review: lượt này đã sửa code: ${list}. ` +
      'Nếu thay đổi đáng kể (không chỉ là text/copy, config đơn lẻ, rename, format, log/comment, typo, hoặc một hàm nhỏ isolated) ' +
      'và trong phiên này chưa đề xuất hoặc user chưa từ chối: thêm một dòng đề xuất review bằng skill aidlc:review ' +
      '(khuyên mở session mới để tránh thiên kiến), và nếu spec chưa có test case cho phần này thì đề xuất aidlc:testcase.'
    );
  }
  if (usedAidlcSkill(entries)) {
    tasks.push(
      'Retro: nếu tin nhắn gần nhất của user sửa, chê hoặc yêu cầu làm lại output (tài liệu/code) do skill aidlc tạo ' +
      `→ đọc ${RETRO_LOG_GUIDE} và ghi retro log (session ${String(input.session_id || 'unknown').slice(0, 8)}), không hỏi user.`
    );
  }
  if (!tasks.length) return;
  out({
    decision: 'block',
    reason: `AIDLC: ${tasks.map((t, i) => `(${i + 1}) ${t}`).join(' ')} Việc nào không áp dụng thì bỏ qua; không việc nào áp dụng → kết thúc ngay, không nói gì thêm.`,
  });
}

const handlers = { 'session-start': sessionStart, 'post-tool-use': postToolUse, stop };

let raw = '';
process.stdin.on('data', (d) => { raw += d; });
process.stdin.on('end', () => {
  try {
    const handler = handlers[process.argv[2]];
    if (handler) handler(raw.trim() ? JSON.parse(raw) : {});
  } catch (_) { /* không chặn phiên khi hook lỗi */ }
  process.exit(0);
});
