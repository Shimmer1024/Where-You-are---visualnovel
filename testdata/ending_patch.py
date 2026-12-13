from pathlib import Path
p=Path('Here/build.py')
s=p.read_text('utf-8-sig')
s=s.replace("        emit('scene black with fade')","""            emit('scene expression backdrop(%d) as bg with dissolve' % (28+idx))
        else:
            emit('scene black with fade')""")
s=s.replace("        out.append('label finish%d:'%idx)", """        if idx < 11:
            # The last say may be appended above. Cue it before the player reads it.
            final_line = out.pop()
            assert final_line.startswith('    "')
            if idx in (0,2,3,4,10):
                emit('scene expression backdrop(39) as bg with dissolve')
            cue = 'play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed'
            emit(cue)
            out.append(final_line)
        out.append('label finish%d:'%idx)
        if idx < 11:
            # Fast-forward jumps here without the last say.
            emit(cue)""")
s=s.replace("        emit('call screen finale(%d)'%idx)","""        emit('call screen finale(%d)'%idx)
        if idx<11:
            emit('stop badtheme fadeout 0.15')""")
s=s.replace("    emit('$ ending_id = -1')","    emit('stop badtheme fadeout 0.15')\n    emit('$ ending_id = -1')")
p.write_text(s,'utf8')
p=Path('Here/game/ui.rpy')
s=p.read_text('utf-8-sig').replace('define config.version = "2.0"','define config.version = "1.0"')
s=s.replace('    def backdrop(i):','    renpy.music.register_channel("badtheme", mixer="sfx", loop=True, stop_on_mute=False)\n    def backdrop(i):')
s=s.replace('if idx>=11 else 0))','if idx>=11 else 28+idx))').replace('    add Solid("#071a2dcc")','    add Solid("#071a2dcc" if idx>=11 else "#071a2d99")')
p.write_text(s,'utf8')
