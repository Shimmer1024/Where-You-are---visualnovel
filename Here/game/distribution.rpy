define build.name = "WhereYouAre"
define build.executable_name = "有你的地方"
init python:
    build.classify("game/saves/**", None)
    build.classify("game/**.rpy", None)
    build.classify("game/**.rpyc", "archive")
    build.classify("game/art/**", "archive")
    build.classify("game/fx/badend.mp3", None)
    build.classify("game/fx/badend.wav", None)
    build.classify("game/fx/seeyouagain.mp4", None)
    build.classify("game/fx/**", "archive")
    build.classify("game/*.ttf", "archive")
    build.classify("*.txt", None)
    build.classify("*.py", None)
