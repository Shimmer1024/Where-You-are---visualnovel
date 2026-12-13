from pathlib import Path
import zipfile,json
name='WhereYouAre-1.1.0-win'
with zipfile.ZipFile('testdata/splitBuild/'+name+'.zip') as z:
    assert z.testzip() is None
    assert name+'/有你的地方.exe' in z.namelist()
    info=json.loads(z.read(name+'/game/cache/build_info.json'))
    assert info['version']=='1.1.0'
    data=z.read(name+'/game/archive.rpa')
    files=list(Path('Here/game/art/portraits').glob('*.png'))
    assert len(files)==10
    for f in files+[Path('Here/game/fx/seeyouagain.wav'),Path('Here/game/fx/badend_loop.ogg')]:
        assert f.read_bytes()[2048:] in data,f
    print(info['version'],len(files))
