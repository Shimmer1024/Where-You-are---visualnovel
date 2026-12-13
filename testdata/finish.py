from pathlib import Path
p=Path('Here/game/ui.rpy')
s=p.read_text('utf8')
s=s[:s.index('init python:\n    import os')]+'screen main_menu():\n'+s[s.index('    tag menu'):]
for end in ['    text place','    add Solid("#08182e66")']:
    s=s[:s.index('    if checking:')]+s[s.index(end):]
s=s.replace('zoom=.93','zoom=.765').replace('define config.name','define config.thumbnail_width = 268\ndefine config.thumbnail_height = 151\ndefine config.name').replace('268,121','225,126')
p.write_text(s,encoding='utf8')
