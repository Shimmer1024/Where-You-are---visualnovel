from pathlib import Path
import zipfile,json
name="WhereYouAre-1.0-win"
p=Path("testdata/endingBuild")/(name+".zip")
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    assert json.loads(z.read(name+"/game/cache/build_info.json"))['version']=='1.0'
    assert name+"/有你的地方.exe" in z.namelist()
    assert not any('/saves/' in f or f.endswith(('probe.rpy','story.txt','badend.wav','badend.mp3')) for f in z.namelist())
    data=z.read(name+"/game/archive.rpa")
    for f in ['fx/badend_loop.ogg','art/9.png','art/10.png','art/11.png']:
        assert (Path('Here/game')/f).read_bytes()[64:4160] in data, f
    print('Verified package contents',p.stat().st_size)
