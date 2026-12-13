from pathlib import Path
s=Path('testdata/check_release.py').read_text('utf-8-sig').replace('endingBuild','seaBuild').replace("for f in ['fx/badend_loop.ogg'", "for f in ['fx/seeyouagain.wav','fx/badend_loop.ogg'")
exec(s)
assert Path('Here/game/fx/seeyouagain.mp4').read_bytes()[128:8320] not in data
