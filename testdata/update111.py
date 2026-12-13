from pathlib import Path
def edit(name,*changes):
 p=Path(name)
 s=p.read_text('utf8')
 for a,b in changes:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,'utf8')
edit('Here/build.py',('for stem in portraits:',"""portraits.append('lai_dress')
keys += '裙'
names.append('赖清德')
for stem in portraits:"""),("out = ['define portrait_files", "out = ['define cast_names = '+repr(names[:-1]),'define portrait_files"),("def dialogue(s):", """def show_actor(i):
    emit('show expression portrait(%d) as person at center'%i)
    emit('$ persistent.met.add(%d)'%i)
    if i == 10:
        emit('$ persistent.met.add(7)')
def dialogue(s):"""),("            emit('show expression portrait(%d) as person at center'%i)","            show_actor(i)"),("        emit('show expression portrait(%d) as person at center'%person)","        show_actor(person)"))
edit('Here/story.txt',('一个穿碎花长裙的男人','一个穿淡紫色蕾丝长裙的男人'),('赖 拜托，别拍。','裙 拜托，别拍。'),('赖 谢谢。我叫赖清德。','裙 谢谢。我叫赖清德。'),('赖 啊，别动别动，你再一走，我就要被你包装好了。','''裙 啊，别动别动，你再一走，我就要被你包装好了。
桌布底下伸进来一只手，摸索两下，把纸卷捡走了。
古 王禾，找着了！你那边松一下，我往回收。
禾 别收！这头有人！
古 你上次说这话的时候，那头是我一只袜子。
古天于掀开桌布，和赖先生对上了眼。
他很有礼貌地放下了桌布。
古 王禾。
禾 在。
古 我好像进人家试衣间了。
裙 这是你们的展台。该出去的是我。麻烦你先把脚抬一下。
古天于抬起左脚。
裙 另外一只。
他抬起右脚，把左脚放回了裙摆上。
赖先生闭了闭眼。古天于蹲下去，抱着膝盖，在原地很努力地跳了一下。我趁机把裙摆抽了出来。
隔壁传来一阵掌声。理发机器人刚给一颗猕猴桃剃出了中分。
裙 刚才那一下……外头看得见吗？
古 看不见。我拿海报挡着呢。
海报上印着四个大字。欢迎体验。
我把海报翻了个面。赖先生总算松开小包，低头去找别针。找了一会儿，他下意识地在腰两侧摸了两把，摸了个空。
裙 唉。我做了二十年生意，天天跟客人讲，口袋破坏线条。
裙 今天从更衣室走到这儿，手机掉了三回。第四回弯腰去捡，别针也掉了。
古 您要多大个口袋？
裙 放得下手机就好。
他瞥了一眼地上的小包。
裙 最好还放得下这个。
古天于撕了张废图纸，按着小包描了个轮廓。赖先生接过笔，往旁边又让了两指。
裙 要留缝份。还有，手伸进去，得有余地握住东西再拿出来。
我看着他比画。刚才拿包遮脸的那只手，这会儿把纸往自己裙子上一按，转过来，问我们这个位置好不好看。
禾 好看。
裙 我问的是口袋。
禾 我说的是裙子。
他把图纸折了两折，想揣起来，又在腰上摸了个空。
裙 ……小古，借你口袋用一下。
古 行。您走的时候记得找我要。上回王禾借过一次，我替他洗了两张电影票。'''),('我们俩花了三分钟把彼此拆开。','古天于放下帘子，回去守展台。我们俩花了三分钟把彼此拆开。'),('赖 以前做过伞','裙 以前做过伞'),('赖 她钉的','裙 她钉的'),('赖 连我袖子','裙 连我袖子'),('赖 王先生，趁现在。','裙 王先生，趁现在。'),('赖 我新做的。裙子','裙 我新做的。裙子'),('早苗把手伸给我。她的手也有点凉。','''他从另一边口袋里掏出一张叠得方方正正的纸。铅笔画的小包旁边，歪歪扭扭签着古天于的大名。
裙 我特意让他签的。小古说他这辈子头一张拿到钱的设计图，居然没通电。
早苗把手伸给我。她的手也有点凉。'''))
edit('Here/game/ui.rpy',('"WhereYouAre-261213-v2"','"WhereYouAre-Release" if "archive" in config.archives else "WhereYouAre-261213-v2"'),('"1.1.0"','"1.1.1"'),('default persistent.found','default persistent.met = set()\ndefault persistent.found'),('pos (64,257)','pos (64,207)'),('("剧情分支",ShowMenu("branches")),("游戏设置"','("剧情分支",ShowMenu("branches")),("角色图鉴",ShowMenu("gallery")),("游戏设置"'),('layout.OVERWRITE_SAVE:', 'layout.DELETE_SAVE:"确定删除这个存档吗？删除后无法恢复。图鉴和结局收集会保留。",\n                layout.OVERWRITE_SAVE:'),('            button:\n                xysize (362,222)','            fixed:\n                xysize (362,222)\n                button:\n                    xysize (362,222)'))
p=Path('Here/game/ui.rpy')
s=p.read_text('utf8')
i=s.index('                background "#214459"',s.index('screen slots'))
j=s.index('    hbox:',i)
s=s[:i]+''.join('    '+line for line in s[i:j].splitlines(True))+'''                if FileLoadable(i):
                    textbutton "删除" action FileDelete(i, confirm=True) pos (277,143) padding (12,7) text_size 18 background "#763d3c" hover_background "#bb493b"
'''+s[j:]
p.write_text(s,'utf8')
