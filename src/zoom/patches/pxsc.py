# python3 pxw2.py MAP-ZOOM.js (after pxv.py; before or after pxy and pxz): the ready border lists go to the graphics chip the way the shapes of Places do: room first, then small slices, never one big picture.
import sys
f=sys.argv[1];s=open(f).read()
a="E.t = texture(() => gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 2048, rows, 0, gl.RGBA, gl.FLOAT, D)); return E;"
assert s.count(a)==1
s=s.replace(a,"E.t = texture(() => { gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA32F, 2048, rows); for (let y = 0; y < rows; y += 16) gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, 2048, Math.min(16, rows - y), gl.RGBA, gl.FLOAT, D, y * 8192); }); return E;")
open(f,'w').write(s);print('ok',f)
