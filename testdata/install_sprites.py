from pathlib import Path
import re
p=Path('Here/build.py')
s=p.read_text('utf-8-sig').replace("ends = [s[1:]", """portraits = 'wang gu gao yuan sanae ayaka claude lai shimo trump'.split()
assert len(names)==len(keys)==len(portraits)
for stem in portraits:
    if not (root/'game/art/portraits'/(stem+'.png')).is_file():
        raise FileNotFoundError(stem+'.png')
ends = [s[1:]""")
s=s.replace("out = ['define endings = '","out = ['define portrait_files = '+repr(portraits),'define endings = '").replace(" if i<8 else 'hide person'","").replace(" and person<8:",":")
p.write_text(s,'utf8')
p=Path('Here/game/ui.rpy')
s=p.read_text('utf-8-sig')
a=s.index('    def portrait(i):')
b=s.index('define config.version',a)
s=s[:a]+'''    def portrait(i):
        path = "art/portraits/" + portrait_files[i] + ".png"
        width, height = renpy.image_size(path)
        return Transform(path, zoom=float(config.screen_height)/height)

'''+s[b:]
p.write_text(s,'utf8')
p=Path('README.md')
s=p.read_bytes()
a=s.index(b'[art](Here/game/art/)')
b=s.index('### 背景与结局插画'.encode(),a)
md="""### 人物立绘

[portraits/](Here/game/art/portraits/) 里每位角色各用一张透明 PNG。替换立绘时直接覆盖同名文件，保留头顶空白和透明边缘。§ui.rpy§ 的 §portrait(i)§ 根据图片高度等比缩放到游戏画面高度，人物居中显示。

| 索引 | 角色 | 简称 | 立绘 |
| --- | --- | --- | --- |
""".replace("§",chr(96))
stems='wang gu gao yuan sanae ayaka claude lai shimo trump'.split()
for i,(n,k,f) in enumerate(zip('王禾 古天于 高钳 袁富贵 高市早苗 绫华 克劳德 赖清德 施默 特朗普'.split(),'禾古钳贵苗绫克赖默普',stems)):
    md+=f'| {i} | {n} | {k} | [{f}.png](Here/game/art/portraits/{f}.png) |\n'
md+='\n新增角色时同步扩展 §Here/build.py§ 的 §names§、§keys§ 和 §portraits§，按同一顺序分别填写姓名、单字简称和不带扩展名的文件名。运行 §python Here/build.py§ 重新生成脚本，正常对白和分支重玩都会使用新立绘。\n\n'.replace("§",chr(96))
p.write_bytes(s[:a]+md.replace('\n','\r\n').encode()+s[b:])
