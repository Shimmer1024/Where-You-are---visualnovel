from pathlib import Path
p=Path("Here/game/ui.rpy")
s=p.read_text("utf-8-sig").split('screen main_menu():')[0].replace('config.has_sound = False','config.has_sound = True').replace('ShowMenu("load")','ShowMenu("pause_menu")').replace('style button:', '''style button:
    activate_sound "fx/tap.wav"''').replace('    hover_color', '    insensitive_color "#8897a3"\n    hover_color')
p.write_text(s,encoding="utf-8")
