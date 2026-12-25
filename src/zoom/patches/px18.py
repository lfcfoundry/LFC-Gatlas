# the melt between levels only runs where there is time for it: a device whose graphics chip finishes more than one in eight of its recent pictures late changes levels directly, as before
import sys
d=sys.argv[1]; s=open(d).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("if (o.melt === false || bare ||","if (o.melt === false || behind > .12 || bare ||")
r("let mark = null, tight = 0,","let behind = 0, mark = null, tight = 0,")
r("due = 0; tight = marked();","due = 0; if (mark) { tight = marked(); behind += ((tight === 2 ? 1 : 0) - behind) * .08; } else tight = 0; m.behind = behind;")
open(d,'w').write(s); print('px18')
