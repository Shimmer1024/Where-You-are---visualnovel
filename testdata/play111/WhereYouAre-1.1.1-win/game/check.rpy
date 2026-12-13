label before_main_menu:
    $ assert config.save_directory=="WhereYouAre-Release"
    $ assert not persistent.met and not persistent.found and not persistent.unlocked and not renpy.list_slots()
    show screen gallery
    $ renpy.pause(.3,hard=True)
    hide screen gallery
    $ persistent.met.update(range(11))
    show screen gallery
    $ renpy.pause(.3,hard=True)
    $ renpy.set_screen_variable("chosen",7,screen="gallery")
    $ renpy.set_screen_variable("dressed",True,screen="gallery")
    $ renpy.pause(.3,hard=True)
    $ renpy.screenshot(config.basedir+"/gallery.png")
    hide screen gallery
    $ renpy.save("1-1")
    show screen load
    $ renpy.pause(.4,hard=True)
    $ assert renpy.can_load("1-1")
    $ renpy.run(FileDelete(1,confirm=False,page=1))
    $ renpy.pause(.3,hard=True)
    $ assert not renpy.can_load("1-1")
    $ open(config.basedir+"/ok.txt","w").write(config.savedir)
    $ renpy.quit()
