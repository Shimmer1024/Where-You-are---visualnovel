from pathlib import Path
p=Path('Here/game/ui.rpy')
s=p.read_text('utf-8-sig').replace('textbutton "结局手册    [len(persistent.found)] / 14"', '$ count_found = len(persistent.found)\n        textbutton "结局手册    [count_found] / 14"')
s=s.replace('screen main_menu():','''init python:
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
            timer .1 action Start()''').replace('screen say(who,what):','''screen say(who,what):
    if checking:
        timer .02 action Return(True)''').replace('screen choice(items):','''screen choice(items):
    if checking:
        $ test_index = len(persistent.found)-11 if len(items)==3 else int(renpy.get_filename_line()[1] == -1)
        timer .02 action items[test_index].action''')
p.write_text(s,encoding='utf8')
