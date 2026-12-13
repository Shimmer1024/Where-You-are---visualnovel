from pathlib import Path
p=Path('Here/build.py')
s=p.read_text('utf-8-sig')
s=s.replace('    if len(text)-last>=8 and segment<12:',"""    if counts[segment]==1:
        emit('$ save_name = progress_name(leg)')
    if (segment<12 or segment>=23) and len(text)-last>=4:""")
s=s.replace("('notify','手机亮|手机振|弹出一条|收到一条|提示音|消息提示|手机震|屏幕亮')","""('coins','一长串硬币'),
                            ('drums','早苗在里面打鼓'),
                            ('keys','敲起.*键盘|敲.*代码|敲下一行|一阵键盘|一阵.*打字|键盘声'),
                            ('buzz','手机.{0,5}[震振]|铃声停了又响|手机在掌心|手机嗡|振了两下'),
                            ('notify','手机亮|弹出一条|收到一条|提示音|消息提示|屏幕亮|电话亮|新消息|消息跳|手机上跳')""")
s=s.replace("吐出|打印机响|递.*纸条|送出一张|打印头","小满.{0,16}(吐出|递|写了|写字)|打印机响|递.*纸条|送出一张|打印头|打印机里取|打印出来的签收单")
s=s.replace('and segment<12:', 'and (segment<12 or segment>=23):')
s=s.replace("    emit('jump fork%d'%i)","    emit('$ save_name = progress_name(leg)')\n    emit('jump fork%d'%i)")
s=s.replace("    if a=='@':", """    if a=='@':""")
p.write_text(s,'utf-8')
p=Path('Here/game/ui.rpy')
s=p.read_text('utf-8-sig').replace('    use slots(True)','    if FilePageName() in ("a","q"):\n        on "show" action FilePage(1)\n    use slots(True)')
s=s.replace('size 16 color "#ffca96"','size 16 color "#ffca96"').replace('xysize (256,144)','xysize (240,135)')
s=s.replace('text place size 21','text place.replace(chr(183),"/") size 21').replace('text place pos','text place.replace(chr(183),"/") pos')
s=s.replace('default ending_id = -1','default ending_id = -1')
p.write_text(s,'utf8')

