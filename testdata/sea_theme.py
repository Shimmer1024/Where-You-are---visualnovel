from pathlib import Path
p=Path("Here/build.py")
s=p.read_text("utf-8-sig")
a="            emit('scene expression backdrop(%d) as bg with dissolve' % (28+idx))"
assert s.count(a)==1
s=s.replace(a,"""            early_theme = b in ('海难', '坠机')
            if early_theme:
                emit('play badtheme "fx/seeyouagain.wav" loop')
"""+a).replace("if idx < 11:\n            # The last say","if idx < 11 and not early_theme:\n            # The last say").replace("if idx < 11:\n            # Fast-forward","if idx < 11 and not early_theme:\n            # Fast-forward")
p.write_text(s,"utf8")
p=Path("Here/game/distribution.rpy")
s=p.read_text("utf-8-sig").replace('    build.classify("game/fx/**"', '    build.classify("game/fx/seeyouagain.mp4", None)\n    build.classify("game/fx/**"')
p.write_text(s,'utf8')
p=Path("testdata/qa/game/probe.rpy")
s=p.read_text('utf-8-sig').replace('if i==12:', 'if i==14:').replace('i%11','([0,5,7][i-11] if i>=11 else i)').replace('if i==11:', 'if i>=11:').replace('assert bool(track)==(page_no==leg_sizes[leg]),','assert track==("fx/seeyouagain.wav" if ending_id in (5,7) else ("fx/badend_loop.ogg" if page_no==leg_sizes[leg] else None)),').replace('assert track=="fx/badend_loop.ogg"', 'assert track==("fx/seeyouagain.wav" if ending_id in (5,7) else "fx/badend_loop.ogg")')
p.write_text(s,'utf8')
