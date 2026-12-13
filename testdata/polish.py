from pathlib import Path
import re
p=Path("Here/story.txt")
s=p.read_text('utf-8-sig')
m='@19 东海  /  演示录像\n'
assert s.count(m)==2
i=s.rindex(m)
s=s[:i]+s[i+len(m):]
s=s.replace('@24 新家  /  晚饭前\n','')
s=s.replace('她正提着脚跟。','她的两只脚后跟都离地了。').replace('早苗提着脚跟，','早苗抬着脚后跟，')
s=s.replace('我把手机搁在膝盖上。检票口','我把手机搁在膝盖上。检票口')
p.write_text(s.strip()+'\n',encoding="utf8")
print(len(re.findall('^@',s,re.M)),len(set(re.findall(r'^@(\d+)',s,re.M))))

