from pathlib import Path
p=Path('Here/build.py')
s=p.read_text('utf8').replace('assert 0<=int(n)<28','assert 0<=int(n)<28 or int(n) in (40,41)').replace("'18':'surf'","'18':'surf','40':'surf'")
s=s.replace("        if idx in (0,2,3,4,10):\n            dialogue('后来，我在学校的金智楼坠楼自尽。')\n","").replace('The last say may be appended above. Cue it before the player reads it.','Cue the music before the final line written in story.txt.')
p.write_text(s,'utf8')
p=Path('Here/game/ui.rpy')
s=p.read_text('utf8')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
rep('define config.version = "1.1.1"','''define config.version = "1.1.2"
define config.default_afm_time = 17
define config.default_afm_enable = False
init python:
    # Route keyboard shortcuts through the same confirmation as the dialogue bar.
    config.keymap["story_skip"] = config.keymap["skip"] + config.keymap["toggle_skip"] + config.keymap["fast_skip"]
    for skip_key in ("skip","toggle_skip","fast_skip"):
        config.keymap[skip_key] = []
''')
rep('    def backdrop(i):','''    ferry_views = {4:("ferry",0),16:("ferry",1),5:("ferry",2),40:("ferry",3),
                   17:("ferry_inside",0),18:("ferry_inside",1),19:("ferry_inside",2),41:("ferry_inside",3)}
    def backdrop(i):
        if i in ferry_views:
            sheet, pane = ferry_views[i]
            return Transform("art/"+sheet+".png", crop=(836*(pane%2)+6,470*(pane//2)+5,824,460), size=(1280,720))''')
rep('("继续上次",Continue())','("继续上次",Confirm("确定载入最近的存档吗？",Continue(confirm=False),confirm_selected=True))')
rep('action (FileSave(i) if saving else FileLoad(i))','''action (FileSave(i, confirm=True) if saving else Confirm("确定载入这个存档吗？未保存的进度会丢失。",FileLoad(i,confirm=False),confirm_selected=True))''')
rep('    hbox:\n        pos (614,516)','''    $ skip_target = "replay%d" % leg if leg < 12 else "finish%d" % (leg-12)
    $ skip_prompt = "确定快进到下一个选择点吗？" if leg < 12 else "确定快进到本分支的结局画面吗？"
    $ skip_action = Confirm(skip_prompt,[Preference("auto-forward","disable"),Stop("sound"),Jump(skip_target)],confirm_selected=True)
    key "story_skip" action skip_action
    hbox:
        pos (538,516)''')
rep('        $ skip_target = "replay%d" % leg if leg < 12 else "finish%d" % (leg-12)\n','')
rep('("快进",[Stop("sound"),Jump(skip_target)])','("暂停自动" if preferences.afm_enable else "自动播放",[Preference("auto-forward time",17),Preference("auto-forward","toggle")]),("快进",skip_action)')
rep('button id caption action act xsize 98 padding (5,9):','button id caption action act xsize 98 padding (5,9) background ("#a34838" if caption=="暂停自动" else "#10273bef") hover_background "#ab493a":')
rep('在日本读完高中，来中国上大学','中日混血，在日本读完高中，来中国上大学')
p.write_text(s,'utf8')
