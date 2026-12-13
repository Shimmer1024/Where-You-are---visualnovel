init 99 python:
    config.always_shown_screens.append("check112")
    config.developer = False
    def record112(step):
        renpy.session["test112"]=step
        with open(config.basedir+"/test.txt","a",encoding="utf8") as f:
            f.write(str(step)+"\n")
    def test112():
        st=renpy.session.get("test112",0)
        if renpy.get_screen("confirm"):
            sc=renpy.get_screen("confirm").scope
            record112(st+1)
            return renpy.run(sc["yes_action" if st==5 else "no_action"])
        if st==0 and renpy.get_screen("main_menu"):
            record112(1)
            return renpy.run(Start())
        if renpy.get_screen("say"):
            if st==1:
                record112(2)
                return renpy.run(renpy.get_screen("say").widgets["自动播放"].action)
            if st==2 and page_no>=2:
                assert preferences.afm_enable
                record112(3)
                return renpy.run(renpy.get_screen("say").widgets["暂停自动"].action)
            if st==3 or st==4:
                assert not preferences.afm_enable
                if st==4:
                    record112(5)
                return renpy.run(renpy.get_screen("say").widgets["快进"].action)
        if st==6 and renpy.get_screen("choice"):
            assert gate==0
            renpy.save("1-1")
            record112(7)
            return renpy.run(ShowMenu("save"))
        if st==7 and renpy.get_screen("save"):
            return renpy.run(FileSave(1,confirm=True))
        if st==8:
            record112(9)
            return renpy.run(ShowMenu("load"))
        if st==9 and renpy.get_screen("load"):
            return renpy.run(Confirm("确定载入这个存档吗？",FileLoad(1,confirm=False),confirm_selected=True))
        if st==10:
            record112("ok")
            renpy.quit()
screen check112():
    timer .2 repeat True action Function(test112,_update_screens=False)
