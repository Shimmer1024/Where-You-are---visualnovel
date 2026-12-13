define config.thumbnail_width = 268
define config.thumbnail_height = 151
define config.name = "有你的地方"
define config.screen_width = 1280
define config.screen_height = 720
define config.save_directory = "WhereYouAre-261213-v2"
define config.window = "hide"
define config.has_sound = True
define config.has_music = False
define config.has_voice = False
define config.game_menu_action = ShowMenu("pause_menu")
define config.rollback_enabled = True
default persistent.found = set()
default place = ""
style default:
    font "SourceHanSansLite.ttf"
    size 27
    color "#fff8eb"
    language "eastasian"
style button:
    activate_sound "fx/tap.wav"
    background "#10273bef"
    hover_background "#ab493a"
    padding (24,10)
style button_text:
    color "#fff6de"
    insensitive_color "#8897a3"
    hover_color "#ffffff"
    size 24
    xalign 0.5
init python:
    def backdrop(i):
        j = i % 4
        return Transform("art/%d.png" % (2+i//4), crop=(836*(j%2)+6,470*(j//2)+5,824,460), size=(1280,720))
    def portrait(i):
        x,w = [(0,409),(416,413),(838,415),(1265,407),(0,414),(421,381),(811,456),(1275,397)][i]
        return Transform("art/%d.png" % (i//4),crop=(x,0,w,941),zoom=.765)

define config.version = "2.0"
define config.confirm_screen = True
define config.quit_action = Quit(confirm=True)
define config.check_conflicting_properties = True
define nodes = ["成果展的照片","明天再说","错过的回信","账号认证","宁波出港","驾驶舱","海上检查","直升机","歌舞伎町","失物招领","星期六的约定","纸条的去向"]
define routes = ["早苗线", "绫华线", "克劳德线"]
default persistent.unlocked = set()
default persistent.picked = set()
default leg = 0
default gate = 0
default page_no = 0
default ending_id = -1
init python:
    def progress_name(part):
        if part < 12:
            return "主线  %02d / 12    %s" % (part+1,nodes[part])
        if part < 23:
            return "分支  %02d    另一种结局" % (part-11)
        return "终章    " + routes[part-23]
    def confirmation_text(message):
        return {layout.QUIT:"确定要退出游戏吗？",layout.MAIN_MENU:"要回到主菜单吗？未保存的进度会丢失。",
                layout.LOADING:"读取存档会替换当前进度，确定继续吗？",
                layout.OVERWRITE_SAVE:"这个位置已有存档，确定覆盖吗？",
                layout.FAST_SKIP_UNSEEN:"要跳过尚未读过的对白吗？"}.get(message,message)

label main_menu:
    call screen main_menu
    return

screen main_menu():
    use probe
    tag menu
    add backdrop(0)
    add Solid("#0a2134ed") xsize 516
    add Solid("#f6bc80") pos (64,68) xysize (54,4)
    text "下北泽   /   SIDE B" pos (64,87) size 21 color "#f6bc80"
    text "有你的地方" pos (60,126) size 73
    vbox:
        pos (64,257)
        spacing 8
        for caption,act in [("开始旅程",Start()),("继续上次",Continue()),("读取存档",ShowMenu("load")),("剧情分支",ShowMenu("branches")),("游戏设置",ShowMenu("settings")),("退出游戏",Quit(confirm=True))]:
            textbutton caption action act xsize 350 ysize 48 background "#244157" hover_background "#a84434" text_size 23
    $ collected = len(persistent.found)
    text "结局收集    [collected]  /  14" pos (64,607) color "#ffc995" size 20
    text "架空喜剧  /  含校园霸凌、自杀及意外死亡情节" pos (64,650) size 17
    key "game_menu" action Quit(confirm=True)

screen confirm(message, yes_action, no_action):
    use probe
    modal True
    zorder 300
    add Solid("#061929ad")
    frame:
        align (.5,.5)
        xsize 660
        padding (42,38)
        background "#122f45"
        vbox:
            spacing 28
            text "请确认" color "#ffc994" size 22
            text confirmation_text(message) size 27
            hbox:
                spacing 18
                textbutton "取消" action no_action xsize 264
                textbutton "确定" action yes_action xsize 264 background "#a54535" hover_background "#c45644"
    key "game_menu" action no_action

screen panel_heading(heading):
    use probe
    add backdrop(9)
    add Solid("#081e31ee")
    text heading pos (72,43) size 42
    textbutton "返回" action Return() pos (1090,48) xsize 120 text_size 21
    key "game_menu" action Return()

screen pause_menu():
    tag menu
    use panel_heading("游戏菜单")
    vbox:
        pos (78,155)
        spacing 13
        for caption,act in [("继续阅读",Return()),("保存进度",ShowMenu("save")),("读取存档",ShowMenu("load")),("剧情分支",ShowMenu("branches")),("游戏设置",ShowMenu("settings")),("返回主菜单",MainMenu()),("退出游戏",Quit(confirm=True))]:
            textbutton caption action act xsize 355 background "#23465e" hover_background "#aa4739"
    add backdrop(0) pos (527,170) xysize (640,360)
    text progress_name(leg) pos (527,548) color "#ffca96"
    text place.replace(chr(183),"/") pos (527,600) size 22 xmaximum 657

screen settings():
    tag menu
    use panel_heading("游戏设置")
    vbox:
        pos (115,163)
        spacing 27
        text "音效音量" color "#ffca96"
        hbox:
            spacing 22
            bar value Preference("sound volume") xysize (530,24) yalign .5 left_bar Solid("#ffa878") right_bar Solid("#446076") thumb Solid("#ffeecc",xsize=8)
            textbutton ("恢复声音" if preferences.get_mute("sfx") else "静音") action ToggleMute("sfx") xsize 178
            textbutton "试听铃声" action Play("sound","fx/cat.wav")
        text "显示模式" color "#ffca96"
        hbox:
            spacing 22
            textbutton "窗口" action Preference("display","window") xsize 200 selected_background "#ad5139"
            textbutton "全屏" action Preference("display","fullscreen") xsize 200 selected_background "#ad5139"
        text "文字显示速度" color "#ffca96"
        hbox:
            spacing 22
            for speed,caption in [(24,"舒缓"),(52,"标准"),(95,"快速"),(0,"立即显示")]:
                textbutton caption action Preference("text speed",speed) xsize 200 selected_background "#ad5139"
        text "空格推进  /  鼠标滚轮回退  /  右键或 Esc 打开游戏菜单" size 21 color "#b5cad4"

screen branches():
    tag menu
    default selected_node = min(gate,11)
    use panel_heading("剧情分支")
    $ collected = len(persistent.found)
    text "已收集  [collected] / 14  个结局" pos (320,63) size 21 color "#ffca96"
    for i,title in enumerate(nodes):
        $ opened = i in persistent.unlocked
        $ current = not main_menu and i == gate
        $ node_text = "%02d    %s" % (i+1,title if opened or current else "未到达")
        button:
            pos (72+(i//6)*251,143+(i%6)*81)
            xysize (237,67)
            background ("#9f4634" if selected_node==i else "#23455c")
            hover_background "#b2553e"
            action SetScreenVariable("selected_node",i)
            text node_text size 21 yalign .5 color ("#fff7e0" if opened or current else "#9ab3c2")
            if current:
                add Solid("#ffd188") xysize (5,42) xoffset -17
    $ pick = selected_node
    frame:
        pos (595,143)
        xysize (611,472)
        padding (28,22)
        background "#17364b"
        vbox:
            spacing 14
            $ fork_title = "分支 %02d   /   "%(pick+1)
            text (fork_title + (nodes[pick] if pick in persistent.unlocked else "未解锁")) color "#ffca96" size 25
            if pick in persistent.unlocked:
                for j,opt in enumerate(paths[pick]):
                    $ visited = (pick,j) in persistent.picked
                    $ target = (11+j if pick==11 else pick)
                    $ result = ("前往第 %02d 个分支"%(pick+2) if j==0 and pick<11 else (endings[target] if endings[target] in persistent.found else "未知结局"))
                    text opt size 21 xmaximum 549
                    text (("已选    " if visited else "未选    ") + result) size 18 color ("#87e5d3" if visited else "#adc0cd")
            else:
                text "推进主线到这个选择点，即可查看两侧的去向。" size 21
        if main_menu and pick in persistent.unlocked:
            textbutton "从这里重新选择" action Start("replay%d"%pick) yalign 1.0 xsize 300 text_size 21 background "#994335" hover_background "#bd5542"
    text ("点击已解锁的分支，可以重新选择。" if main_menu else "金色标记表示当前分支。回到主菜单后可以从已到达的选择点重玩。") pos (72,647) size 20 color "#d5e0e4"

screen save():
    tag menu
    if FilePageName() in ("a","q"):
        on "show" action FilePage(1)
    use slots(True)
screen load():
    tag menu
    use slots(False)
screen slots(saving):
    use panel_heading("保存进度" if saving else "读取存档")
    grid 3 2:
        pos (72,151)
        spacing 21
        for i in range(1,7):
            button:
                xysize (362,222)
                background "#214459"
                hover_background "#a34838"
                action (FileSave(i) if saving else FileLoad(i))
                vbox:
                    spacing 5
                    add FileScreenshot(i) xysize (240,135)
                    text FileTime(i,format="%m/%d   %H:%M",empty="空白") size 19
                    text FileSaveName(i) size 16 color "#ffca96"
    hbox:
        pos (72,630)
        spacing 12
        for pg in [1,2,3,4]:
            textbutton str(pg) action FilePage(pg) selected_background "#a34838"
        if not saving:
            textbutton "自动存档" action FilePage("auto")

screen hud():
    frame:
        pos (26,22)
        padding (16,10)
        background "#0a2239db"
        text place.replace(chr(183),"/") size 21 xmaximum 720
    button:
        pos (842,22)
        xysize (412,75)
        padding (16,9)
        background "#0a2239e8"
        hover_background "#285169"
        action ShowMenu("branches")
        vbox:
            spacing 10
            $ amount = min(page_no,leg_sizes[leg])
            $ meter = "%d / %d"%(amount,leg_sizes[leg])
            fixed:
                xysize (380,27)
                text progress_name(leg) size 20 color "#ffe4c1"
                text meter size 18 xalign 1.0
            fixed:
                xysize (380,5)
                add Solid("#50697b")
                add Solid("#ffbd80") xsize max(1,int(380*amount/leg_sizes[leg]))
screen say(who,what):
    use probe
    use hud
    window:
        id "window"
        background "#0a1d32f5"
        xysize (1280,213)
        yalign 1.0
        padding (0,0)
        add Solid("#f6b77b") xysize (76,4) xpos 72
        text (who or "王禾  /  独白") id "who" pos (72,18) color "#ffc18a" size 25
        text what id "what" pos (72,66) xmaximum 1136 size 27 line_spacing 4
    hbox:
        pos (614,516)
        spacing 3
        for caption,act in [("回退",Rollback()),("快进",Skip()),("存档",ShowMenu("save")),("读档",ShowMenu("load")),("分支",ShowMenu("branches")),("菜单",ShowMenu("pause_menu"))]:
            textbutton caption action act text_size 18 xsize 98 padding (5,9)
screen choice(items):
    use probe
    add Solid("#08182e88")
    use hud
    vbox:
        align (.5,.5)
        spacing 16
        text ("分支 %02d   /   %s"%(gate+1,nodes[gate])) xalign .5 color "#ffcd99" outlines [(3,"#0a1d32",0,0)]
        for j,item in enumerate(items):
            textbutton (("已选过    " if (gate,j) in persistent.picked else "")+item.caption) action item.action xsize 880 ysize 74
    textbutton "游戏菜单" action ShowMenu("pause_menu") pos (1060,615)
screen finale(idx):
    use probe
    add backdrop(([11,8,3][idx-11] if idx>=11 else 0))
    add Solid("#071a2dcc")
    vbox:
        align (.5,.5)
        spacing 24
        text (("HAPPY END" if idx>=11 else "BAD END")+"    /    %02d"%(idx+1)) color "#ffc58a" size 24 xalign .5
        text endings[idx] size 68 xalign .5
        text ("已收集  %d / 14  个结局"%len(persistent.found)) size 21 xalign .5
        null height 16
        hbox:
            spacing 20
            textbutton "查看分支" action ShowMenu("branches")
            textbutton "返回主菜单" action Return()


