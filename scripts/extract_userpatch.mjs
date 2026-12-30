// Turns the UserPatch reference.html (stdin) into JSON (stdout). Run it with no file access:
//   node --permission --allow-fs-read=$PWD/scripts/extract_userpatch.mjs scripts/extract_userpatch.mjs < reference.html > userpatch.json
import vm from 'node:vm';
let s = '';
for await (const c of process.stdin) s += c;
const from = s.indexOf('{', s.indexOf('var gameData ='));
let depth = 0, quote = '', to = -1;
for (let i = from; i < s.length; i++) {
  const c = s[i];
  if (quote) { if (c === '\\') i++; else if (c === quote) quote = ''; continue; }
  if (c === '"' || c === "'") quote = c;
  else if (c === '{') depth++;
  else if (c === '}' && --depth === 0) { to = i + 1; break; }
}
const ctx = vm.createContext(Object.create(null), { codeGeneration: { strings: false } });
process.stdout.write(vm.runInContext('JSON.stringify(' + s.slice(from, to) + ')', ctx, { timeout: 20000 }));
