init 99 python:
    config.autosave_frequency = 0
    config.developer = False
    preferences.transitions = 0
    preferences.text_cps = 0
    def retry_check():
        step = renpy.session.get("retry_step",0)
        if renpy.get_screen("main_menu"):
            return renpy.run(Start("replay0"))
        if renpy.get_screen("choice"):
            assert gate==step//2 and leg==gate and ending_id==-1
            if step%2:
                assert endings[gate] in persistent.found and page_no==leg_sizes[gate]
            renpy.session["retry_step"]=step+1
            return renpy.run(renpy.get_screen("choice").scope["items"][int(step%2==0 and gate<11)].action)
        if renpy.get_screen("finale"):
            button=renpy.get_widget("finale","retry")
            if step==23:
                assert not button and ending_id==11
                print("PASS: 11 retries, 11 alternate choices and happy ending")
                renpy.quit()
            assert button and ending_id==step//2
            print("retry",ending_id)
            return renpy.run(button.action)
        if renpy.get_screen("say"):
            return True
screen probe():
    timer .005 repeat True action Function(retry_check)
