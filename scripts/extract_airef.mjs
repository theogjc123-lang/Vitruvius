// Turns airef js/commands.js (stdin) into JSON (stdout). Run it with no file access:
//   node --permission --allow-fs-read=$PWD/scripts/extract_airef.mjs scripts/extract_airef.mjs < commands.js > airef.json
import vm from 'node:vm';let s='';for await(const c of process.stdin)s+=c;
const ctx=vm.createContext(Object.create(null),{codeGeneration:{strings:false}});
vm.runInContext("var urlPrefix='.',currPage='x';var window={},document={};",ctx);
vm.runInContext(s,ctx,{timeout:30000});
const out=vm.runInContext(`(function(){var g=this,o={},seen;function cl(v,d){if(v===null||typeof v!=='object')return typeof v==='function'?undefined:v;if(d>5)return null;if(Array.isArray(v))return v.map(x=>(x&&typeof x==='object'&&d>1&&(x.commandName||x.upParamName||x.snName))?(x.commandName||x.upParamName||x.snName):cl(x,d+1));var r={};for(var k in v){var x=v[k];r[k]=(x&&typeof x==='object'&&(x.commandName||x.upParamName||x.snName))?(x.commandName||x.upParamName||x.snName):cl(x,d+1)}return r}
for(var k of Object.getOwnPropertyNames(g))if(Array.isArray(g[k]))o[k]=cl(g[k],0);return JSON.stringify(o)}).call(this)`,ctx,{timeout:60000});
process.stdout.write(out)
