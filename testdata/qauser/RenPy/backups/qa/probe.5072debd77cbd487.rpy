init 100 python:
    config.autosave_frequency = 0
    config.developer = False
    preferences.transitions = 0
    preferences.text_cps = 0
    def check_bad():
        i=renpy.session.get("bad_check",0)
        track=renpy.music.get_playing(channel="badtheme")
        if renpy.get_screen("main_menu"):
            assert not track
            if i==12:
                print("PASS every ending, retry, shortcut and exit")
                renpy.quit()
            return renpy.run(Start("replay%d"%(i%11)))
        if renpy.get_screen("choice"):
            assert not track
            if renpy.session.pop("retrying",False):
                return renpy.run(MainMenu(confirm=False))
            return renpy.run(renpy.get_screen("choice").scope["items"][1].action)
        if renpy.get_screen("say"):
            assert bool(track)==(page_no==leg_sizes[leg]), (leg,page_no,track)
            if i==11:
                return renpy.run(renpy.get_widget("say","快进").action)
            return True
        if renpy.get_screen("finale"):
            assert track=="fx/badend_loop.ogg"
            print("audio pass",i,track,flush=True)
            renpy.session["bad_check"]=i+1
            if i%2==0:
                renpy.session["retrying"]=True
                return renpy.run(renpy.get_widget("finale","retry").action)
            return True
screen probe():
    timer .075 repeat True action Function(check_bad)
