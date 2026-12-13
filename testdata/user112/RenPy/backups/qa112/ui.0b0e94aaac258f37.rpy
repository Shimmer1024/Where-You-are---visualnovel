define config.thumbnail_width = 268
define config.thumbnail_height = 151
define config.name = "有你的地方"
define config.screen_width = 1280
define config.screen_height = 720
define config.save_directory = "WhereYouAre-Release" if "archive" in config.archives else "WhereYouAre-261213-v2"
define config.window = "hide"
define config.has_sound = True
define config.has_music = False
define config.has_voice = False
define config.game_menu_action = ShowMenu("pause_menu")
define config.rollback_enabled = True
default persistent.met = set()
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
    renpy.music.register_channel("badtheme", mixer="sfx", loop=True, stop_on_mute=False)
    ferry_views = {4:("ferry",0),16:("ferry",1),5:("ferry",2),40:("ferry",3),
                   17:("ferry_inside",0),18:("ferry_inside",1),19:("ferry_inside",2),41:("ferry_inside",3)}
    def backdrop(i):
        if i in ferry_views:
            sheet, pane = ferry_views[i]
            return Transform("art/"+sheet+".png", crop=(836*(pane%2)+6,470*(pane//2)+5,824,460), size=(1280,720))
        j = i % 4
        return Transform("art/%d.png" % (2+i//4), crop=(836*(j%2)+6,470*(j//2)+5,824,460), size=(1280,720))
    def portrait(i):
        path = "art/portraits/" + portrait_files[i] + ".png"
        width, height = renpy.image_size(path)
        return Transform(path, zoom=float(config.screen_height)/height)

define config.version = "1.1.2"
define config.default_afm_time = 17
define config.default_afm_enable = False
init python:
    # Route keyboard shortcuts through the same confirmation as the dialogue bar.
    config.keymap["story_skip"] = config.keymap["skip"] + config.keymap["toggle_skip"] + config.keymap["fast_skip"]
    for skip_key in ("skip","toggle_skip","fast_skip"):
        config.keymap[skip_key] = []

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
                layout.DELETE_SAVE:"确定删除这个存档吗？删除后无法恢复。图鉴和结局收集会保留。",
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
        pos (64,207)
        spacing 8
        for caption,act in [("开始旅程",Start()),("继续上次",Confirm("确定载入最近的存档吗？",Continue(confirm=False),confirm_selected=True)),("读取存档",ShowMenu("load")),("剧情分支",ShowMenu("branches")),("角色图鉴",ShowMenu("gallery")),("游戏设置",ShowMenu("settings")),("退出游戏",Quit(confirm=True))]:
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
        for caption,act in [("继续阅读",Return()),("保存进度",ShowMenu("save")),("读取存档",ShowMenu("load")),("剧情分支",ShowMenu("branches")),("角色图鉴",ShowMenu("gallery")),("游戏设置",ShowMenu("settings")),("返回主菜单",MainMenu()),("退出游戏",Quit(confirm=True))]:
            textbutton caption action act xsize 355 background "#23465e" hover_background "#aa4739"
    add backdrop(0) pos (527,170) xysize (640,360)
    text progress_name(leg) pos (527,548) color "#ffca96"
    text place.replace(chr(183),"/") pos (527,600) size 22 xmaximum 657

screen settings():
    tag menu
    use panel_heading("游戏设置")
    use spoiler_toggle(804,44)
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

default persistent.show_bad = False
define flow_short = ["成果展","明天","回信","认证","出港","掌舵","海检","飞行","新宿","失物","约定","纸条"]
init python:
    class RouteLines(renpy.Displayable):
        def __init__(self, taken):
            super(RouteLines,self).__init__()
            self.taken = taken
        def render(self,width,height,st,at):
            result = renpy.Render(1280,720)
            c = result.canvas()
            def link(x,y,u,v,key,hue):
                color = hue if key in self.taken else "#788799"
                c.line(color,(x,y),(u,v),3 if key in self.taken else 2)
                dx = (u>x)-(u<x)
                dy = (v>y)-(v<y)
                c.polygon(color,[(u,v),(u-7*dx-4*dy,v-7*dy+4*dx),(u-7*dx+4*dy,v-7*dy-4*dx)])
            for i in range(11):
                x = 74+i*90
                sign = 1 if i%2 else -1
                link(x+36,311,x+53,311,(i,0),"#ffcc88")
                link(x,311+sign*33,x,311+sign*92,(i,1),"#ff867e")
            c.line("#788799",(1100,311),(1123,311),2)
            for j in range(3):
                y = 311+126*(j-1)
                color = "#70e4c2" if (11,j) in self.taken else "#788799"
                if y!=311:
                    c.line(color,(1123,311),(1123,y),2)
                link(1123,y,1139,y,(11,j),"#70e4c2")
            return result

screen branches():
    use probe
    tag menu
    default reveal = False
    default focus_id = (12+ending_id if ending_id>=0 and not main_menu else min(gate,11))
    $ collected = len(persistent.found)
    $ numbad = sum(1 for e in endings[:11] if e in persistent.found)
    $ numgood = collected - numbad
    $ pick = min(focus_id-12,11) if focus_id>=12 else focus_id
    $ known = pick in persistent.unlocked
    $ active = -1 if main_menu else (12+ending_id if ending_id>=0 else gate)
    add backdrop(27)
    add Solid("#061322ed")
    text "剧情树" pos (36,24) size 39
    text "12 个选择点     /     14 个结局" pos (195,41) size 19 color "#bfccda"
    text ("已收集   %d / 14     %.1f%%"%(collected,100.0*collected/14)) pos (527,36) color "#ffd095" size 23
    textbutton ("隐藏未读剧情" if reveal else "查看完整剧情树") action ToggleScreenVariable("reveal") pos (844,26) xsize 248 text_size 20 background "#2c5063" hover_background "#a44737"
    textbutton "返回" action Return() pos (1112,26) xsize 130 text_size 20
    key "game_menu" action Return()
    for x,span,caption in [(36,348,"第一章    校园"),(396,348,"第二章    宁波与海上"),(756,258,"第三章    东京"),(1026,216,"终章    下北泽")]:
        add Solid("#65778b") pos (x,93) xysize (span,1)
        text caption pos (x,100) size 17 color "#bfccd6"
    add RouteLines(frozenset(persistent.picked))
    for k in range(26):
        $ trunk = k<12
        $ bad = 12<=k<23
        $ reached = k in persistent.unlocked if trunk else endings[k-12] in persistent.found
        $ x = 74+90*(k%12) if k<23 else 1190
        $ y = 311 if trunk else (185+252*(k%2) if bad else 185+126*(k-23))
        $ w = 72 if trunk else (92 if bad else 100)
        $ accent = "#f6cb93" if trunk else ("#ff9186" if bad else "#8ceccf")
        $ fill = "#304c60" if trunk else ("#592b36" if bad else "#164b49")
        $ border = "#fff1cd" if k==focus_id else (accent if reached else "#506073")
        $ tagtext = ("%02d"%(k+1)) if trunk else (("BE" if bad else "HE")+" %02d"%(k-11))
        $ title = (flow_short[k] if trunk else endings[k-12]) if reached or reveal else ("未到达" if trunk else "？？？")
        button:
            pos (x-w//2,y-33)
            xysize (w,66)
            padding (0,0)
            background Solid(border)
            hover_background Solid("#fff4ce")
            action SetScreenVariable("focus_id",k)
            fixed:
                pos (2,2)
                xysize (w-4,62)
                add Solid(fill if reached or k==focus_id else "#142434")
                add Solid(accent) ysize 3
                text tagtext xalign .5 ypos 7 size 16 color accent
                text title xalign .5 ypos 31 size (16 if len(title)>4 else 18) color ("#fff6e1" if reached or reveal else "#a4b2c1")
        if k==active:
            text "当前" pos (x+17,y-51) size 14 color "#ffe1a4" outlines [(2,"#101927",0,0)]
    add Solid("#0b1d2cf5") pos (0,496) xysize (1280,224)
    add Solid("#546478") pos (36,496) xysize (1206,1)
    $ selected_title = nodes[pick] if focus_id<12 else endings[focus_id-12]
    $ readable = reveal or (known if focus_id<12 else endings[focus_id-12] in persistent.found)
    text (("选择点 %02d   /   "%(pick+1) if focus_id<12 else "结局 %02d   /   "%(focus_id-11))+(selected_title if readable else "未解锁")) pos (38,515) size 23 color "#ffcf98"
    text ("坏结局  %d / 11"%numbad) pos (884,517) size 19 color "#ff9489"
    text ("好结局  %d / 3"%numgood) pos (1072,517) size 19 color "#8ceccf"
    if reveal or known:
        for j,opt in enumerate(paths[pick]):
            $ eid = 11+j if pick==11 else pick
            $ dest = ("选择点 %02d"%(pick+2) if reveal or (pick,0) in persistent.picked else "未知去向") if pick<11 and j==0 else (endings[eid] if reveal or endings[eid] in persistent.found else "未知去向")
            if focus_id<12 or (pick==11 and focus_id==23+j) or (pick<11 and j==1):
                $ line_y = 557+(j*32 if focus_id<12 else 0)
                text ("已选" if (pick,j) in persistent.picked else "未选") pos (40,line_y) size 18 color "#9fbacf"
                text opt pos (112,line_y) size 19
                text ("到达    "+dest) pos (637,line_y) size 19 color "#ffd3a3"
    else:
        text "点击节点查看路线。开启完整视图会显示所有选项和结局名称。" pos (38,564) size 20 color "#c1d0dd"
    if known and main_menu:
        textbutton "从这一选择点重玩" pos (948,568) xsize 282 text_size 20 action Start("replay%d"%pick) background "#964535" hover_background "#c85b41"
    text ("完整视图仅展示剧情，不会解锁进度。" if reveal else "未读内容已隐藏。亮色连线标记已选路线。") pos (38,665) size 18 color "#bacbd6"
    if not main_menu:
        text "可在主菜单重玩已到达的选择点" pos (950,666) size 18 color "#bacbd6"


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
            fixed:
                xysize (362,222)
                button:
                    xysize (362,222)
                    background "#214459"
                    hover_background "#a34838"
                    action (FileSave(i, confirm=True) if saving else Confirm("确定载入这个存档吗？未保存的进度会丢失。",FileLoad(i,confirm=False),confirm_selected=True))
                    vbox:
                        spacing 5
                        add FileScreenshot(i) xysize (240,135)
                        text FileTime(i,format="%m/%d   %H:%M",empty="空白") size 19
                        text FileSaveName(i) size 16 color "#ffca96"
                if FileLoadable(i):
                    textbutton "删除" action FileDelete(i, confirm=True) pos (277,143) padding (12,7) text_size 18 background "#763d3c" hover_background "#bb493b"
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
    $ skip_target = "replay%d" % leg if leg < 12 else "finish%d" % (leg-12)
    $ skip_prompt = "确定快进到下一个选择点吗？" if leg < 12 else "确定快进到本分支的结局画面吗？"
    $ skip_action = Confirm(skip_prompt,[Preference("auto-forward","disable"),Stop("sound"),Jump(skip_target)],confirm_selected=True)
    key "story_skip" action skip_action
    hbox:
        pos (538,516)
        spacing 3
        for caption,act in [("回退",Rollback()),("暂停自动" if preferences.afm_enable else "自动播放",[Preference("auto-forward time",17),Preference("auto-forward","toggle")]),("快进",skip_action),("存档",ShowMenu("save")),("读档",ShowMenu("load")),("分支",ShowMenu("branches")),("菜单",ShowMenu("pause_menu"))]:
            button id caption action act xsize 98 padding (5,9) background ("#a34838" if caption=="暂停自动" else "#10273bef") hover_background "#ab493a":
                text caption size 18 xalign .5 insensitive_color "#8897a3"
screen spoiler_toggle(px,py):
    textbutton ("坏结局提示    开" if persistent.show_bad else "坏结局提示    关") action ToggleField(persistent,"show_bad") pos (px,py) xsize 240 text_size 21 background ("#93403b" if persistent.show_bad else "#26455a") hover_background "#a54e3c"

screen choice(items):
    use probe
    add Solid("#08182e88")
    use hud
    vbox:
        align (.5,.5)
        spacing 16
        text ("分支 %02d   /   %s"%(gate+1,nodes[gate])) xalign .5 color "#ffcd99" outlines [(3,"#0a1d32",0,0)]
        for j,item in enumerate(items):
            $ danger = persistent.show_bad and gate < 11 and j==1
            $ prefix = ("【坏结局】  " if danger else "") + ("已选过    " if (gate,j) in persistent.picked else "")
            textbutton (prefix+item.caption) action item.action xsize 920 ysize 74 text_color ("#ff9984" if danger else "#fff6de")
    use spoiler_toggle(60,615)
    textbutton "游戏菜单" action ShowMenu("pause_menu") pos (1060,615)
screen finale(idx):
    use probe
    add backdrop(([11,8,3][idx-11] if idx>=11 else 28+idx))
    add Solid("#071a2dcc" if idx>=11 else "#071a2d99")
    vbox:
        align (.5,.5)
        spacing 24
        text (("HAPPY END" if idx>=11 else "BAD END")+"    /    %02d"%(idx+1)) color "#ffc58a" size 24 xalign .5
        text endings[idx] size 68 xalign .5
        text ("已收集  %d / 14  个结局"%len(persistent.found)) size 21 xalign .5
        null height 16
        hbox:
            spacing 20
            if idx < 11:
                button id "retry" action Jump("replay%d" % idx) background "#964535" hover_background "#c85b41":
                    text "重新选择" size 24
            textbutton "查看分支" action ShowMenu("branches")
            textbutton "返回主菜单" action Return()




define biographies = (
    "宁波来的机器人工程学生。擅长把坏掉的东西修好，轮到自己开口，常常要先在心里排练三遍。随身带着一台叫小满的道歉机。",
    "王禾的室友，自动化专业。能在一堆报错里一眼找到问题，也能在朋友说没事的时候，听出那句没说完的话。",
    "来自福州，学的是船舶制造。脚上那双拖鞋的出勤率比他本人还高。爱打游戏，对船也颇有研究。",
    "重庆来的金融系同学。习惯用预算解决问题。跟他一起出门，最难回答的往往是他那句，够不够？",
    "王禾在下北泽认识的鼓手，如今成了日本首相。日程排得很满，敲起鼓来，还是当年那股不肯让拍子的劲儿。",
    "中日混血，在日本读完高中，来中国上大学，成了王禾的同学。能在两种语言之间来回切换，偏偏有些话用哪一种都难开口。",
    "住在王禾手机里的人工智能。写程序、排行程都很在行。嘴上总嫌用户麻烦，回消息却比谁都快。",
    "来自金门的布商，做过伞，也懂裁缝。出门随身带账本。要想知道他哪天过得开心，得看那天的支出明细。",
    "王禾的同学，消息灵通，热心帮忙。托他找一个人，他能从打印店抱回整整一摞。",
    "早苗的义父，美国总统。热衷给女儿安排相亲，自认非常懂得控制发言时间，尤其擅长把童年讲成一个独立章节。",
)
screen gallery():
    tag menu
    default chosen = next((k for k in range(len(cast_names)) if k in persistent.met), 0)
    default dressed = False
    use panel_heading("角色图鉴")
    $ total_met = sum(k in persistent.met for k in range(len(cast_names)))
    text "已相遇   [total_met] / 10" pos (290,62) size 21 color "#ffca96"
    vbox:
        pos (72,127)
        spacing 5
        for k, title in enumerate(cast_names):
            $ known_actor = k in persistent.met
            textbutton ("%02d     %s"%(k+1,title if known_actor else "尚未相遇")):
                action [SetScreenVariable("chosen",k),SetScreenVariable("dressed",False)]
                sensitive known_actor
                selected (chosen==k and known_actor)
                background "#214459"
                selected_background "#a34838"
                hover_background "#ae5946"
                xysize (264,49)
                text_size 21
                text_xalign 0.0
    add Solid("#18394e") pos (360,127) xysize (848,535)
    if chosen in persistent.met:
        add Transform(portrait(10 if dressed else chosen),zoom=535.0/720) xpos 584 xanchor .5 ypos 127
        vbox:
            pos (814,212)
            xsize 350
            spacing 22
            text ("人物档案   /   %02d"%(chosen+1)) color "#ffca96" size 19
            text cast_names[chosen] size 42
            add Solid("#ffca96") xysize (52,3)
            text biographies[chosen] size 23 line_spacing 7
            if chosen==7 and 10 in persistent.met:
                textbutton ("换回西装" if dressed else "查看紫色长裙") action ToggleScreenVariable("dressed") text_size 20
    else:
        text "旅途中遇到角色后，即可在这里查看立绘和简介。" pos (784,393) anchor (.5,.5) size 24 color "#ffca96"
