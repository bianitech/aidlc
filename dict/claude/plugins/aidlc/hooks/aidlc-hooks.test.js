// Self-check for aidlc-hooks.js. Run: node hooks/aidlc-hooks.test.js
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import assert from 'node:assert';
import { fileURLToPath } from 'node:url';
const __dirname = path.dirname(fileURLToPath(import.meta.url));

const script = path.join(__dirname, 'aidlc-hooks.js');
const run = (arg, obj) => execFileSync('node', [script, arg], { input: typeof obj === 'string' ? obj : JSON.stringify(obj) }).toString();
const jsonl = (rows) => {
  const f = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'aidlc-')), 't.jsonl');
  fs.writeFileSync(f, rows.map((r) => JSON.stringify(r)).join('\n'));
  return f;
};
const user = (content) => ({ type: 'user', message: { role: 'user', content } });
const tool = (name, file_path) => ({ type: 'assistant', message: { content: [{ type: 'tool_use', name, input: { file_path } }] } });

// SessionStart
assert(JSON.parse(run('session-start', {})).hookSpecificOutput.additionalContext.includes('aidlc:develop'));

// PostToolUse
let o = run('post-tool-use', { tool_input: { file_path: 'D:\\p\\docs\\specs\\article\\details\\web\\tasks.md' } });
assert(o.includes('D:/p/docs/specs/article/testcases/'), 'windows path: ' + o);
o = run('post-tool-use', { tool_input: { file_path: '/p/specs/a/details/android_comment/tasks.md' } });
assert(o.includes('/p/specs/a/testcases/'), 'subspec: ' + o);
assert.strictEqual(run('post-tool-use', { tool_input: { file_path: '/p/specs/a/details/web/design.md' } }), '');
assert.strictEqual(run('post-tool-use', { tool_input: { file_path: '/p/tasks.md' } }), '');

// Stop
const withCode = jsonl([
  user('sửa code đi'),
  tool('Edit', 'D:\\proj\\src\\a.ts'),
  user([{ type: 'tool_result', content: 'ok' }]),
  tool('Write', 'D:/proj/docs/x.md'),
]);
o = run('stop', { transcript_path: withCode });
assert(JSON.parse(o).decision === 'block' && o.includes('D:/proj/src/a.ts') && !o.includes('x.md'), 'code turn: ' + o);
assert.strictEqual(run('stop', { stop_hook_active: true, transcript_path: withCode }), '');
const docOnlyTurn = jsonl([user('sửa code'), tool('Edit', '/p/src/a.ts'), user('giờ sửa doc'), tool('Write', '/p/docs/x.md')]);
assert.strictEqual(run('stop', { transcript_path: docOnlyTurn }), '');

// Stop — retro: the session used an aidlc skill (Skill tool or a /aidlc:* command) and this turn edited files
const skill = (name) => ({ type: 'assistant', message: { content: [{ type: 'tool_use', name: 'Skill', input: { skill: name } }] } });
const viaSkill = jsonl([user('viết fixbug'), skill('aidlc:develop'), tool('Write', '/p/fixbug_a.md'), user('thiếu case null, sửa lại'), tool('Edit', '/p/fixbug_a.md')]);
o = run('stop', { transcript_path: viaSkill, session_id: 'abcdef123456' });
assert(o.includes('Retro:') && o.includes('session abcdef12') && o.includes('skills/retro/references/log.md') && !o.includes('Review:'), 'retro doc: ' + o);
const viaCommand = jsonl([user('<command-name>/aidlc:spec</command-name>'), user('sửa lại'), tool('Edit', '/p/src/a.ts')]);
o = run('stop', { transcript_path: viaCommand });
assert(o.includes('(1) Review:') && o.includes('(2) Retro:'), 'retro + review: ' + o);
assert.strictEqual(run('stop', { transcript_path: jsonl([skill('aidlc:retro'), user('x'), tool('Edit', '/p/docs/perspectives/review.md')]) }), '');

// Broken input / missing file → silent, exit 0
assert.strictEqual(run('stop', 'not json'), '');
assert.strictEqual(run('stop', { transcript_path: '/khong/ton/tai.jsonl' }), '');

console.log('ALL PASS');
