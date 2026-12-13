from pathlib import Path
p=Path('Here/game/ui.rpy')
s=p.read_text('utf8')
caps=[s.split('|')[1] for s in Path('Here/story.txt').read_text('utf-8-sig').splitlines() if s.startswith('?')]
s=s.replace('len(persistent.found)-11 if len(items)==3 else int(renpy.get_filename_line()[1] == -1)','max(0,len(persistent.found)-11) if len(items)==3 else int(str(items[1].caption) == ('+repr(caps+['']*4)+')[len(persistent.found)])')
p.write_text(s,encoding='utf8')
