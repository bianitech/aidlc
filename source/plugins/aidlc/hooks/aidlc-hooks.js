#!/usr/bin/env node
// AIDLC plugin hooks. Usage: node aidlc-hooks.js <session-start|post-tool-use|stop>
// Đọc JSON input từ stdin, in JSON output ra stdout. Lỗi bất kỳ → exit 0 im lặng để không chặn phiên.
'use strict';
const fs = require('fs');
const path = require('path');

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

// File code (không phải tài liệu) được Write/Edit kể từ tin nhắn gần nhất của user.
function codeFilesThisTurn(transcriptPath) {
  const lines = fs.readFileSync(transcriptPath, 'utf8').split('\n').filter(Boolean);
  const entries = [];
  for (const l of lines) {
    try { entries.push(JSON.parse(l)); } catch (_) { /* bỏ qua dòng hỏng */ }
  }
  const isUserPrompt = (e) => {
    if (e.type !== 'user' || e.isMeta || !e.message) return false;
    const c = e.message.content;
    return typeof c === 'string' || (Array.isArray(c) && c.some((b) => b.type === 'text'));
  };
  let start = 0;
  for (let i = entries.length - 1; i >= 0; i--) if (isUserPrompt(entries[i])) { start = i + 1; break; }
  const files = new Set();
  for (const e of entries.slice(start)) {
    if (e.type !== 'assistant' || !e.message || !Array.isArray(e.message.content)) continue;
    for (const b of e.message.content) {
      if (b.type !== 'tool_use' || !EDIT_TOOLS.has(b.name) || !b.input) continue;
      const f = norm(b.input.file_path || b.input.notebook_path);
      if (f && !DOC_EXT.has(path.extname(f).toLowerCase())) files.add(f);
    }
  }
  return [...files];
}

function stop(input) {
  if (input.stop_hook_active || !input.transcript_path) return; // tránh vòng lặp
  const files = codeFilesThisTurn(input.transcript_path);
  if (!files.length) return;
  const list = files.slice(0, 10).join(', ') + (files.length > 10 ? ` (+${files.length - 10} file)` : '');
  out({
    decision: 'block',
    reason:
      `AIDLC: lượt này đã sửa code: ${list}. ` +
      'Nếu thay đổi đáng kể (không chỉ là text/copy, config đơn lẻ, rename, format, log/comment, typo, hoặc một hàm nhỏ isolated) ' +
      'và trong phiên này chưa đề xuất hoặc user chưa từ chối: thêm một dòng đề xuất review bằng skill aidlc:review ' +
      '(khuyên mở session mới để tránh thiên kiến), và nếu spec chưa có test case cho phần này thì đề xuất aidlc:testcase. ' +
      'Ngược lại, kết thúc ngay, không nói gì thêm.',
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
