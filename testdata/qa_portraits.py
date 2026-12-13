from pathlib import Path
exec(Path('testdata/stage.py').read_text('utf-8-sig').replace('testdata/qa/game','testdata/portraitQA/game'))
probe=Path('testdata/route.rpy').read_text('utf-8-sig').replace('assert 1<=page_no', '''who_name=renpy.get_screen("say").scope.get("who")
            if who_name and who_name not in renpy.session.setdefault("portraits_seen",set()):
                renpy.session["portraits_seen"].add(who_name)
                assert renpy.showing("person")
                log_route("sprite "+who_name)
            assert 1<=page_no''')
Path('testdata/portraitQA/game/probe.rpy').write_text(probe,encoding='utf8')
