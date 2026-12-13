from pathlib import Path
import re
p=Path("testdata/qa/game")
for name in ['ui.rpy','script.rpy']:
    s=(Path("Here/game")/name).read_text("utf-8-sig")
    s=re.sub(r'(screen (?:main_menu|branches|panel_heading|confirm|choice|say|finale)\(.*?\):\n)',r'\1    use probe\n',s)
    (p/name).write_text(s,encoding="utf8")


