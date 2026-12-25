// node test/serve.cjs : the test server answers only this computer and only from its own folder.
const fs=require('fs'),os=require('os'),path=require('path'),http=require('http'),net=require('net'),assert=require('assert');
const serve=require('../tools/serve.cjs');
const top=fs.mkdtempSync(path.join(os.tmpdir(),'serve-')),root=path.join(top,'web');
fs.mkdirSync(path.join(root,'sub'),{recursive:true});fs.mkdirSync(root+'-other');
fs.writeFileSync(path.join(root,'a b.js'),'0123456789');
fs.writeFileSync(path.join(top,'private.txt'),'private');fs.writeFileSync(root+'-other/private.txt','private');
const server=serve(root,0);
server.on('listening',async()=>{
  const {address,port}=server.address();
  const get=(p,headers)=>new Promise((ok,no)=>http.get({host:'127.0.0.1',port,path:p,headers},r=>{
    let d='';r.on('data',x=>d+=x);r.on('end',()=>ok([r.statusCode,d]))}).on('error',no));
  try{
    assert.strictEqual(address,'127.0.0.1');
    for(const x of Object.values(os.networkInterfaces()).flat().filter(x=>x.family==='IPv4'&&!x.internal))
      await new Promise((ok,no)=>{const c=net.connect(port,x.address,()=>no(Error('open on '+x.address)));c.on('error',ok);c.setTimeout(500,()=>{c.destroy();ok()})});
    assert.deepStrictEqual(await get('/a%20b.js?v=1'),[200,'0123456789']);
    assert.deepStrictEqual(await get('/a%20b.js',{range:'bytes=2-4'}),[206,'234']);
    for(const p of ['/../private.txt','/..%2fprivate.txt','/%2e%2e/private.txt','/%2e%2e%2fprivate.txt','/sub/..%2f..%2fprivate.txt',
      '/..%2fweb-other/private.txt','//'+top+'/private.txt','/%2f..%2f..%2fetc%2fpasswd','/','/sub','/%','/%00','/missing'])
      assert.strictEqual((await get(p))[0],404,p);
    assert.strictEqual((await get('/a%20b.js',{range:'bytes=50-'}))[0],416);
    assert.strictEqual((await get('/a%20b.js'))[0],200,'still up');
    console.log('serve: pass');
  }catch(e){console.error(e.message);process.exitCode=1}
  server.closeAllConnections();server.close();fs.rmSync(top,{recursive:true});
});
