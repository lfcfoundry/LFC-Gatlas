import sys,subprocess,glob
P="/mnt/project-files/map-movies-2026.12.25/"
for x in ("gatlas","gatlas-views"): subprocess.check_call(["python3",P+x+"/PATCH.py",*sys.argv[1:]])
f=glob.glob(sys.argv[1]+"/united-states-map/movies-*/movie-panel.js")[0];s=open(f).read();a="#anim label{margin-right:12px;white-space:nowrap}"
assert s.count(a)==1;open(f,"w").write(s.replace(a,"#anim label{margin-right:12px;display:inline-block}"))
