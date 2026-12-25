// The test server: serves build/web on this computer only.
const http=require('http'),fs=require('fs'),path=require('path');
const TYPES={'.css':'text/css','.js':'text/javascript','.mjs':'text/javascript','.html':'text/html','.wasm':'application/wasm'};
function serve(root,port){
  const R=path.resolve(root);
  return http.createServer((q,r)=>{
    const no=(code,h)=>{r.writeHead(code,h);r.end()};
    let f,s;
    try{
      f=path.resolve(R,'.'+path.sep+decodeURIComponent(q.url.split('?')[0]));
      if(!f.startsWith(R+path.sep))return no(404);
      s=fs.statSync(f);
    }catch{return no(404)}
    if(!s.isFile())return no(404);
    const h={'cache-control':'no-store','content-type':TYPES[path.extname(f)]||'application/octet-stream'},n=s.size;
    const m=/bytes=(\d+)-(\d*)/.exec(q.headers.range||'');
    if(m){
      const a=+m[1],b=Math.min(n-1,m[2]?+m[2]:n-1);
      if(a>b)return no(416,{'content-range':`bytes */${n}`});
      r.writeHead(206,{...h,'content-range':`bytes ${a}-${b}/${n}`,'content-length':b-a+1});
      return fs.createReadStream(f,{start:a,end:b}).pipe(r);
    }
    r.writeHead(200,h);fs.createReadStream(f).pipe(r);
  }).listen(port,'127.0.0.1');
}
module.exports=serve;
if(require.main===module)serve(__dirname+'/../build/web',8124);
