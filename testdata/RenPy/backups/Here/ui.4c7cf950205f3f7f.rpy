define config.name = "有你的地方"
define config.screen_width = 1280
define config.screen_height = 720
define config.save_directory = "WhereYouAre-261213"
define config.window = "hide"
define config.has_sound = False
define config.has_music = False
define config.has_voice = False
define config.game_menu_action = ShowMenu("load")
define config.rollback_enabled = True
default persistent.found = set()
default place = ""
style default:
    font "SourceHanSansLite.ttf"
    size 27
    color "#fff8eb"
    language "eastasian"
style button:
    background "#10273bef"
    hover_background "#ab493a"
    padding (24,10)
style button_text:
    color "#fff6de"
    hover_color "#ffffff"
    size 24
    xalign 0.5
init python:
    def backdrop(i):
        j = i % 4
        return Transform("art/%d.png" % (2+i//4), crop=(836*(j%2)+6,470*(j//2)+5,824,460), size=(1280,720))
    def portrait(i):
        x,w = [(0,409),(416,413),(838,415),(1265,407),(0,414),(421,381),(811,456),(1275,397)][i]
        return Transform("art/%d.png" % (i//4),crop=(x,0,w,941),zoom=.93)
init python:
    import os
    checking = os.environ.get("HERE_TEST") == "1"
    if checking:
        preferences.transitions = 0
        preferences.text_cps = 0
screen main_menu():
    if checking:
        if len(persistent.found)==14:
            timer .1 action Quit(confirm=False)
        else:
            timer .1 action Start()
    tag menu
    add backdrop(0)
    add Solid("#091f32da") xsize 540
    vbox:
        pos (70,105)
        spacing 15
        text "下北泽    /    SIDE B" size 22 color "#ffc792"
        text "有你的地方" size 74
        null height 43
        textbutton "开始旅程" action Start() xsize 300
        textbutton "读取存档" action ShowMenu("load") xsize 300
        $ count_found = len(persistent.found)
        textbutton "结局手册    [count_found] / 14" action ShowMenu("album") xsize 300
        textbutton "退出游戏" action Quit(confirm=False) xsize 300
    text "架空喜剧  ·  人物及事件均为虚构演绎\n含校园霸凌、自杀及意外死亡情节" pos (70,605) size 19 color "#e1d7c6"
screen album():
    tag menu
    add backdrop(9)
    add Solid("#0b2035e8")
    text "结局手册" pos (140,45) size 46
    grid 2 7:
        pos (140,145)
        spacing 18
        for i,title in enumerate(endings):
            $ entry = "%02d    %s" % (i+1,title if title in persistent.found else "· · ·")
            text entry xsize 490 color ("#ffcb90" if i>=11 else "#fff")
    textbutton "返回" action Return() pos (140,610)
screen save():
    tag menu
    use slots(True)
screen load():
    tag menu
    use slots(False)
screen slots(saving):
    add backdrop(9)
    add Solid("#102437e8")
    text ("保存进度" if saving else "读取进度") size 44 pos (100,55)
    grid 3 2:
        align (.5,.49)
        spacing 22
        for i in range(1,7):
            button:
                xysize (340,185)
                action (FileSave(i,confirm=False) if saving else FileLoad(i,confirm=False))
                vbox:
                    add FileScreenshot(i) xysize (268,121)
                    text FileTime(i,format="%m/%d   %H:%M",empty="空白") size 20
    textbutton "返回" action Return() pos (105,605)
screen say(who,what):
    if checking:
        timer .02 action Return(True)
    text place pos (32,26) size 21 outlines [(3,"#112537",0,0)]
    window:
        id "window"
        background "#0a1d32ef"
        xysize (1280,204)
        yalign 1.0
        padding (0,0)
        add Solid("#f6b77b") xysize (76,4) xpos 82
        text (who or "王禾  /  独白") id "who" pos (82,19) color "#ffc18a" size 25
        text what id "what" pos (82,68) xmaximum 1110 size 28 line_spacing 4
    hbox:
        pos (755,526)
        for name,act in [("回退",Rollback()),("快进",Skip()),("存档",ShowMenu("save")),("读档",ShowMenu("load")),("标题",MainMenu(confirm=False))]:
            textbutton name action act text_size 18
screen choice(items):
    if checking:
        $ test_index = max(0,len(persistent.found)-11) if len(items)==3 else int(str(items[1].caption) == (['把小满锁回柜子，退出所有小组', '先清每日委托，明天再说', '拒收回信，反复看那张找零单', '用自己的中国护照认证普通账号', '听高钳的，私自开船去省票钱', '让高钳展示游戏里的极限转弯', '慌忙催船长掉头逃走', '任他们接着玩科比的梗', '跟她走，把见面的事推到明天', '擅闯更衣室抢回机器，拒绝解释', '等自己拿到金奖，有了底气再去', '', '', '', ''])[len(persistent.found)])
        timer .02 action items[test_index].action
    add Solid("#08182e66")
    vbox:
        align (.5,.45)
        spacing 16
        for item in items:
            textbutton item.caption action item.action xsize 760 ysize 70
