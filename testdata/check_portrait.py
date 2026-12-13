from pathlib import Path
s=Path('testdata/check_release.py').read_text('utf-8-sig').replace('endingBuild','portraitBuild').replace("for f in ['fx/badend_loop.ogg'", "for f in ['fx/seeyouagain.wav','art/1.png','fx/badend_loop.ogg'")
exec(s)
assert Path('Here/game/art/1.png').read_bytes()[2048:] in data
