from pathlib import Path
p=Path('Here/story.txt')
s=p.read_text('utf8')
for line,scene in [
('我把猫翻个面','9 绿篷唱片行  /  柜台边'),
('推开门，我忽然','0 下北泽  /  回程巴士'),
('身后响起一片快门声','12 金智楼前  /  移动书写平台展位'),
('这是我头一次知道，有些事','13 男寝  /  熄灯前'),
('去年的生日在期中','13 去年  /  寝室里的生日面'),
('我把手机搁在膝盖','16 宁波港  /  检票口'),
('当初做它，是因为','1 回忆  /  金智楼'),
('他说了声「对不住」','19 东海  /  演示录像'),
('走廊尽头传来一声尖叫','20 排练场  /  侧台'),
('搬进新家的第一天','25 宁波  /  两个人的工作台'),
('我睁开一只眼。掌心里','24 新家  /  晚饭前')]:
    assert s.count('\n'+line)==1,line
    s=s.replace('\n'+line,'\n@'+scene+'\n'+line)
s=s.replace('那张毕业合影里，高钳罕见地穿着一双皮鞋。','那张毕业合影里，高钳罕见地光着脚。')
p.write_text(s,'utf8')
p=Path('Here/build.py')
s=p.read_text('utf-8-sig').replace('and len(text)-last>=4:',"and (len(text)-last>=4 or '早苗在里面打鼓' in s):")
s=s.replace('    global actor\n    actor = None','    global actor\n    actor = None')
s=s.replace("    emit('scene expression backdrop(%s) as bg with dissolve'%n)",'''    transition = 'fade' if any(word in title for word in ('回忆','去年','篇','两年后','次日','第一章','第二章','第三章')) else 'dissolve'
    emit('scene expression backdrop(%s) as bg with %s'%(n,transition))''')
s=s.replace("    if counts[segment]==1:",'''    if counts[segment]==1:''')
p.write_text(s,'utf8')

