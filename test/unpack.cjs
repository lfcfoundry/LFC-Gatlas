// node test/unpack.cjs : what the reader unpacks depends only on the bytes it is given, never on what it unpacked before.
const fs=require('fs'),zlib=require('zlib'),path=require('path'),assert=require('assert');
const C=zlib.constants,W=new WebAssembly.Module(fs.readFileSync(path.join(__dirname,'../src/reader/geo2.wasm')));
let seed=12345;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
const text=(n,abc)=>{const a=Buffer.alloc(n);for(let i=0;i<n;){if(i>64&&rnd(3)===0){const back=1+rnd(Math.min(i,3000)),len=4+rnd(40);for(let k=0;k<len&&i<n;k++,i++)a[i]=a[i-back]}else a[i++]=abc.charCodeAt(rnd(abc.length))}return a};
const pack=(d,level,windowLog)=>zlib.zstdCompressSync(d,{params:{[C.ZSTD_c_compressionLevel]:level,...(windowLog&&{[C.ZSTD_c_windowLog]:windowLog})}});
const frames=[];
for(const [n,level,windowLog] of [[900,3],[5000,19],[70000,3],[200000,19],[300000,3,10],[300000,19,10],[400000,9,17]]){
  const d=text(n,'etaoin shrdlu,0123456789');frames.push({z:pack(d,level,windowLog),n,d});
}
const two=[frames[1],frames[4]];
frames.push({z:Buffer.concat(two.map(f=>f.z)),n:two[0].n+two[1].n,d:Buffer.concat(two.map(f=>f.d))});
const earlier=['ABCDEFGHJKLM','NPQRSTUVWXYZ'].map(abc=>{const d=text(200000,abc);return {z:pack(d,3),n:d.length}});

function run(w,f,fill){
  const m=w.mark(),s=w.alloc(f.z.length+8);new Uint8Array(w.memory.buffer).set(f.z,s);
  const d=w.alloc(f.n+16);new Uint8Array(w.memory.buffer).fill(fill,d,d+f.n+16);
  const r=w.unz(d,f.n,s,f.z.length)>>>0,out=r===0xffffffff?null:Buffer.from(w.memory.buffer.slice(d,d+r));
  w.release(m);return out;
}
const make=()=>{const w=new WebAssembly.Instance(W,{}).exports;w.init();return w};
const used=[make(),make()];
let cases=0,opened=0;
function check(unz,f){
  const out=[0,1].map(i=>{run(used[i],earlier[i],0);return unz(used[i],f,i?0x5a:0xa5)});
  const fresh=unz(make(),f,0);cases++;if(fresh)opened++;
  for(const o of out)assert(o===null?fresh===null:fresh!==null&&o.equals(fresh),'case '+cases+': earlier unpacking changed the result');
}
// the check must be able to fail: an unpacker that leaves its last byte unwritten has to be caught
assert.throws(()=>check((w,f,fill)=>{const m=w.mark(),d=w.alloc(8);new Uint8Array(w.memory.buffer)[d]=fill;const o=Buffer.from(w.memory.buffer.slice(d,d+1));w.release(m);return o},frames[0]),/earlier unpacking/);
cases=opened=0;
for(const f of frames){assert(run(make(),f,0).equals(f.d),'a whole frame opens');check(run,f)}
const ROUNDS=+process.env.ROUNDS||400;
for(const f of frames)for(let k=0;k<ROUNDS;k++){
  const z=Buffer.from(f.z);
  for(let j=1+rnd(3);j>0;j--){const at=rnd(4)?rnd(z.length):rnd(Math.min(z.length,48));if(rnd(2))z[at]^=1<<rnd(8);else z[at]=rnd(256)}
  check(run,{z:rnd(8)?z:z.subarray(0,1+rnd(z.length)),n:f.n});
}
console.log(`unpack: pass (${cases} cases, ${opened} damaged or whole inputs opened)`);
