init 100 python:
    config.developer = False
    config.autosave_frequency = 0
    def examine():
        pos = renpy.session.get("probe",0)
        renpy.session["probe"]=pos+1
        if pos==0:
            return renpy.run(ShowMenu("branches"))
        renpy.screenshot(config.basedir+"/tree%d.png"%pos)
        if pos==1:
            renpy.get_screen("branches").scope["reveal"]=True
            renpy.restart_interaction()
        elif pos==2:
            return renpy.run(Start("replay0"))
        elif pos==3:
            return renpy.run(ToggleField(persistent,"show_bad"))
        elif pos==4:
            return renpy.run(renpy.get_screen("choice").scope["items"][0].action)
        elif pos==5:
            return renpy.run(ShowMenu("branches"))
        else:
            renpy.quit()
screen probe():
    timer .45 repeat True action Function(examine)

