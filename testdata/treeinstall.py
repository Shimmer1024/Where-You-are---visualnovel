from pathlib import Path
p=Path("Here/game/ui.rpy")
s=p.read_text("utf-8-sig")
s=s[:s.index("screen branches():")]+Path("testdata/tree.txt").read_text("utf-8-sig")+"\n"+s[s.index("screen save():"):]
s=s.replace('    textbutton "游戏菜单" action ShowMenu("pause_menu") pos (1060,615)','''    use spoiler_toggle(60,615)
    textbutton "游戏菜单" action ShowMenu("pause_menu") pos (1060,615)''')
s=s.replace('screen choice(items):','''screen spoiler_toggle(px,py):
    textbutton ("坏结局提示    开" if persistent.show_bad else "坏结局提示    关") action ToggleField(persistent,"show_bad") pos (px,py) xsize 240 text_size 21 background ("#93403b" if persistent.show_bad else "#26455a") hover_background "#a54e3c"

screen choice(items):''')
s=s.replace('    use panel_heading("游戏设置")','    use panel_heading("游戏设置")\n    use spoiler_toggle(804,44)')
s=s.replace('            textbutton (("已选过    " if (gate,j) in persistent.picked else "")+item.caption) action item.action xsize 880 ysize 74','''            $ danger = persistent.show_bad and gate < 11 and j==1
            $ prefix = ("【坏结局】  " if danger else "") + ("已选过    " if (gate,j) in persistent.picked else "")
            textbutton (prefix+item.caption) action item.action xsize 920 ysize 74 text_color ("#ff9984" if danger else "#fff6de")''')
p.write_text(s,encoding='utf8')
