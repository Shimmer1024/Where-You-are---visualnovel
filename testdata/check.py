from fontTools.ttLib import TTFont
from pathlib import Path
from collections import Counter
import re,wave,struct,math
root=Path("Here")
font=TTFont(root/'game/SourceHanSansLite.ttf')
cmap=font.getBestCmap()
for f in ['school.txt','pier.txt','travel.txt','love.txt','game/ui.rpy','game/script.rpy','story.txt']:
    s=(root/f).read_text("utf-8-sig")
    missing=sorted(set(c for c in s if ord(c) not in cmap and not c.isspace()))
    print(f,len(s),max(map(len,s.splitlines())),''.join(missing))
    if f.endswith('txt') and f!='story.txt':
        print([x for x in s.splitlines() if len(x)>102 or x[1:2]==' ' and x[0] not in '禾古钳贵苗绫克赖默普'])
for f in (root/'game/fx').glob('*wav'):
    with wave.open(str(f)) as w:
        assert w.getnchannels()==2 and w.getframerate()==44100
        samples=struct.unpack('<%dh'%(2*w.getnframes()),w.readframes(w.getnframes()))
        assert 1000<max(map(abs,samples))<32700
        assert math.sqrt(sum(x*x for x in samples)/len(samples))>100
print("Audio checks passed")

