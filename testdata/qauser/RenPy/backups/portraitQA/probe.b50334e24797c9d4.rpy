init 99 python:
    config.autosave_frequency = 0
    config.developer = False
    preferences.transitions = 0
    preferences.text_cps = 0
    def log_route(msg):
        with open(config.basedir+"/routes.txt","a",encoding="utf8") as f:
            f.write(msg+"\n")
    def run_route():
        order = [11]+list(range(11))+[12,13]
        pos = renpy.session.get("phase",0)
        if renpy.get_screen("main_menu"):
            if pos==14:
                log_route("DONE %d endings %d seen %d choices"%(len(persistent.found),len(persistent.unlocked),len(persistent.picked)))
                renpy.quit()
            dest = "start" if not pos else "replay%d"%min(order[pos],11)
            log_route(dest)
            return renpy.run(Start(dest))
        if renpy.get_screen("choice"):
            idx = order[pos]-11 if gate==11 else int(pos!=0)
            log_route("gate%d opt%d"%(gate,idx))
            return renpy.run(renpy.get_screen("choice").scope["items"][idx].action)
        if renpy.get_screen("finale"):
            name=renpy.get_screen("finale").scope['idx']
            log_route("END %d %s"%(name,endings[name]))
            assert name==order[pos] and page_no==leg_sizes[leg] and endings[name] in persistent.found
            renpy.session["phase"]=pos+1
            return True
        if renpy.get_screen("say"):
            who_name=renpy.get_screen("say").scope.get("who")
            if who_name and who_name not in renpy.session.setdefault("portraits_seen",set()):
                renpy.session["portraits_seen"].add(who_name)
                assert renpy.showing("person")
                log_route("sprite "+who_name)
            assert 1<=page_no<=leg_sizes[leg]
            return True
screen probe():
    timer .005 repeat True action Function(run_route)

