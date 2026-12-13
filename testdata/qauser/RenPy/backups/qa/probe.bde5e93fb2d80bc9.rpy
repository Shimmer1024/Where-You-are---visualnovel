init 100 python:
    import os
    config.overlay_screens.append("probe")
    config.developer = False
    config.autosave_frequency = 0
    def record(msg):
        with open(config.basedir+"/run.txt","a",encoding="utf8") as fp:
            fp.write(msg+"\n")
    def examine():
        screens = ("confirm","settings","branches","pause_menu","save","load","choice","finale","say","main_menu")
        found = next((name for name in screens if renpy.get_screen(name)),None)
        if not found:
            return
        pos = renpy.session.get("probe",0)
        expected,action = [
            ("main_menu",ShowMenu("settings")),
            ("settings",Return()),
            ("main_menu",Start()),
            ("say",renpy.game.interface.quit_event),
            ("confirm",None),
            ("say",ShowMenu("pause_menu")),
            ("pause_menu",ShowMenu("save")),
            ("save",FileSave(2,confirm=False)),
            ("save",ShowMenu("load")),
            ("load",Return()),
            ("say",ShowMenu("branches")),
            ("branches",Return()),
            ("say",MainMenu()),
            ("confirm",None),
            ("main_menu",Start("replay0")),
            ("choice",None),
            ("say",ShowMenu("branches")),
            ("branches",Return()),
            ("say",renpy.game.interface.quit_event),
            ("confirm",None)
        ][pos]
        record("%s %s expected %s"%(pos,found,expected))
        if expected != found:
            renpy.quit()
        if found == "confirm":
            action=renpy.get_screen("confirm").scope["no_action" if pos==4 else "yes_action"]
        if found == "choice":
            action=renpy.get_screen("choice").scope["items"][1].action
        if pos not in (2,5,8,12,14,18,19):
            renpy.screenshot(config.basedir+"/shot%d.png"%pos)
        renpy.session["probe"]=pos+1
        renpy.run(action)
screen probe():
    zorder 500
    timer .38 repeat True action Function(examine)

