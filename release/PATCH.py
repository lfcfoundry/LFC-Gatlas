# python3 -I PATCH.py OWN_DATA_FOLDER : ZIP codes go to the county where most of their people live (also needs us-zip-counties.json in that folder)
import sys,os
F=sys.argv[1]
def edit(n,*ps):
    p=os.path.join(F,n);t=open(p,encoding='utf-8',newline='').read()
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:80]);t=t.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(t)
edit('geo-join.js',
("'point inside','shared out'];","'point inside','shared out','ZIP code'];\n// a ZIP code as people and the Census write it: 48226, 48226-1234, 2139 (lost its 0), ZCTA5 48226, 860Z200US48226\nconst ZIPNAME=/zip|zcta|postal|post.?code/i;\nconst cleanZip=x=>{if(x===null||x===undefined)return null;const q=/^(?:ZCTA5? *|86\\w*US|')?(\\d{3,5}|\\d{9})(?:\\.0+|-\\d{4})?$/i.exec(String(x).trim());return q?q[1].length===9?q[1].slice(0,5):q[1].padStart(5,'0'):null};"),
("return{...p,n,code,","// zips: {county code: 'ZIP ZIP*'}; * = over a tenth of the ZIP's people live in another county\n let zip=null;if(p.zips){zip=new Map;for(const c in p.zips){const r=code.get(c);if(r!==undefined)for(const z of p.zips[c].split(' '))zip.set(z.slice(0,5),[r,z.length>5])}}\n return{...p,n,zip,code,"),
("let s=typeof x==='number'?String(x):String(x).trim();if(ix.digits){","let s=typeof x==='number'?String(x):String(x).trim();if(ix.digits){if(ix.layer!=='zip'&&/^86\\w*US\\d{5}$/.test(s))return null;"),
("const match=(ix,t,spec)=>{","const matchZip=(ix,t,spec)=>{const g=get(t,spec.zip),n=size(t),zips=new Array(n),rows=new Int32Array(n).fill(-1),how=new Uint8Array(n).fill(7),missed=[],why=[];let split=0;for(let r=0;r<n;r++){const x=g(r),c=zips[r]=cleanZip(x),q=c===null?undefined:ix.zip.get(c);if(q){rows[r]=q[0];if(q[1])split++}else{missed.push(r);why.push(x===null||x===undefined||String(x).trim()===''?'no ZIP code':c===null?'not a ZIP code':'ZIP code not on the map (some serve only post office boxes or one building)')}}\n return{...finish(ix,{rows,how,missed,why,unclear:new Map,moved:[],year:null,codesFrom:null,yearKnown:true}),zip:true,split,zips}};\nconst match=(ix,t,spec)=>{if(spec.zip!==undefined)return matchZip(ix,t,spec);"),
("for(const c of names){const v=S[c].find(x=>x!==null&&x!=='');if(v===undefined)continue;","for(const c of names){const v=S[c].find(x=>x!==null&&x!=='');if(v===undefined)continue;const zn=ZIPNAME.test(c);\n   // both codes have 5 digits: a column named ZIP is never read as county codes; another column is offered as ZIPs only when nearly all of it fits\n   if(ix.zip&&(zn||!/fips|county/i.test(c))){const f=S[c].filter(x=>x!==null&&String(x).trim()!==''),z=f.map(cleanZip);if(zn?z.some(x=>x!==null):f.every((x,i)=>z[i]===null||/\\d{5}/.test(String(x)))&&z.filter(x=>ix.zip.has(x)).length>=.9*f.length)test({zip:c},zn?.02:.05)}"),
("const g=cleanCode(v,ix);","const g=zn&&ix.layer!=='zip'?null:cleanCode(v,ix);"),
("root.GeoJoin={HOW,","root.GeoJoin={HOW,ZIPNAME,"))
edit('own-data.js',
("const places=async(G,layer,year,old)=>{const ix=J().index({layer,year,old,","const places=async(G,layer,year,old,zips)=>{const ix=J().index({layer,year,old,zips,"),
("const doubtful=(table,spec)=>spec.code!==undefined&&","const doubtful=(table,spec)=>spec.zip!==undefined?!J().ZIPNAME.test(spec.zip)&&!table.cols[spec.zip].some(v=>/^0\\d/.test(v.trim())||/^(ZCTA|86\\w*US)/i.test(v.trim())):spec.code!==undefined&&"),
("const propose=(indexes,table)=>J().guess(indexes,table.cols).filter(g=>!g.spec.lon).map(g=>({...g,doubt:doubtful(table,g.spec)})).sort((a,b)=>a.doubt-b.doubt||b.score-a.score)","// A good ZIP column says more than the state beside it.\n// Numbers that fit ZIP codes better than county codes are never trusted as county codes.\nconst propose=(indexes,table)=>{const all=J().guess(indexes,table.cols).filter(g=>!g.spec.lon).map(g=>({...g,doubt:doubtful(table,g.spec)})),zips=all.filter(g=>g.spec.zip);for(const g of all)if(g.layer==='county'&&zips.some(z=>z.spec.zip===g.spec.code&&z.matched>g.matched))g.doubt=true;const zip=all.some(g=>g.spec.zip&&!g.doubt&&g.matched>=.9),late=g=>zip&&g.layer==='state'?1:0;return all.sort((a,b)=>a.doubt-b.doubt||late(a)-late(b)||b.score-a.score)"),
("sure:!g.doubt&&share>=.9}});","sure:!g.doubt&&share>=.9}})};"),
("new Set([].concat(spec.code||[],","new Set([].concat(spec.code||[],spec.zip||[],"),
("if(first[r]===undefined)first[r]=v[i];else if(first[r]!==v[i])return","if(first[r]===undefined)first[r]=v[i];else if(first[r]!==v[i]&&severalZips(m,v,kind))throw Error('Several of these ZIP codes are in one county, and a '+kind+' cannot be added up. If '+name+' can be added up, like orders or dollars, change it to a count above.');else if(first[r]!==v[i])return"),
("const values=(ix,m,table,name,","// a rate given for different ZIP codes of one county; the same ZIP listed again is only a repeat\nconst severalZips=(m,v,kind)=>{if(!m.zip||kind!=='rate'&&kind!=='median')return false;const seen=new Map;for(let i=0;i<v.length;i++){const r=m.rows[i];if(r<0||v[i]===null)continue;const z=seen.get(r);if(z===undefined)seen.set(r,m.zips[i]);else if(z!==m.zips[i])return true}return false};\nconst values=(ix,m,table,name,"),
("if(spec.lon)out.push({name:'rows'","if(spec.lon||spec.zip)out.push({name:'rows'"),
("({...m.summary,uneven:","({...m.summary,zip:!!m.zip,split:m.split||0,uneven:"))
edit('own-data-job.js',
("},l.layer,l.year,l.old)))}","},l.layer,l.year,l.old,l.zips)))}"),
("b.share-a.share);return","(a.layer==='state'&&b.spec.zip&&b.share>=.9?1:b.layer==='state'&&a.spec.zip&&a.share>=.9?-1:0)||b.share-a.share);return"))
edit('own-data-panel.js',
("const say=spec=>spec.lon?","const say=spec=>spec.zip?'ZIP codes in '+spec.zip:spec.lon?"),
("({layer:l.layer,year:l.year,old:l.old,","({layer:l.layer,year:l.year,old:l.old,zips:l.zips,"),
("     r.codesFrom?","     r.zip?el('p',{},'Each ZIP code is shown in the county where most of its people live.'+(r.split?` ${num(r.split)} rows have a ZIP code that reaches well into another county.`:'')):null,\n     r.codesFrom?"),
("${num(v.many)} places have rows that disagree. Choose above, then show the map again.","${p.spec.zip?num(v.many)+' counties hold several of these rows. Choose above how to combine them':num(v.many)+' places have rows that disagree. Choose above'}, then show the map again."),
("nothing says ${[].concat(p.spec.code).join(' + ')} holds","nothing says ${[].concat(p.spec.zip||p.spec.code).join(' + ')} holds"))
edit('gatlas-data.js',
("const old=(await(await fetch(BASE+'us-codes.json')).json()).county;","const json=async n=>{const r=await fetch(BASE+n);if(!r.ok)throw Error('could not load '+n);return r.json()};const[codes,zips]=await Promise.all([json('us-codes.json'),json('us-zip-counties.json')]),old=codes.county;"),
("us-counties.lfcg'),old,exact}","us-counties.lfcg'),old,zips,exact}"))
