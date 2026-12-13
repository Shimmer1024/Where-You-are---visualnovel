init 100 python:
    config.autosave_frequency = 0
    config.developer = False
    preferences.skip_unseen = False
    def test_skip():
        step = renpy.session.get("skip_test",0)
        if renpy.get_screen("main_menu"):
            return renpy.run(Start())
        if renpy.get_screen("choice"):
            assert gate==step//2 and page_no==leg_sizes[gate]
            renpy.session["skip_test"]=step+1
            return renpy.run(renpy.get_screen("choice").scope["items"][int(step%2==0 and gate<11)].action)
        if renpy.get_screen("finale"):
            if step==23:
                assert ending_id==11
                print("PASS all 12 choices, 11 bad endings and happy ending")
                renpy.quit()
            assert ending_id==step//2
            return renpy.run(renpy.get_widget("finale","retry").action)
        if renpy.get_screen("say"):
            button=renpy.get_widget("say","快进")
            assert page_no==1 and renpy.is_sensitive(button.action)
            print("skip leg",leg)
            return renpy.run(button.action)
screen probe():
    timer .04 repeat True action Function(test_skip)
