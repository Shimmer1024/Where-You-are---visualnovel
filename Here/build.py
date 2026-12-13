"""Build the Ren'Py script from story.txt. Run python Here/build.py."""
from collections import Counter
from pathlib import Path
import re, json

root = Path(__file__).resolve().parent
source = (root/'story.txt').read_text('utf-8-sig').replace('·',' / ')
lines = [s.strip() for s in source.splitlines() if s.strip()]
names = '王禾 古天于 高钳 袁富贵 高市早苗 绫华 克劳德 赖清德 施默 特朗普'.split()
keys = '禾古钳贵苗绫克赖默普'
portraits = 'wang gu gao yuan sanae ayaka claude lai shimo trump'.split()
assert len(names)==len(keys)==len(portraits)
portraits.append('lai_dress')
keys += '裙'
names.append('赖清德')
for stem in portraits:
    if not (root/'game/art/portraits'/(stem+'.png')).is_file():
        raise FileNotFoundError(stem+'.png')
ends = [s[1:] for s in lines if s[0]=='!']
assert len(set(ends)) == len(ends) == lines.count('~') == 14
options = [s[1:].split('|') for s in lines if s[0] in '?+']
assert list(map(len,options)) == [2]*11+[3]
out = ['define cast_names = '+repr(names[:-1]),'define portrait_files = '+repr(portraits),'define endings = '+repr(ends),'define paths = '+repr(options),'label start:']
def emit(s):
    out.append('    '+s)
def quote(s):
    return json.dumps(s.replace('[','[[').replace('{','{{'),ensure_ascii=False)
def scene(n,title):
    global actor
    actor = None
    emit('$ place = '+quote(title))
    transition = 'fade' if any(word in title for word in ('回忆','去年','篇','两年后','次日','第一章','第二章','第三章')) else 'dissolve'
    emit('scene expression backdrop(%s) as bg with %s'%(n,transition))

# Index dialogue separately for each leg and each ending. Unchosen scenes
# never enter the denominator of the current progress bar.
counts = Counter()
text = []
sounds = Counter()
last = -20
def sound(name):
    global last
    assert (root/'game/fx'/(name+'.wav')).exists()
    emit('play sound "fx/%s.wav"'%name)
    sounds[name]+=1
    last=len(text)
def show_actor(i):
    emit('show expression portrait(%d) as person at center'%i)
    emit('$ persistent.met.add(%d)'%i)
    if i == 10:
        emit('$ persistent.met.add(7)')
def dialogue(s):
    global actor
    who=''
    if s[0] in keys and s[1:2]==' ':
        i=keys.index(s[0])
        s=s[2:].strip()
        who=quote(names[i])+' '
        if actor!=i:
            show_actor(i)
            actor=i
    assert 0<len(s)<=102,(len(s),s)
    text.append(s)
    counts[segment]+=1
    emit('$ leg, page_no = %d, %d'%(segment,counts[segment]))
    if counts[segment]==1:
        emit('$ save_name = progress_name(leg)')
    if (segment<12 or segment>=23) and (len(text)-last>=4 or '早苗在里面打鼓' in s):
        for cue,pattern in [('coins','一长串硬币'),
                            ('drums','早苗在里面打鼓'),
                            ('keys','敲起.*键盘|敲.*代码|敲下一行|一阵键盘|一阵.*打字|键盘声'),
                            ('buzz','手机.{0,5}[震振]|铃声停了又响|手机在掌心|手机嗡|振了两下'),
                            ('notify','手机亮|弹出一条|收到一条|提示音|消息提示|屏幕亮|电话亮|新消息|消息跳|手机上跳'),
                            ('cat','打了个响指|打响指|猫.*鞠躬|铃铛响'),
                            ('paper','小满.{0,16}(吐出|递|写了|写字)|打印机响|递.*纸条|送出一张|打印头|打印机里取|打印出来的签收单'),
                            ('steps','拖鞋.*响|脚步声|啪嗒啪嗒|拖鞋.*啪'),
                            ('vinyl','落下唱针|唱针落|放下唱针|唱片转|唱针跳')]:
            if re.search(pattern,s):
                sound(cue)
                break
    emit(who+quote(s))

segment=gate=0
actor=None
prev=None
replays=[]
for s in lines:
    a,b=s[0],s[1:]
    if a=='@':
        n,title=b.split(' ',1)
        assert 0<=int(n)<28 or int(n) in (40,41)
        scene(n,title)
        cue={'0':'rain','1':'bell','4':'port','18':'surf','40':'surf','22':'bell','27':'rain','6':'rotor','7':'rain','9':'vinyl','11':'bell'}.get(n)
        if prev!=n and cue and (len(text)-last>=6 or not sounds[cue]) and (segment<12 or segment>=23):
            sound(cue)
        prev=n
    elif a in '?+':
        replays.append((n,title,actor))
        out.append('label fork%d:'%gate)
        emit('$ gate = %d'%gate)
        emit('$ persistent.unlocked.add(gate)')
        emit('menu:')
        for i,opt in enumerate(options[gate]):
            dest='route'+str(i) if a=='+' else ('bad' if i else 'good')+str(gate)
            emit('    '+quote(opt)+':')
            emit('        $ persistent.picked.add((gate,%d))'%i)
            emit('        jump '+dest)
        gate+=1
    elif a=='!':
        idx=ends.index(b)
        if idx<11:
            assert idx==gate-1
            out.append('label bad%d:'%idx)
            segment=12+idx
            emit('$ ending_id = %d'%idx)
            early_theme = b in ('海难', '坠机')
            if early_theme:
                emit('play badtheme "fx/seeyouagain.wav" loop')
            emit('scene expression backdrop(%d) as bg with dissolve' % (28+idx))
        else:
            emit('scene black with fade')
        actor=None
    elif a=='~':
        if idx < 11 and not early_theme:
            # Cue the music before the final line written in story.txt.
            final_line = out.pop()
            assert final_line.startswith('    "')
            if idx in (0,2,3,4,10):
                emit('scene expression backdrop(39) as bg with dissolve')
            cue = 'play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed'
            emit(cue)
            out.append(final_line)
        out.append('label finish%d:'%idx)
        if idx < 11 and not early_theme:
            # Fast-forward jumps here without the last say.
            emit(cue)
        emit('$ persistent.found.add(endings[%d])'%idx)
        emit('$ renpy.save_persistent()')
        if idx>=11:
            sound('finish')
        emit('call screen finale(%d)'%idx)
        if idx<11:
            emit('stop badtheme fadeout 0.0')
        emit('return')
        if idx<11:
            segment=gate
            out.append('label good%d:'%idx)
            emit('$ gate = %d'%gate)
            actor=None
    elif a=='%':
        segment=23+int(b)
        out.append('label route'+b+':')
        emit('$ ending_id = %d'%(segment-12))
    else:
        dialogue(s)
assert len(counts)==26,counts
for i,(n,title,person) in enumerate(replays):
    out.append('label replay%d:'%i)
    emit('stop badtheme fadeout 0.0')
    emit('$ ending_id = -1')
    scene(n,title)
    if person is not None:
        show_actor(person)
    emit('$ leg, page_no = %d, %d'%(i,counts[i]))
    emit('$ save_name = progress_name(leg)')
    emit('jump fork%d'%i)
out.insert(0,'define leg_sizes = '+repr([counts[i] for i in range(26)]))
(root/'game/script.rpy').write_text('\n'.join(out)+'\n',encoding='utf8')
body=''.join(text)
print('Dialogue characters:',len(body),'Han:',len(re.findall('[一-鿿]',body)),'lines:',len(text),'FX:',sounds)
print('Legs:',sorted(counts.items()))


