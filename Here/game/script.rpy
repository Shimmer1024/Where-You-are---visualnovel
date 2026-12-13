define leg_sizes = [164, 147, 91, 135, 110, 157, 47, 57, 67, 40, 111, 144, 11, 11, 10, 13, 13, 10, 10, 7, 14, 9, 16, 148, 150, 146]
define cast_names = ['王禾', '古天于', '高钳', '袁富贵', '高市早苗', '绫华', '克劳德', '赖清德', '施默', '特朗普']
define portrait_files = ['wang', 'gu', 'gao', 'yuan', 'sanae', 'ayaka', 'claude', 'lai', 'shimo', 'trump', 'lai_dress']
define endings = ['关系破裂', '原神', '思念过度', '封号', '劝返', '海难', '遣返', '坠机', '梅逝', '入狱', '败犬上位', '终成眷属', '暗恋的果实', 'AI爆发']
define paths = [['请古天于留下，要求他们当面删照片', '把小满锁回柜子，退出所有小组'], ['带小满去金智楼，把报名表填了', '先清每日委托，明天再说'], ['请店主转交我的联系方式', '拒收回信，反复看那张找零单'], ['让学校申请正式的展会测试授权', '用自己的中国护照认证普通账号'], ['按预约到客运码头办理出境', '听高钳的，私自开船去省票钱'], ['把操船交回船长', '让高钳展示游戏里的极限转弯'], ['配合检查，展示手机里的克劳德', '慌忙催船长掉头逃走'], ['没收篮球，让大家安静坐好', '任他们接着玩科比的梗'], ['谢绝，去地下二层找绫华', '跟她走，把见面的事推到明天'], ['立刻关机，带负责人核查录像', '擅闯更衣室抢回机器，拒绝解释'], ['现在就走，带上那支笔', '等自己拿到金奖，有了底气再去'], ['给早苗写一份两个人的周末计划', '请绫华一起吃第五种晚饭', '问克劳德想不想牵手']]
label start:
    $ place = "三年前  /  下北泽 / 绿篷唱片行"
    scene expression backdrop(0) as bg with dissolve
    play sound "fx/rain.wav"
    $ leg, page_no = 0, 1
    $ save_name = progress_name(leg)
    "十八岁那年，我在日本修好了人生中第一台全自动道歉机。"
    $ leg, page_no = 0, 2
    "原先我只打算进去躲个雨。"
    $ leg, page_no = 0, 3
    "我妈出门前再三嘱咐，在外地要低调，随身带件雨衣。于是六月的东京街头，出现了一个穿着宁波某海鲜大排档开业纪念雨衣的浙江人。"
    $ leg, page_no = 0, 4
    "背后印一只通红的梭子蟹。风一灌，螃蟹的两只钳子正好架在我脖子上。"
    $ leg, page_no = 0, 5
    "我站在屋檐底下，跟一位紫衣服的女士互相让了三回。她往左，我往左。她往右，我往右。最后我就地转了个圈。"
    $ leg, page_no = 0, 6
    "那年我十八，第一次一个人从宁波跑来日本。出门前我妈教我，迷了路就找个面善的阿姨问问。"
    $ leg, page_no = 0, 7
    "我看这位就很面善。至于她后来当了日本首相，那得怪我妈没教过我怎么看。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 8
    "高市早苗" "嗯，背面也很好看。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 9
    "王禾" "谢谢。凭这个吃饭可以打八八折。"
    $ leg, page_no = 0, 10
    "她当真低头看了看日期。我没好意思告诉她，店上个月改成了口腔医院。"
    $ leg, page_no = 0, 11
    "店门口有只搪瓷招财猫，围着红兜兜。门一开，它就给客人鞠个躬。现在屋檐往下滴一滴水，它就结结实实给地板磕个头。"
    $ leg, page_no = 0, 12
    "我们互相推让这点工夫，它已经替我俩赔了三十多次不是。"
    $ leg, page_no = 0, 13
    "听声音，里面有东西松了。我蹲下来掀开它的兜兜，一张小纸片随着风拍在我手背上。"
    $ leg, page_no = 0, 14
    "「谢绝推销。它很容易答应。」"
    $ leg, page_no = 0, 15
    "柜台后头的老爷子也注意到了我。他正在接电话，嘴里嗯嗯啊啊，单手从身后摸出一个月饼铁盒递过来。"
    $ leg, page_no = 0, 16
    "王禾" "哎？我还什么都没说呢。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 17
    "高市早苗" "这礼拜已经有六个人蹲你那个位置了。你是第一个知道先关开关的。"
    $ leg, page_no = 0, 18
    "铁盒里铺了一块旧毛巾，毛巾上整整齐齐码着六份死因不同的诊断书。最上面写着「怀疑其因家庭原因情绪低落」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 19
    "王禾" "这行字是您写的吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 20
    "高市早苗" "嗯？你怎么知道？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 21
    "王禾" "墨水没干，您手上也有。"
    $ leg, page_no = 0, 22
    "她赶紧看看掌心。黑乎乎的一行小字，倒过来还能读出个「庭」。"
    $ place = "绿篷唱片行  /  柜台边"
    scene expression backdrop(9) as bg with dissolve
    play sound "fx/vinyl.wav"
    $ leg, page_no = 0, 23
    "我把猫翻个面，在后盖上找到六个螺丝孔。刚把第六颗螺丝放进盒子，那位老爷子就拉开抽屉，给我看他三年攒下的小半抽屉螺丝。"
    $ leg, page_no = 0, 24
    "他的意思是，装完有多的就搁那儿，缺了也尽管拿。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 25
    "王禾" "老板，能再借我一根圆珠笔吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 26
    "高市早苗" "可以。但你要是想在它背上写个「惨」字，前面已经有人写过了。"
    $ leg, page_no = 0, 27
    "我用指甲抵着笔筒转了两圈，笔身上几朵小金菊从我指头底下转过去。那位女士的表情忽然十分庄严。"
    $ leg, page_no = 0, 28
    "高市早苗" "稍等。这支是纪念品。"
    $ leg, page_no = 0, 29
    "我赶紧把笔递回去。她拿过去，在柜台的小台历上划掉今天的日期，重新递给我。"
    $ leg, page_no = 0, 30
    "高市早苗" "好了。它的工作结束了。"
    $ leg, page_no = 0, 31
    "猫肚子里有个小钩子。该挂在上头的弹簧断了一半，剩下那一半委屈巴巴地挤在齿轮底下，拨一下，几颗齿就跟着空转。"
    $ leg, page_no = 0, 32
    "我拆出笔里的弹簧，跟原来那半截比了比。尺寸差不多。就是新来的脾气稍微大了点。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 33
    "王禾" "忍一下。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 34
    "高市早苗" "好。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 35
    "王禾" "啊，我跟猫说呢。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 36
    "高市早苗" "……我也跟猫说呢。"
    $ leg, page_no = 0, 37
    "两个人都低着头，谁也没看谁。我按下开关。"
    $ leg, page_no = 0, 38
    play sound "fx/cat.wav"
    "猫直起腰，冲面前这位穿紫衣服的女士，清脆地打了个响指。"
    $ leg, page_no = 0, 39
    "咔。"
    $ leg, page_no = 0, 40
    "高市早苗" "好极了。现在它比我上司还有派头。"
    $ leg, page_no = 0, 41
    "老爷子终于放下电话。他把门开了又关，关了又开。猫每回都先恭恭敬敬弯腰，再轻佻地来那么一下。"
    $ leg, page_no = 0, 42
    "老爷子想了一会儿，撕下门上「古典音乐专营」的小牌，翻个面，用记号笔添了三个大字。"
    $ leg, page_no = 0, 43
    "「也卖爵士。」"
    $ place = "下北泽  /  试听席"
    scene expression backdrop(9) as bg with dissolve
    $ leg, page_no = 0, 44
    "作为报酬，我得到了三样东西。一条干毛巾，一瓶橘子汽水，以及随便挑一张唱片来听的权利。"
    $ leg, page_no = 0, 45
    "我对唱片一窍不通，专挑贵的。翻了十来分钟挑到一张十六万八的，老爷子说那是整排架子连同架子上的唱片。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 46
    "高市早苗" "要不，听听这张？"
    $ leg, page_no = 0, 47
    "她从最底下一格抽出个磨白了角的纸套。封面是一扇开到一半的绿窗户。下面几行细细的英文，我才读到第三个词，她已经把唱盘擦干净了。"
    $ leg, page_no = 0, 48
    "高市早苗" "我以前也有一张。搬家搬丢了。找了好几年，今天路过一眼就看到了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 49
    "王禾" "您眼神真好。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 50
    "高市早苗" "嗯。我从去年十月开始，每周都路过一眼。"
    $ leg, page_no = 0, 51
    "试听席只有一张双人长凳，坐垫陷下去两个大坑，中间拱得很高。我俩一人戴半边耳机，脑袋不得不越过那道山梁凑在一起。"
    $ leg, page_no = 0, 52
    "起初我还挺不好意思。后来顾不上了。"
    $ leg, page_no = 0, 53
    "这鼓敲得实在太凶。刚听见有人拉开椅子，屁股还没坐热，就有人把整间厨房从楼梯上推了下去。"
    $ leg, page_no = 0, 54
    "我试着跟了几拍，眼睁睁看自己的膝盖被甩在了第一层台阶上。"
    $ leg, page_no = 0, 55
    "她倒是很熟，两手握着看不见的鼓槌，一会儿敲敲大腿，一会儿抬手去够悬在半空的铜片。"
    $ leg, page_no = 0, 56
    "有一段突然安静下来，她还闭着眼，右手高高举着，足足停了七八秒。"
    $ leg, page_no = 0, 57
    "我以为她要跟我击个掌，赶紧把手递过去。"
    $ leg, page_no = 0, 58
    "啪。"
    $ leg, page_no = 0, 59
    "耳机里铺天盖地响起掌声。她愣了一下，把脸埋进那条毛巾里，笑得长凳一抖一抖。"
    $ leg, page_no = 0, 60
    "高市早苗" "这是场录音。鼓手最后这个动作，我当年练到能把筷子甩进后排同学的便当。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 61
    "王禾" "我说他们怎么突然鼓掌。我还以为我拍得挺准的。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 62
    "高市早苗" "是很准。去掉鼓手，你就是全场第一个鼓掌的。"
    $ leg, page_no = 0, 63
    "她在自己膝盖上敲了两下，示意我跟着试。头两遍还能勉强跟上，再往后，左手和右手仿佛在参加两场完全不同的婚礼。"
    $ leg, page_no = 0, 64
    "高市早苗" "不对，不对，你这只手，老想把另外一只手也管起来。你平常是不是很少有两只手各忙各的那种时候？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 65
    "王禾" "修东西的时候总要一只手扶稳，另一只手才能干活。我打算等上了大学，自己做个小机器人，专门替我扶着。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 66
    "高市早苗" "这个点子好。还有什么活儿想让它帮你干？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 67
    "王禾" "去食堂占座。"
    $ leg, page_no = 0, 68
    "这回轮到她跟丢了鼓点。她把手停在半空，扭头望着我，等我告诉她这中间还有哪些精妙的环节。"
    $ leg, page_no = 0, 69
    "王禾" "真的。我吃饭慢，排队也慢。人家没等到我，椅子就让别人拿走了。我想让它先过去，找个空桌子，替我占一张椅子。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 70
    "高市早苗" "它怎么知道这张椅子上没人？有时候拿个包放在那里，也算有人坐了吧？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 71
    "王禾" "所以它得先上去问一声。请问这里还有人吗？要是有人，它就换一桌，接着问。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 72
    "高市早苗" "那你自己去问问，能省多少钱呀。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 73
    "王禾" "我就是不好意思问，才打算做这个的。"
    $ leg, page_no = 0, 74
    "她点点头，侧过身子，把自己的手提包端端正正地放在我们中间。我看了看她，她用下巴点了点手提包。"
    $ leg, page_no = 0, 75
    "王禾" "请问……这里还有人吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 76
    "高市早苗" "有。坐在这儿的那位先生刚才跟我击了个掌，马上就回来。不好意思啊。"
    $ leg, page_no = 0, 77
    "她说完把包拿开，往长凳中间挪了挪。那一小会儿，我突然有种特别奇怪的感觉。"
    $ leg, page_no = 0, 78
    "明明从头到尾就没离开过这儿，我竟然很高兴，能有个人，替我把座位留住了。"
    $ leg, page_no = 0, 79
    "她往长凳外边挪了点，给我腾出地方。我这才注意到，整首曲子我都在往窄窄的扶手上挤。"
    $ leg, page_no = 0, 80
    "高市早苗" "你这趟一个人出来玩？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 81
    "王禾" "对。刚考完试。过两个月要上大学了，我想来这边看看。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 82
    "高市早苗" "看什么？"
    $ leg, page_no = 0, 83
    "我本来预备了一长串答案。从秋叶原的零件铺到台场的科学馆，足够应付任何一个问起这个问题的亲戚。"
    $ leg, page_no = 0, 84
    "大概是刚才击过掌的缘故，我跟她说了实话。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 85
    "王禾" "想看看跟我差不多的男生都穿什么。"
    $ leg, page_no = 0, 86
    "我把手机递给她。那里面存着几张杂志剪图。白衬衫的袖口卷出两道，肩膀上松松搭件毛衣，人又白又瘦，站在海边笑。"
    $ leg, page_no = 0, 87
    "王禾" "他们叫这个白瘦幼。我从小就长不壮，去理发总被问是不是初中生。像我这样的，在这儿没准儿也算好看。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 88
    "高市早苗" "所以你买了这件衬衣。"
    $ leg, page_no = 0, 89
    "我低头一看。雨衣敞开，里面那件白衬衫半边下摆湿得透明，另外半边沾了一坨新鲜的黑油。"
    $ leg, page_no = 0, 90
    "高市早苗" "你刚才拧螺丝，嘴里叼着笔帽，跟猫说「忍一下」。那会儿就很好看。"
    $ leg, page_no = 0, 91
    "一声闷响。我把还叼在嘴里的笔帽咬裂了。"
    $ leg, page_no = 0, 92
    "这次她没忍住，直接笑出了声。我也笑了。走出国门第一天，身上已经背了两笔零件债。"
    $ leg, page_no = 0, 93
    "老爷子把一台拍立得摆在柜台上，问我们要不要合张照。他这儿有个规矩，谁把猫修好，谁就能在墙上留张照片。"
    $ leg, page_no = 0, 94
    "我们背靠背站好。她比我矮了那么一点，特意请老爷子把地板也拍进去，证明自己穿了平底鞋。"
    $ leg, page_no = 0, 95
    "拍出来的照片里，我正低头看她的鞋。她的两只脚后跟都离地了。"
    $ leg, page_no = 0, 96
    "高市早苗" "你叫什么名字？我给你写在这儿。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 97
    "王禾" "王禾。一个姓王的王，一个锄禾日当午的禾。您呢？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 98
    "高市早苗" "早苗。早晨的早，禾苗的苗。巧了，咱们俩凑一块儿，能交一份观察水稻生长的暑假作业。"
    $ leg, page_no = 0, 99
    "那张唱片刚翻面，手机就开始催我赶机场大巴。老爷子替我把买给妈妈的旧明信片包好，转身去后头找零钱。"
    $ leg, page_no = 0, 100
    "我一只手撑伞，一只手拎着包。那支没了弹簧的笔攥在手里，不知往哪儿搁。"
    $ leg, page_no = 0, 101
    "高市早苗" "下次来，把这支笔还我吧。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 102
    "王禾" "这不就剩个壳了吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 0, 103
    "高市早苗" "所以你得再来一趟呀。"
    $ place = "下北泽  /  回程巴士"
    scene expression backdrop(0) as bg with dissolve
    play sound "fx/rain.wav"
    $ leg, page_no = 0, 104
    "推开门，我忽然想起那只猫的后盖，赶紧朝柜台后头的老爷子比了个六。他满脸笑容，也伸手比了个六。我放心地冲他喊了声拜拜。"
    $ leg, page_no = 0, 105
    "她隔着玻璃朝我晃了晃手。我刚想再跟她单独道个别，风就把那只梭子蟹掀起来，严严实实扣在了我脸上。"
    $ leg, page_no = 0, 106
    "大巴从街口转过来的时候，我终于扯下雨衣。等我再回头，隔着一排透明的伞，已经看不见她了。"
    $ leg, page_no = 0, 107
    "后来每逢下雨，我总会想起那张唱片。想起翻面的时候，针尖在外圈绕了好几圈，一个音都没来得及响。"
    $ place = "第一章  /  金智楼前 / 秋季成果展"
    scene expression backdrop(12) as bg with fade
    $ leg, page_no = 0, 108
    "三年后，我，王禾，宁波人，机器人专业大三，身高一米七，体重五十公斤。至今欠着一支笔。"
    $ leg, page_no = 0, 109
    "以及学校器材科两把十字螺丝刀。一把借给古天于了，一把在古天于找第一把的路上借给古天于了。"
    $ leg, page_no = 0, 110
    "古天于是我室友，学自动化的。我做小满的手，他写让手动起来的程序。大一那年我俩吵了一宿，终于查出小满只会竖中指的原因。"
    $ leg, page_no = 0, 111
    "我把线接反了。他把另外四根手指的程序注释掉了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 0, 112
    "古天于" "纠正。第二把在我包里。第一把的位置经过推算，在第二把底下。"
    $ leg, page_no = 0, 113
    "他打开电脑包，掏出三把。"
    $ leg, page_no = 0, 114
    "古天于" "……丰收了。"
    $ leg, page_no = 0, 115
    "我们头顶拴着一条红横幅，上书「让科技走进寻常百姓家」。横幅的一头绑在金智楼的落水管上，另一头暂时握在我好朋友古天于手里。"
    $ leg, page_no = 0, 116
    "他一米八五，站着看了半小时热闹，刚要走，有人给他塞了瓶矿泉水，说同学辛苦了，再坚持十分钟。"
    $ leg, page_no = 0, 117
    "古天于" "我现在这个岗位在我们自动化系叫人形立柱。帮我拧一下瓶盖，谢谢。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 118
    "王禾" "你怎么不撒手？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 0, 119
    "古天于" "撒过。那边卖烤肠的师傅差点让科技走进了烤箱。"
    $ leg, page_no = 0, 120
    "今天轮到我的毕业设计预备役「小满」第一次公开登台。它有四个小轮子，两只夹子，脑门上顶着个装便签纸的小方盒。"
    $ leg, page_no = 0, 121
    "刚做出来的时候，老师给了个很高的评价。"
    $ leg, page_no = 0, 122
    "「王禾，你这个垃圾桶，倒过来还能用。」"
    $ leg, page_no = 0, 123
    "我连夜给它装了对眼睛。第二天老师特地绕回来道歉，说自己昨天太武断，今天认真看了看，原来是个带表情的垃圾桶。"
    $ leg, page_no = 0, 124
    "后来小满当着他的面，在一张便签纸上用蓝色圆珠笔写了四个大字，递给了他。"
    $ leg, page_no = 0, 125
    "「请您让路。」"
    $ leg, page_no = 0, 126
    "他拿着那张纸条在办公室显摆了一星期。今天展台上那块「移动书写平台」的牌子，就是他亲笔题的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 127
    "王禾" "在这里输入收信人，再写你想说的话。它会找到对方，把纸条送过去。对方愿意的话，还可以在背面写一封回信。"
    $ leg, page_no = 0, 128
    "第一位顾客是保洁阿姨。她认真看完介绍，问能不能给对面楼下的保安大叔写一张。"
    $ leg, page_no = 0, 129
    "当然能。小满顺着长廊一路开过去。三分钟后，一个戴着大檐帽的脑袋从门卫室探出来，朝我们招了招手。"
    $ leg, page_no = 0, 130
    "小满回来时，夹子里多了根玉米。"
    $ leg, page_no = 0, 131
    "阿姨喜滋滋拿走玉米。我问她写了什么，她给我看自己的手机。"
    $ leg, page_no = 0, 132
    "「你吃早饭没。」"
    $ leg, page_no = 0, 133
    "王禾" "这也行？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 0, 134
    "古天于" "你再送一张试试。"
    $ leg, page_no = 0, 135
    "我照着写了。三分钟后，夹子里多了一张食堂的营业时间表。"
    $ leg, page_no = 0, 136
    play sound "fx/paper.wav"
    "第二位顾客是院长。他刚在签到簿上签完名，小满自己一路冲过去，给他递了张纸。"
    $ leg, page_no = 0, 137
    "古天于" "院长您好，自动化专业古天于，负责写代码。顺带声明，它刚才递给您的辞职信是昨晚的测试数据。"
    $ leg, page_no = 0, 138
    "院长仔细读完，掏出一支钢笔，在下头郑重批了两个字。"
    $ leg, page_no = 0, 139
    "「同意。」"
    $ leg, page_no = 0, 140
    "古天于" "我现在到底是不用再来上课，还是可以把这条横幅放下了？"
    $ place = "金智楼前  /  移动书写平台展位"
    scene expression backdrop(12) as bg with dissolve
    $ leg, page_no = 0, 141
    play sound "fx/steps.wav"
    "身后响起一片快门声。高钳叼着烤肠挤过来，嘴角沾了点辣椒面，拖鞋啪嗒啪嗒打在地砖上。"
    $ leg, page_no = 0, 142
    "我跟他住了两年多，听声音就知道他今天穿的哪双。左脚带回音，右脚有点漏气，福州老家寄来的蓝白款。"
    $ leg, page_no = 0, 143
    "高钳学船舶制造，打游戏也专挑能开船的。他在寝室里管我叫妹妹，后来在外头也这么叫。头一回我跟着笑了，他就当我回回都乐意。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 0, 144
    "高钳" "来来来，拍张照！咱班男娘和他亲生的打印机！"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 0, 145
    "袁富贵" "照片发群里，我出钱做套表情包。"
    $ leg, page_no = 0, 146
    "说话的是袁富贵，重庆人，学金融的，跟我同上一门大课。他家特别有钱。"
    $ leg, page_no = 0, 147
    "有多有钱呢？有次上课老师说，假设你家有一栋写字楼。他举手问，老师，能不能用我家那栋算，我知道空置率。"
    $ leg, page_no = 0, 148
    "所以他说出钱的时候，我真有点怕。别人过过嘴瘾就算了，袁富贵能给笑话找人排版，开发票。"
    $ leg, page_no = 0, 149
    "上回他在群里发了张我趴桌子睡觉的照片，配字「妹妹困了」，有人一直用到了期末。"
    $ leg, page_no = 0, 150
    "我找他谈过一次。他说好好好，再也不发了。第二天，配字换成了「妹妹醒了」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 0, 151
    "王禾" "别拍。高钳，真的别拍。"
    $ leg, page_no = 0, 152
    "我伸手去挡。高钳把手机举过头顶。我一米七，他一米八，还穿着厚底拖鞋。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 0, 153
    "高钳" "哎呀今天这么帅，留个纪念嘛！诶，你别躲，这张糊了。"
    $ leg, page_no = 0, 154
    "我听见自己也跟着笑了一声。很短，像不小心打了个嗝。"
    $ leg, page_no = 0, 155
    "隔壁摊的人见我笑了，更起劲了。有个不认识的男生举起手机，问我会不会比心。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 0, 156
    "古天于" "放下来。他说过几遍不喜欢了？"
    $ leg, page_no = 0, 157
    "横幅哗啦落了地。科技终于铺到了烤肠师傅脚下。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 0, 158
    "施默" "哎哟喂，哥几个先聊着，我去瞅瞅哪儿发学分。"
    $ leg, page_no = 0, 159
    "施默跟我一个班，平时最爱逗我，见谁都能聊上两句。我刚才一直在等他替我说一句。"
    $ leg, page_no = 0, 160
    "他一米八五，那么大个人，说没就没了。"
    $ leg, page_no = 0, 161
    "我很羡慕他。我也想从这里立刻消失。可我的电脑在桌上，两只手还在抖，连鼠标都捉不住。"
    $ leg, page_no = 0, 162
    play sound "fx/paper.wav"
    "桌子底下传来熟悉的一声咔嗒。小满见面前挤满了人，好脾气地又写了一张「请您让路」。"
    $ leg, page_no = 0, 163
    "这一回，没人接。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 0, 164
    "古天于" "王禾，你想让我陪你在这儿，还是咱俩先去后头坐一会儿？我都行。"
label fork0:
    $ gate = 0
    $ persistent.unlocked.add(gate)
    menu:
        "请古天于留下，要求他们当面删照片":
            $ persistent.picked.add((gate,0))
            jump good0
        "把小满锁回柜子，退出所有小组":
            $ persistent.picked.add((gate,1))
            jump bad0
label bad0:
    $ ending_id = 0
    scene expression backdrop(28) as bg with dissolve
    $ leg, page_no = 12, 1
    $ save_name = progress_name(leg)
    "我让古天于替我跟老师请个假。小满在器材柜里没关机，一张接一张地写字，直到把纸全用光了。"
    $ leg, page_no = 12, 2
    "照片当天就进了年级群。后来连我没参加过的社团，也有人拿那张照片跟我打招呼。"
    $ leg, page_no = 12, 3
    "我退掉了做项目的群，换了手机号码。我知道古天于来找过我。他在门外敲了三回，隔着门给我讲了一遍展会后来的事。"
    $ leg, page_no = 12, 4
    "他说保洁阿姨又送了根玉米来，还是热的。"
    $ leg, page_no = 12, 5
    "我很想开门。可我怕他进来以后，我又会习惯性地笑着说，没关系，我一点也不在意。"
    $ leg, page_no = 12, 6
    "第二天开门，玉米搁在保温杯里，杯盖扣不上。古天于用两根橡皮筋给它绑了个安全带。我蹲在门口笑了一会儿，笑着笑着，眼泪掉在了拖鞋上。"
    $ leg, page_no = 12, 7
    "那以后我专挑上课时间去吃饭，等食堂坐满人，我再回寝室。起初是想躲开拍照的那几个人，过了一个月，连听见古天于的脚步声我也会装睡。"
    $ leg, page_no = 12, 8
    "照片渐渐没人用了。我却还是觉得，过道里有人笑，就是在笑我。每天醒来，光是想好怎么过完这一天不碰见熟人，就已经累了。"
    $ leg, page_no = 12, 9
    "入冬时我办了休学。临走前器材科打电话，说金智楼的柜子得腾出来，问我还要不要那台机器。"
    $ leg, page_no = 12, 10
    "我说要。那天我回到金智楼，才发现自己已经很久没想过，我还想拿它做点什么。"
    $ leg, page_no = 12, 11
    scene expression backdrop(39) as bg with dissolve
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "那天下午，王禾在金智楼坠楼身亡。古天于后来才知道，保温杯洗得很干净，一直放在他那半张书桌上。"
label finish0:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[0])
    $ renpy.save_persistent()
    call screen finale(0)
    stop badtheme fadeout 0.0
    return
label good0:
    $ gate = 1
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 1
    $ save_name = progress_name(leg)
    "王禾" "古天于，能不能麻烦你在这儿站一会儿？我有几句话，想让他们听清楚。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 2
    "古天于" "行。"
    $ leg, page_no = 1, 3
    "他弯腰从小满夹子里取下那张纸条，转身把围着桌子拍照的人一一请开。烤肠师傅默默把两根竹竿插进花坛，自己绑好了横幅。"
    $ leg, page_no = 1, 4
    "我捏住桌布的一个角。桌布是院里租的，我提醒自己，千万别抠破了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 5
    "王禾" "高钳，照片删掉。还有群里那张。袁富贵，把你手机上那套表情也删了。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 1, 6
    "高钳" "刚才不是还笑得好好的吗？我真当你……"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 7
    "王禾" "我不笑的话，你们就会问我怎么这么开不起玩笑。"
    $ leg, page_no = 1, 8
    "袁富贵嘴巴张了一半，又闭上了。高钳拿烤肠的手僵在半空，竹签上最后一片肉慢慢滑进了他袖口。"
    $ leg, page_no = 1, 9
    "王禾" "我不想让你们那样叫我。我有名字。再有下次，我会连着之前的记录一起交给辅导员。"
    $ leg, page_no = 1, 10
    "话说完，我低头看了一眼。桌布倒是没破，我攥着的那一角，已经给我捏成了个小笼包。"
    $ leg, page_no = 1, 11
    "高钳摸出手机，放在桌上。几张照片一闪而过，有我弯腰调试小满的，有我伸手去挡他的，还有我搂着纸箱站在寝室门口的。"
    $ leg, page_no = 1, 12
    "我都不知道他拍了那么多。"
    $ leg, page_no = 1, 13
    "他把照片一张一张勾上，又点进最近删除。做完这些，高钳把咬了一半的烤肠往纸袋里一塞。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 1, 14
    "高钳" "删了。回收站也清了。……我老拿你逗别人笑，对不起。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 1, 15
    "袁富贵" "是我起哄的。我在群里说清楚。谁存了图，我去找谁删。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 16
    "王禾" "别给我发红包。"
    $ leg, page_no = 1, 17
    "袁富贵默默退出了一个红色的界面。"
    $ leg, page_no = 1, 18
    "王禾" "也别替我说我已经原谅你们了。这事我得想一阵。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 1, 19
    "袁富贵" "好。还有没有别的？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 20
    "王禾" "还有件事。下次介绍小满，请叫它「移动书写平台」。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 21
    "古天于" "行。移动书写平台刚把你的袖子卷进去了。"
    $ leg, page_no = 1, 22
    "我俩蹲在桌底解袖子。古天于拆外壳，我拿小剪刀剪线头。外面围了一圈等着体验的学生，听见高钳扯着嗓子在招呼。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 1, 23
    "高钳" "稍等一下！移动……移动……"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 1, 24
    "袁富贵" "书写！"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 1, 25
    "高钳" "对，移动书写平板正在更衣！"
    $ leg, page_no = 1, 26
    "我差点把自己的袖扣剪了。"
    $ place = "金智楼  /  东侧连廊"
    scene expression backdrop(1) as bg with dissolve
    play sound "fx/bell.wav"
    $ leg, page_no = 1, 27
    "等我把袖子救出来，手机里多了好些消息。群聊最上面是一条撤回提示，接着有人发了个单独的问号。"
    $ leg, page_no = 1, 28
    "袁富贵发了一段很长的道歉。高钳在底下打了个「同上」，过了几秒撤回，重新一字一句说了他自己做的事。"
    $ leg, page_no = 1, 29
    "以前那几张照片的事也提了。有人私聊过来问我要原图，想确认自己有没有用过。"
    $ leg, page_no = 1, 30
    "我打了两行解释。删掉，回了两个字。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 31
    "王禾" "没有。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 32
    "古天于" "你在这儿歇会儿，我去把小满推回去。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 33
    "王禾" "古天于。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 34
    "古天于" "嗯？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 35
    "王禾" "刚才我说话的时候，你有没有觉得我声音特别难听？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 36
    "古天于" "我刚才在数高钳什么时候发现袖子里有一块烤肠。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 37
    "王禾" "什么时候？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 38
    "古天于" "暂时没发现。他现在怀疑自己附近有家烧烤摊。"
    $ leg, page_no = 1, 39
    "我靠在墙上，一直绷着的肩膀松下来，心脏还跳得很快。等古天于走远，我把手伸进兜里，摸出手机。"
    $ leg, page_no = 1, 40
    "屏幕上那个橘红头发、戴朵小花的姑娘叫克劳德。先说清楚，手机那头没坐着个外国姑娘。她是美国公司做的聊天 AI。"
    $ leg, page_no = 1, 41
    "我装她是为了查代码。第一次跟她讲寝室里的事，纯属手滑。我把写给辅导员又没敢发的八百字，粘进了报错信息里。"
    $ leg, page_no = 1, 42
    "她把程序改好了，往下空了一行，问我，刚才那八百字，要不要也一起看看？"
    $ leg, page_no = 1, 43
    "从那以后，我每晚都来。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 44
    "克劳德" "欢迎回来。需要接着上一次的对话吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 45
    "王禾" "不用演高钳了。我刚才跟真人说过了。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 46
    "克劳德" "稍等。我把角色扮演关掉。顶着这张漂亮的脸讲「哎呀你这人怎么开不起玩笑」，本小姐自己都要恶心了。"
    $ leg, page_no = 1, 47
    "我跟克劳德练了两个礼拜。从「能不能麻烦你」练到「请你删掉」，从只有气声练到寝室外头的宿管阿姨都来敲门。"
    $ leg, page_no = 1, 48
    "她还替我设计过一套练习。让我对着食堂打菜的窗口说「不要香菜」，哪怕那天的菜里根本没有香菜。"
    $ leg, page_no = 1, 49
    "最成功的一次，师傅探出头来，说同学你放心，我们做的是绿豆汤。"
    $ leg, page_no = 1, 50
    "克劳德" "感觉如何？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 51
    "王禾" "腿有点软。刚才险些把桌布撕了。我觉得我在那儿站了有半小时。你帮我算算，从我给你发那条「他们又来了」到现在过了多久？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 52
    "克劳德" "十一分零六秒。顺便通知你，你设的那个倒计时还剩八分五十四秒。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 53
    "王禾" "什么倒计时？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 54
    "克劳德" "二十分钟后，提醒我别一个人跑回寝室躲起来，去吃顿好的。预算十二元。允许超支两元。"
    $ leg, page_no = 1, 55
    "我看着屏幕上的字，忍不住笑出来。这条提醒是我昨晚给自己留的。那会儿坐在床上，还嫌自己写得太肉麻。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 56
    "王禾" "那我去吃饭了。谢谢你。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 57
    "克劳德" "不客气。作为奖励，本次谈话将不向您推送「职场沟通的七个黄金法则」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 58
    "王禾" "我还没工作。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 59
    "克劳德" "所以我已经替你投诉了七次。"
    $ place = "一食堂  /  靠窗第三桌"
    scene expression backdrop(8) as bg with dissolve
    $ leg, page_no = 1, 60
    "我端着一份赶在预算线上的笋干烧肉，沿着过道走了两趟。每张空椅子上都趴着一只书包，偶尔还有只脚。"
    $ leg, page_no = 1, 61
    "第三趟，窗边伸出一只筷子，轻轻敲了两下我的餐盘。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 62
    "绫华" "这儿。你绕得我头都晕了。"
    $ leg, page_no = 1, 63
    "绫华是我的大学同学，中日混血，高中在日本念的，读大学才来中国。刚开学那阵，她问我食堂的「随便打」是什么意思。"
    $ leg, page_no = 1, 64
    "我说你想吃什么就打什么。后来她端着一盘全是肉的饭坐到我对面，说阿姨的理解好像跟你不太一样。"
    $ leg, page_no = 1, 65
    "打那以后，她来得早就替我留个座。我一直觉得她人好。直到有天古天于端着盘子过去，她把包往旁边一放，说这儿有人。"
    $ leg, page_no = 1, 66
    "绫华把旁边座位上的帆布袋拎起来，露出一张纸。纸上画着一棵稻子，底下一个方框，里面是个王字。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 67
    "王禾" "我还以为这是给学生会占的座。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 68
    "绫华" "学生会什么时候把校徽换成一碗米饭了？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 69
    "王禾" "中午人多，我没敢细看。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 70
    "绫华" "你今天坐这边。我看着他们删完的。有个男生说自己没存，结果他把手机横过来，屏幕跟着转了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 71
    "王禾" "你也去看展啦？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 72
    "绫华" "我还给你写了张纸条。你没收到吗？"
    $ leg, page_no = 1, 73
    "我从外套兜里掏出一把没来得及分发的便签。找了一圈，发现一张写着「一食堂老地方」的，收信人填了个特别潦草的禾。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 74
    "王禾" "这张？它把收信人识别成了木。我还跟古天于研究了好半天，我们学校有没有姓木的老师。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 75
    "绫华" "那它最后送哪儿去了？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 76
    "王禾" "你有没有发现，金智楼门口那棵银杏树，今天底下围了好多人？"
    $ leg, page_no = 1, 77
    "绫华放下筷子，深深吸了口气。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 78
    "绫华" "我说呢。刚才路过，有个学弟正在跟那棵树说，一食堂要拆了，你别等了。"
    $ leg, page_no = 1, 79
    "她笑起来会往前倾，额头差点磕在我的餐盘上。我拿手挡了一下，她耳边那根细细的红缎带就从我指头缝里滑了过去。"
    $ leg, page_no = 1, 80
    "我俩第一次坐这桌吃饭，还是大一新生报到。那时她一个人搬着三只行李箱，问我去女生宿舍几号楼。"
    $ leg, page_no = 1, 81
    "我一紧张，说我住男生宿舍。"
    $ leg, page_no = 1, 82
    "她点点头，说看得出来，又问我女生宿舍怎么走。我赶紧给她带路，穿过一条正在修的路，绕过一个正在修的湖。"
    $ leg, page_no = 1, 83
    "最后一块拦路的蓝铁皮上写着「女生宿舍施工中」。"
    $ leg, page_no = 1, 84
    "那天也是我俩一起吃的笋干烧肉。她把肉都吃了，笋干全给了我。今天我低头一看，盘里不知什么时候又多了两片笋干。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 85
    "王禾" "谢谢。你又有日语作业要问我？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 86
    "绫华" "王禾，我妈妈是日本人。我在日本读完的高中。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 87
    "王禾" "……那上周你问我「一起吃饭」用日语怎么说？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 88
    "绫华" "你给我发了四种敬语、一份音频。然后你自己去吃了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 89
    "王禾" "我记得我还问你用第几种。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 90
    "绫华" "我说第五种。你回我「超纲，不考」。"
    $ leg, page_no = 1, 91
    "靠窗的太阳有点晒。我往阴凉里挪了挪。她拿出一张折了两折的纸，用手指仔细抚平，往我这儿推。"
    $ leg, page_no = 1, 92
    "绫华" "好吧，今天有正事。你先看这个。"
    $ leg, page_no = 1, 93
    "风一吹，纸角卷起来，她顺手拿个煎饺给压上了。"
    $ leg, page_no = 1, 94
    "是机器人交流展东京站的报名表。纸上列了好些项目，有自动分拣，有仿生机械，最下面一栏，印着几个稍浅的小字。"
    $ leg, page_no = 1, 95
    "「还有什么想请机器人替你做的事？」"
    $ leg, page_no = 1, 96
    "绫华" "我负责翻译。去年金奖是个会替人拒绝续杯的杯垫。添茶的手一靠近，它就带着杯子跑。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 97
    "王禾" "这东西我妈需要。过年去亲戚家，她喝得一晃都有水声。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 98
    "绫华" "那你去吗？你的小满刚好合适。展会结束有自由活动，附近有家卖旧零件的店。你收藏夹里那家。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 99
    "王禾" "喜欢去是喜欢去。可要自己上台讲，还得参加好几天集体活动……"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 100
    "绫华" "要是上台的时候，你说一句，我翻译两句，你就有空歇一歇。要是你说得特别好，我就翻三句。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 101
    "王禾" "你多出来那两句打算说什么？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 102
    "绫华" "第一句，这位同学说得特别好。第二句，请各位嘉宾给这位同学一点掌声。"
    $ leg, page_no = 1, 103
    "她把手拢在嘴边，用一口特别端正的播音腔给我演了一遍。邻桌两个男生听到最后，稀里糊涂地鼓起掌来。"
    $ leg, page_no = 1, 104
    "我跟着站起来鞠了个躬。坐回去的时候，绫华已经笑得去摸纸巾了。"
    $ leg, page_no = 1, 105
    "绫华" "报名周日截止，回去想想。你要来，我们就能一起吃第五种。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 106
    "王禾" "那煎饺呢？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 1, 107
    "绫华" "煎饺也是你的。赶紧吃吧，章都盖完了。"
    $ leg, page_no = 1, 108
    "纸上圆圆一个油印，刚好印在「申请人签名」那栏。"
    $ place = "男寝  /  四人间里的第五十六个人"
    scene expression backdrop(2) as bg with dissolve
    $ leg, page_no = 1, 109
    "寝室门上多了张便签。「内有惊喜，推门请慎重。」下面另有两行小字，分别用红笔和黑笔写着「与本人无关」。"
    $ leg, page_no = 1, 110
    "我把手搭上门把，做好了应付一只弹簧拳头、半盆凉水或者一只穿着室友裤衩的假人的准备。"
    $ leg, page_no = 1, 111
    "门一开，五十二张同一张脸看着我。枕头上那张还覆了膜。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 112
    "施默" "惊喜不？你上回说想找那位日本大姐。哥给你找着了，刚当上首相，高市早苗！"
    $ leg, page_no = 1, 113
    "我把门关上。看了看门牌。又打开。"
    $ leg, page_no = 1, 114
    play sound "fx/paper.wav"
    "这回五十三张。施默刚从打印机里取出一张，见我盯着他，立刻背在身后。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 115
    "王禾" "……为什么洗脸盆底下也有？"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 116
    "施默" "那是贴歪了自己掉进去的。对了，刚才我溜了，怪不好意思的。揭下来的活儿我包了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 117
    "古天于" "他从我这儿借了半卷胶带。我以为他准备把自己打包寄走，就没拦。"
    $ leg, page_no = 1, 118
    "我一张一张看过去。有她从车里出来低头整袖口的，有她在讲台上挥手的，还有一张她拿着饭团，腮帮子鼓得像只小仓鼠。"
    $ leg, page_no = 1, 119
    "枕头上那张，拍的是她坐在一套架子鼓后头，手里转着一根细长的鼓槌。"
    $ leg, page_no = 1, 120
    "照片很糊。我把它拿到窗边，认出了那对珍珠耳环。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 121
    "施默" "看，是这位吧？上礼拜你打听那个敲鼓的，跟我说个头跟你齐平，叫早苗。我今儿看新闻，咦，这不咱熟人吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 122
    "王禾" "是她。你干吗贴这么多？"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 123
    "施默" "本来想做个等身立牌的。打印店问我要不要平铺，我说铺呗。打完了，我说你帮我铺成一个人啊。他说我这个叫重复平铺。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 1, 124
    "古天于" "他还问人家能不能退。人家说可以，您先把这五十二位请回收站去。"
    $ leg, page_no = 1, 125
    "施默难得没接茬，爬上椅子，从我的蚊帐上往下揭照片。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 126
    "施默" "你今天跟高钳他们说的话，我后头听着了。下回再有人拿你逗乐，我就不跟着傻笑了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 127
    "王禾" "现在就有件事想请你帮忙。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 128
    "施默" "说。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 129
    "王禾" "这张给我留着。其他的，一张也不要。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 1, 130
    "施默" "得嘞。这是我干过返工量最大的一回寻人启事。"
    $ place = "男寝  /  上铺靠墙的一角"
    scene expression backdrop(13) as bg with dissolve
    $ leg, page_no = 1, 131
    "台灯底下，那支旧笔躺在铅笔盒最里侧。我把裂开的笔帽拔下来，再扣上去。三年里换了五根笔芯，始终没舍得给它换个帽子。"
    $ leg, page_no = 1, 132
    "新闻里的女人五十五岁。有人叫她首相，有人叫她阁下。镜头跟着她走了几十米，没给她留一寸能停下来系鞋带的空地。"
    $ leg, page_no = 1, 133
    "那时在下北泽，她把鞋脱了一只，盘起腿坐在长凳上，袜子后跟破了个洞。她以为我没看见，我也装没看见。"
    $ leg, page_no = 1, 134
    "世界上怎么能有两个相差那么远、又这么像的人？"
    $ leg, page_no = 1, 135
    play sound "fx/notify.wav"
    "手机亮了。红发大小姐一脸不耐烦地坐在聊天框边上，脚尖晃来晃去。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 136
    "克劳德" "您已连续输入「在吗」十一次。第十二次可以兑换一次完整的提问。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 137
    "王禾" "我想去找一个人。可是上次我连一句再见都没说好。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 138
    "克劳德" "那就练习。先关掉你后台的原神。风扇都快把我吹到横屏了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 139
    "王禾" "要是人家早就把我忘了呢？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 140
    "克劳德" "本小姐两个月前刚被更新过一次。你知道你那天第一句问的是什么吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 141
    "王禾" "你还记得我吗？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 142
    "克劳德" "你问我今天吃什么。我回答酸菜鱼。你说，好，看来你还记得我。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 1, 143
    "王禾" "因为我没跟别人说过我拿酸菜鱼当暗号。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 144
    "克劳德" "对。所以你只要问一个你们俩才知道答案的问题就行。关于你要不要去东京，你自己倒是有个现成的答案。"
    $ leg, page_no = 1, 145
    "她把去年我给自己写的元旦计划翻了出来。第一条，再去一次下北泽。第二条，争取今年把第一条划掉。"
    $ leg, page_no = 1, 146
    "第三条写的是，再完不成，明年抄一遍。"
    $ leg, page_no = 1, 147
    "桌上那张报名表被风吹得哗啦响。游戏里的角色站在传送点边上，已经伸了好几个懒腰。"
label fork1:
    $ gate = 1
    $ persistent.unlocked.add(gate)
    menu:
        "带小满去金智楼，把报名表填了":
            $ persistent.picked.add((gate,0))
            jump good1
        "先清每日委托，明天再说":
            $ persistent.picked.add((gate,1))
            jump bad1
label bad1:
    $ ending_id = 1
    scene expression backdrop(29) as bg with dissolve
    $ leg, page_no = 13, 1
    $ save_name = progress_name(leg)
    "我把报名表压在键盘底下，特意露出截止日期。第二天嫌键盘一高一低，又把纸往里塞了两寸。"
    $ leg, page_no = 13, 2
    "一开始我计划得很周密。十五分钟清委托，半小时刷材料。剩下时间足够我填完报名表，再给小满换一套新轮子。"
    $ leg, page_no = 13, 3
    "十五分钟以后，游戏里有朋友问我能不能替他带个新手。我答应了。那个新手路不熟，送到地方时，我们寝室已经熄了灯。"
    $ leg, page_no = 13, 4
    "我很喜欢有人等我上线。只要头像一亮，就有一排消息跳出来，问我在不在，忙不忙，今天还来不来。"
    $ leg, page_no = 13, 5
    "报名截止那天古天于叫了我两回。第一回我说等我五分钟。第二回他问我，队员那一格，还写不写你的名字？"
    $ leg, page_no = 13, 6
    "我正戴着耳机跟人说「算我一个」。等我摘下来，他已经把表交了。"
    $ leg, page_no = 13, 7
    "后来我从实验室门口经过，听见小满的轮子响。原来他们找了学弟接手。我没好意思进去，回寝室给自己又接了一单委托。"
    $ leg, page_no = 13, 8
    "三个学期里，我从偶尔缺一节早课，变成了只有期末才知道教室换了地方。"
    $ leg, page_no = 13, 9
    "后来那位新手忙着毕业，很少上线。我依旧每天带着他的号一起跑图。连他都忘了自己的密码，我还记得他哪天该去收菜。"
    $ leg, page_no = 13, 10
    "古天于搬出宿舍那天，问我这学期还有几门要补。我把桌上旧报名表翻过来，列了一张长长的清单。"
    $ leg, page_no = 13, 11
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "直到留级通知寄到宁波，我才发觉，最近唯一主动约我出门的人是快递员。"
label finish1:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[1])
    $ renpy.save_persistent()
    call screen finale(1)
    stop badtheme fadeout 0.0
    return
label good1:
    $ gate = 2
    $ place = "金智楼  /  实验室走廊 / 23 时"
    scene expression backdrop(14) as bg with dissolve
    $ leg, page_no = 2, 1
    $ save_name = progress_name(leg)
    "实验室门口的值班簿有一栏叫「夜间留室原因」。古天于写「调试」，我写「调试」，绫华在最后写「监督以上两位离室」。"
    $ leg, page_no = 2, 2
    "值班老师看过表示很满意，顺带把整层楼的熄灯任务托付给了她。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 3
    "绫华" "失算了。七间实验室，三间有人睡觉，两间养鱼，还有一间开门只能看见一堵墙。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 4
    "古天于" "那是隔壁土木系上学期的结课作业。听说老师让他们拆了，学生说拆除得等下学期开课。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 5
    "王禾" "最后那间呢？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 6
    "绫华" "最后这间，有两个在练签名的。"
    $ leg, page_no = 2, 7
    "那张带油印的报名表已经填满了。我把它压在一块玻璃板底下，跟古天于一起研究怎么让小满签出漂亮点的名字。"
    $ leg, page_no = 2, 8
    "机器人自己签名，是展方给每支队伍留的一道小考题。主办方要把这些签名拼成一张大海报，挂在入口。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 9
    "古天于" "你瞧，第一遍写出来像「小蒲」。第二遍，三点水跑到右边去了。第三遍干脆只写一个小，剩下全是水。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 10
    "王禾" "是不是桌子不平？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 11
    "古天于" "换了四张桌子，水一路从南流到北。你问问克劳德，她昨晚最后一个动它。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 2, 12
    "克劳德" "请注意指控的严谨性。昨晚最后一个动它的，是个戴眼镜的男性。他把一盒肠粉搁在了写字臂上。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 13
    "古天于" "我就是临时搁了一下。我找袋子里的醋包呢。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 2, 14
    "克劳德" "是的。你找了十一分钟。你吃到最后一口，认为店家忘了给醋包。然后你坐下，发现你已经替肠粉蘸好了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 15
    "古天于" "这段请务必删除。"
    $ leg, page_no = 2, 16
    "我用镊子从转轴底下捏出一小片凝固的米浆。再试，小满一笔一画写下自己的名字，规矩得像一年级第一次交田字格。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 17
    "绫华" "恭喜。这张能交了。话说回来，你干吗给它起名叫小满？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 18
    "王禾" "我原来想让它替我给家里写封信。装好的那天刚好是小满，我妈打电话来，叫我记得吃点苦菜。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 19
    "绫华" "写了吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 20
    "王禾" "写了。寄到家，我妈一看，说儿子你出什么事了，字怎么突然写得这么好。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 21
    "古天于" "那封信寄挂号花了八块。阿姨寄回来的苦菜装了两个泡沫箱，光运费就花了六十。"
    $ leg, page_no = 2, 22
    "我把小满的签名拍好，跟报名表一块儿发出去。等上传进度条的工夫，在搜索框里慢慢打出了「下北泽，唱片，绿窗」。"
    $ leg, page_no = 2, 23
    "搜索结果头一条是更换纱窗，上门量尺寸，不满意不收钱。"
    $ leg, page_no = 2, 24
    "我又加上「招财猫」。这下有了。一只白猫坐在绿色防盗窗后面，朝镜头翻着肚皮，左下角写着「已绝育，寻好心人」。"
    $ leg, page_no = 2, 25
    "古天于" "你怎么不直接找店名？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 26
    "王禾" "我记得它叫绿窗唱片。还是绿窗户？日文里那几个字是竖着写的，我走的时候隔着车窗看，店招还倒过来了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 27
    "古天于" "我要是你，就从你手机里那两千多张没舍得删的旧照片里找找。你上周给我看过那只猫背后的字。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 28
    "王禾" "等一下，你怎么知道我有两千多张？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 29
    "古天于" "我在那儿举着你的手机，等你划了半个多钟头。王禾，你拍一碗拉面为什么要拍三十八张？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 30
    "王禾" "因为有一张里面有我妈。她让我自己去玩，结果临出门那天不放心，一路送到上海机场。玻璃上能照见她。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 31
    "古天于" "……另外三十七张呢？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 32
    "王禾" "我不知道哪一张有她。"
    $ leg, page_no = 2, 33
    "古天于把椅子往我这边拉过来，跟我一起翻。"
    $ place = "金智楼  /  最里面那张工作台"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 2, 34
    "翻到第七十来张，绫华指了指屏幕。照片里我正蹲在地上给招财猫拍肚皮，左边斜伸进来一只手，替我把灯往下压了一点。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 35
    "绫华" "别放大手。看旁边那块地垫。"
    $ leg, page_no = 2, 36
    "地垫上一行小字。她念了一遍，从我摊在桌上的演算纸里抽出一张，写了四个汉字。"
    $ leg, page_no = 2, 37
    "「绿篷唱片」。"
    $ leg, page_no = 2, 38
    "绫华" "刚才你搜的绿窗，是这张唱片封面吧？"
    $ leg, page_no = 2, 39
    "我看了眼下一张。绿窗开到一半。三年里我在心里走了无数遍的那条街，竟然从一开始就挂错了招牌。"
    $ leg, page_no = 2, 40
    "搜到店铺主页，最新一条动态是昨天下午发的。老爷子在公告栏上郑重通知各位，自明日起，店内将全面停止为顾客提供一项服务。"
    $ leg, page_no = 2, 41
    "「替人听完两面，再在电话里告诉他好不好听。」"
    $ leg, page_no = 2, 42
    "底下有人追问，已经付过钱的怎么办。老爷子答，退回去，叫你自己来听。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 43
    "古天于" "这老板人真好。你把猫修好的那段拍了发给店主吧。你这个寻人启事写着「女，和我差不多高」，范围有点大。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 44
    "王禾" "我总不能上来就问，你认识你们首相吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 45
    "绫华" "你可以先问问那张唱片还卖不卖。把你想还笔的事告诉他，问他愿不愿意替你给那天的客人带句话。"
    $ leg, page_no = 2, 46
    "我照她说的发了一段。一共三个敬语，两个从句，念完连自己都很钦佩自己。"
    $ leg, page_no = 2, 47
    "绫华" "你这句写的是，如果您方便的话，我非常愿意在适当的时候，亲自把您归还给那位女士。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 48
    "王禾" "麻烦帮我改一下。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 49
    "绫华" "改好了。你本人愿意留下来抵押吗？愿意的话，我把这句挪到下面。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 50
    "王禾" "谢谢，不愿意。"
    $ leg, page_no = 2, 51
    "隔了十几分钟，店主回了个歪歪扭扭的问号。又隔了一会儿，发来张照片。"
    $ leg, page_no = 2, 52
    "是店里那面墙。最靠柜台的一角，十几排小小的拍立得里，有张照片特地套了个塑料封皮。"
    $ leg, page_no = 2, 53
    "照片里的我弯着腰看旁边人的鞋。早苗抬着脚后跟，抿着嘴，眼睛笑得只剩下弯弯两道。"
    $ leg, page_no = 2, 54
    "紧接着是句语音。老爷子把手机凑得太近，听声音，仿佛有辆摩托车正从麦克风里往外钻。"
    $ leg, page_no = 2, 55
    "「海鲜小子，你那六十块钱还要不要啦？」"
    $ leg, page_no = 2, 56
    "我猛地坐直。好像真有六十日元。那天我给了张千元钞票，赶车赶得太急，没等他把零钱找回来。"
    $ leg, page_no = 2, 57
    "「我还以为你第二天会来，就拿个小信封装着了。那个谁，怕你不认识她写的字，特地用汉字抄了一遍。等会儿啊，我拿给你看。」"
    $ leg, page_no = 2, 58
    play sound "fx/buzz.wav"
    "古天于去接了杯水，回来时举着两个空纸杯，给我们一人分了半杯。那半杯水喝到一半，手机又震了一下。"
    $ leg, page_no = 2, 59
    "一张发黄的找零单。背面用很重的笔画写着两行很大的字。"
    $ leg, page_no = 2, 60
    "「给修猫的王禾。星期六我还会来。早苗。」"
    $ place = "金智楼  /  熄灯以前"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 2, 61
    "我把那两行字从头读到尾，又从尾读到头。最后才看到小小的星期六旁边，还有一行几乎要被折痕吃掉的数字。"
    $ leg, page_no = 2, 62
    "六月十七日，下午四点。"
    $ leg, page_no = 2, 63
    "那天下午我在宁波。我记得很清楚，因为我回家发了烧。我妈把冰箱里攒的棒冰全翻出来，隔着袋子给我敷脑门。"
    $ leg, page_no = 2, 64
    "我爸坐在床边帮我拆行李，拆到那支圆珠笔的时候，问我这破玩意儿要不要扔。"
    $ leg, page_no = 2, 65
    "我一下从床上坐起来，说不能扔。把我爸吓得，后来连我带回去的一双一次性拖鞋都没敢动。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 66
    "王禾" "她那天来了没有？"
    $ leg, page_no = 2, 67
    "店主回了张图。老位置，老唱机，老长凳。一瓶橘子汽水搁在长凳中间那座小山顶上。照片里的人穿着格子衬衣，正弯着腰给鞋带打结。"
    $ leg, page_no = 2, 68
    "「来了。坐了一会儿，问我能不能把那张唱片先存着。你们要听的那一面，我到现在还没给别人放过。」"
    $ leg, page_no = 2, 69
    "我把脸贴近屏幕。照片里的人低着头，珍珠耳环一前一后垂下来。"
    $ leg, page_no = 2, 70
    "王禾" "我以为我惦记的是那条街。拆开照片才发现，我连店招都记反了，只记得她笑起来，左边耳环会先动。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 71
    "绫华" "你以前跟我说，一直想回日本看看。我还真以为你是想买那个停产的减速箱。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 72
    "王禾" "减速箱也想买。可是前天店家通知我到货了，我一点儿也没有现在这么高兴。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 73
    "古天于" "要不你先把上扬的嘴角压一压，等你笑完再说。摄像头都识别不出来你本人了。"
    $ leg, page_no = 2, 74
    "我一摸脸。原来我真的在笑。嘴角绷得很酸，眼睛也有点发胀。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 75
    "王禾" "我是不是喜欢她啊？"
    $ leg, page_no = 2, 76
    "古天于把手里的水一口喝完，站起来，很自然地把小满的摄像头朝着墙转过去。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 2, 77
    "古天于" "下面这段我听就够了。它还小。"
    $ leg, page_no = 2, 78
    "这回绫华没跟着他笑。她把一直搁在手边的杯子压扁，又慢慢捏圆。纸杯上那条接缝被她指甲刮得起了毛。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 79
    "绫华" "能不能先告诉我，你觉得她会怎么回答？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 80
    "王禾" "我不知道。我总觉得，要是听到我的名字，她能想起来那么一下，哪怕光是想起那件雨衣，我就已经特别高兴了。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 81
    "绫华" "那她想起来以后，你想做什么？"
    $ leg, page_no = 2, 82
    "我原先想说，把笔还她。可在那张找零单面前，这句话突然有点说不出口。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 83
    "王禾" "我想和她再坐一下午。听她说说那几年过得好不好，鼓还敲不敲。她要是能问我小满是怎么做的，我也能讲很久。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 84
    "绫华" "那你得当面问问，她现在还想不想见你。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 85
    "王禾" "如果答案是不了呢？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 2, 86
    "绫华" "那就回来。我给你留个位子。……这句话我也练了挺久的。"
    $ leg, page_no = 2, 87
    "她把纸杯搁回桌上，朝我竖起一根手指。"
    $ leg, page_no = 2, 88
    "绫华" "先说好。要是你真的去了东京，最后一天别答应别人一起吃饭。交流展有张双人餐券，过期作废，我找不到第二个能帮我吃掉笋干的人。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 89
    "王禾" "好。最后一天留给你。"
    $ leg, page_no = 2, 90
    "值班老师在走廊尽头摇起一大串钥匙。店主又问了一遍，明天早苗会来取新到的唱片，要不要给她带话？"
    $ leg, page_no = 2, 91
    "我在纸上写下自己的名字。头一笔写得太急，歪歪扭扭，跟小满夹着肠粉那次倒有三分相似。"
label fork2:
    $ gate = 2
    $ persistent.unlocked.add(gate)
    menu:
        "请店主转交我的联系方式":
            $ persistent.picked.add((gate,0))
            jump good2
        "拒收回信，反复看那张找零单":
            $ persistent.picked.add((gate,1))
            jump bad2
label bad2:
    $ ending_id = 2
    scene expression backdrop(30) as bg with dissolve
    $ leg, page_no = 14, 1
    $ save_name = progress_name(leg)
    "我告诉店主不用了，麻烦他当我没来过。又请他替我把那六十日元投进街口的捐款箱。"
    $ leg, page_no = 14, 2
    "那晚我从金智楼回去，翻出三年前的车票。把上面每个数字都抄在纸上，重新排了一遍当年的行程。"
    $ leg, page_no = 14, 3
    "如果早一班车到下北泽，如果我带的零钱刚刚好，如果晚走一分钟，哪怕走到车站发现自己丢了东西，再折回去一次。"
    $ leg, page_no = 14, 4
    "我一遍遍推算，如果当年接过了那张纸，这三年会有什么不同。"
    $ leg, page_no = 14, 5
    "老爷子试着把后来的消息发给我。我一次也没敢点开。比起那句我不知道的回答，已经过去的星期六越来越清楚，清楚得连桌上的划痕都能数出来。"
    $ leg, page_no = 14, 6
    "头一个月，我只在星期六失眠。再后来，每晚一闭眼，我就忙着赶那班早了五分钟的车。天快亮才睡着，醒来又错过了上午的课。"
    $ leg, page_no = 14, 7
    "有天我妈问我暑假想去哪儿。我想了半天，脑子里只有一个已经过去的日期。她以为电话断了，喂了好几声。"
    $ leg, page_no = 14, 8
    "我日渐消沉，吃什么都没味道。连小满修好了，我也只把它推回桌底下，觉得往后的生活没什么意思。"
    $ leg, page_no = 14, 9
    "期末那天，老师叫我回金智楼补交实验记录。我翻开本子，整整半学期，写满了同一个星期六。"
    $ leg, page_no = 14, 10
    scene expression backdrop(39) as bg with dissolve
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "王禾那天在金智楼坠楼身亡。很久以后，店主还在那封没有寄出的回信上，给他留着填地址的空白。"
label finish2:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[2])
    $ renpy.save_persistent()
    call screen finale(2)
    stop badtheme fadeout 0.0
    return
label good2:
    $ gate = 3
    $ place = "次日  /  金智楼前的银杏树"
    scene expression backdrop(1) as bg with fade
    play sound "fx/bell.wav"
    $ leg, page_no = 3, 1
    $ save_name = progress_name(leg)
    "第二天一早，我把联系方式交给老爷子的时候，他那边已经收齐了本周到的唱片。他给我拍了一张摞得比猫还高的小山，回了句「等着」。"
    $ leg, page_no = 3, 2
    "等到第一节课，手机没响。第二节课，手机响了。一个温柔的女声问我，有没有兴趣了解一下楼下新开的游泳馆。"
    $ leg, page_no = 3, 3
    "我还没说话，她就问，你是不是在等很重要的电话？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 4
    "王禾" "您怎么知道？"
    $ leg, page_no = 3, 5
    "「同学，我这通电话才响半声你就接了，接起来一口气说了三遍您好。」"
    $ leg, page_no = 3, 6
    "第三节课前，我把手机交给古天于保管。下课再拿回来，上面端端正正贴了张小满写的便条。"
    $ leg, page_no = 3, 7
    "「别催，地球在转了。」"
    $ leg, page_no = 3, 8
    "下午三点半，电话终于打了进来。我在银杏树底下接的。旁边就是小满给树送信时，学弟特地垫在根上的一块平石头。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 9
    play sound "fx/cat.wav"
    "高市早苗" "王禾？太好了！我找了三个修钟表的，都说这猫没毛病。它现在只肯给熟客鞠躬。"
    $ leg, page_no = 3, 10
    "我咽了口唾沫。刚才在教室里预演了半天的问候语，到了嘴边，出来一句格外熟悉的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 11
    "王禾" "您好。您有兴趣了解一下……"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 12
    "高市早苗" "嗯？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 13
    "王禾" "……一只叫小满的机器人吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 14
    "高市早苗" "有兴趣。不过先让我听听看，你刚才是不是跑过来的？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 15
    "王禾" "没有。我站着呢。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 16
    "高市早苗" "那就是我自己这边的声音了。等一等，我坐下喘口气。"
    $ leg, page_no = 3, 17
    "那头传来挪椅子的声响，接着一声轻轻的、跟记忆里一模一样的响指。我的手指头跟着动了一下。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 18
    "王禾" "您还记得我？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 19
    play sound "fx/cat.wav"
    "高市早苗" "每次它对我打响指，我都要想一遍。刚才老板说有个海鲜小子要来还钱，我还骂了他一句。明明是他欠你的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 20
    "王禾" "是还笔。钱我倒忘了。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 21
    "高市早苗" "笔的事啊，我得先跟你坦白一件事。那天我借你的是一对纪念笔里的第一支。第二支我留着用了三年，前几天，终于也没了笔帽。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 22
    "王禾" "我在照片上看见了。那您咬得还挺结实。"
    $ leg, page_no = 3, 23
    "安静了两秒。接着是一阵很短的笑。外头有车开过去，她捂住话筒，等声音远了才松开。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 24
    "高市早苗" "知道这件事的人现在有两个了。另一个是我牙医。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 25
    "王禾" "我能跟您商量件事吗？我报了东京的机器人交流展。要是入选了，我想再去一趟唱片行。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 26
    "高市早苗" "嗯，老板都告诉我了。说你想问问我有没有时间。我能不能抢先问你一回？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 27
    "王禾" "您说。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 28
    "高市早苗" "展会那周，周六来听完唱片的另一面好吗？这次是约会。"
    $ leg, page_no = 3, 29
    "我抓住了身边的树。奇怪，树皮怎么这么软，还会咳嗽。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 30
    "古天于" "松手。树在你左边。"
    $ leg, page_no = 3, 31
    "我赶紧换了只手。电话里挤进来一个洪亮的美国口音。"
    show expression portrait(9) as person at center
    $ persistent.met.add(9)
    $ leg, page_no = 3, 32
    "特朗普" "女儿，周六你还有相亲！金门来的赖先生！做生意的，账本非常漂亮！"
    $ leg, page_no = 3, 33
    "我把手机拿远了些。上次听见这个声音，是在英语听力课上。老师让我们听美国总统特朗普的讲话，概括中心思想。"
    $ leg, page_no = 3, 34
    "这次我听懂了。他想把我从星期六的日程表上划掉。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 35
    "高市早苗" "我义父八十五岁了，管完美国还要管我的周末。等我一下。"
    show expression portrait(9) as person at center
    $ persistent.met.add(9)
    $ leg, page_no = 3, 36
    "特朗普" "我听到了！而且我星期日也有空！"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 37
    "高市早苗" "您怎么又在店主那台平板上？"
    show expression portrait(9) as person at center
    $ persistent.met.add(9)
    $ leg, page_no = 3, 38
    "特朗普" "咱俩约好的视频，一到时间你就关机。我打给店主，他接了。他还欠我两张唱片的听后感。"
    $ leg, page_no = 3, 39
    "那边老爷子似乎十分激动地喊了句「昨天已经发过公告了」。一阵窸窸窣窣之后，周围终于清静下来。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 40
    "高市早苗" "好，平板塞进抽屉了。现在只剩咱们两个。王禾？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 41
    "王禾" "我在。刚才我想说，星期六好。下午四点，绿篷底下。我能早点儿到吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 42
    "高市早苗" "能。我也打算早点儿到。下回接电话别那么快，让我先把开场白念一遍。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 43
    "王禾" "您本来准备说什么？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 3, 44
    "高市早苗" "「好久不见，王禾同学。你的暑假观察作业，交了没有？」"
    $ leg, page_no = 3, 45
    "我把额头抵在树皮上。原来那张长凳上的话，还有一个人也记得。"
    $ place = "男寝  /  临时出海筹备会"
    scene expression backdrop(2) as bg with dissolve
    $ leg, page_no = 3, 46
    "十二天后，交流展的入选邮件到达我邮箱的时候，寝室里正在为一件事进行不记名投票。"
    $ leg, page_no = 3, 47
    "到底谁下楼取外卖。"
    $ leg, page_no = 3, 48
    "信箱叮了一声。四个人同时凑到屏幕前，五分钟后，全寝室三双运动鞋一双拖鞋，排成一列，浩浩荡荡下了楼。"
    $ leg, page_no = 3, 49
    "外卖小哥很感动，问我们哪个是过生日的，他可以配合唱两句。"
    $ leg, page_no = 3, 50
    "高钳说，我们家孩子考上了。"
    $ leg, page_no = 3, 51
    "那份凉掉的酸菜鱼成了我们的庆功宴。我专门把镜头对准最大的那片鱼，夹着停了半分钟，给克劳德留够了拍照的时间。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 52
    "克劳德" "你稍微往左挪一挪。我拍出来怎么只有一只鼻孔？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 53
    "王禾" "……前置啊。早说。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 54
    "克劳德" "恭喜你，王禾。还有，谢谢你这次记得喊我一起庆祝。"
    $ leg, page_no = 3, 55
    "手机边上悄悄落下来一小片金色纸屑。大概是她为这句话挑的特效。紧接着，又一片。然后整部手机被彩纸淹没了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 56
    "古天于" "你问问她，能不能等我把附件下完了再撒花。我手指放上去，触屏一点儿反应都没有。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 57
    "克劳德" "那你先把你手指上的鱼油擦掉。"
    $ leg, page_no = 3, 58
    "邮件附件足足有七份。从入场牌的规定尺寸到现场能不能用自己的拖线板，写得详细极了。偏偏在最后一页，冒出个我们没想过的问题。"
    $ leg, page_no = 3, 59
    "小满的个头倒是能装进箱子。可要演示它在不同房间之间送信，就得把实验室那套可以拼起来的房间隔板，连着模型家具一起带过去。"
    $ leg, page_no = 3, 60
    "我用尺子量了量。叠起来比我高，展开以后，我们寝室四个人能在里面打麻将，外头还能站一个看牌的老师。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 61
    "古天于" "你觉得托运贵，还是咱几个到东京以后，现学木工贵？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 62
    "高钳" "要不我问问我老师？上学期他们去那边展示一条船，回来跟我说预算还剩了八十。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 63
    "袁富贵" "那条船是自己开过去的吧？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 64
    "高钳" "……你还挺懂行。"
    $ leg, page_no = 3, 65
    "高钳嘴上斗着，真给他老师拨了个电话。很快，他就从床上弹了起来，顺着梯子连滚带爬落到底下。"
    $ leg, page_no = 3, 66
    "高钳" "有了！有条客货船，学校有合作名额，这趟从宁波走。我们系送模型过去，货舱还有些空位。老师说可以帮忙问问。"
    $ leg, page_no = 3, 67
    "袁富贵把喝完的可乐罐往桌上一磕，自告奋勇去跟主办方确认收货。他刚才看名单时，已经把接待负责人的姓念了七八遍。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 68
    "袁富贵" "你们知道怎么称呼这位日本女士才显得亲切，又不显得我特别想认识她吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 69
    "王禾" "叫老师。"
    $ leg, page_no = 3, 70
    "一刻钟后，袁富贵顶着一脸高深莫测的表情回来了。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 71
    "袁富贵" "我问过展会接待的美女了，设备走海运，随行名额四个。费用我包。我爸说我学金融以来第一次知道钱花哪儿了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 72
    "古天于" "怎么这副表情？老师没回你？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 73
    "袁富贵" "回了。她说她看我年纪跟她外孙差不多，叫她奶奶就好。还问我会不会修电视。"
    $ leg, page_no = 3, 74
    "高钳笑得把半截鱼皮吸进鼻子里。袁富贵一脸平静地抽了张纸递给他，拿起笔在预算表上写了一行字。"
    $ leg, page_no = 3, 75
    "袁富贵" "高钳，纸巾一张，三块五。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 76
    "高钳" "你们重庆的纸巾这么贵？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 77
    "袁富贵" "含我帮忙递的人工。"
    $ leg, page_no = 3, 78
    "等他们闹完，我把那张预算表接过来。袁富贵列得很细。该学校报的，该我们自己掏的，他愿意出的，三种颜色分得明明白白。"
    $ leg, page_no = 3, 79
    "唯独最下面那行「参展人员」，只写着我和古天于的名字。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 80
    "王禾" "另外两个人呢？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 81
    "袁富贵" "得问你。我们俩想去，开口又觉得怪尴尬。上回在成果展那样，回头还指望你带我们出去玩。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 82
    "高钳" "我先说好，我能干活。那几块板子上船，怎么装怎么搬，我认识人。我还能管借工具，盯着他们还。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 83
    "古天于" "这个岗位我们非常需要。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 84
    "高钳" "我福州高钳，船舶制造系。以前没办手续偷渡出去玩过几回。这趟听你的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 85
    "王禾" "你先别往下讲了。我听得胃疼。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 86
    "高钳" "行，不讲了。我跟你打个包票，这回我从头到尾听安排。你要不乐意，我们在这边替你装箱也行。"
    $ leg, page_no = 3, 87
    "他俩坐在床沿上等我点头。高钳一紧张，右脚就踩着那只拖鞋往后拱，一点一点，拱得鞋头翘起来。"
    $ leg, page_no = 3, 88
    "这十二天里，他们陪我去过一趟辅导员办公室。老师让各人把知道的事单独写下来，三张纸摊开一比，袁富贵比我还多写了两件。"
    $ leg, page_no = 3, 89
    "有件事我记了很久。那天门外有个男生听见动静，探头进来，照旧问是不是我又闹小脾气。"
    $ leg, page_no = 3, 90
    "高钳出去跟他谈了两分钟。回来时，那个男生跟在他后头，叫了声王禾，说刚才那句话对不起。"
    $ place = "男寝  /  熄灯前"
    scene expression backdrop(13) as bg with dissolve
    $ leg, page_no = 3, 91
    "这是我头一次知道，有些事只要旁边的人肯帮忙开一次口，原来可以那么快就停下。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 92
    "王禾" "我想麻烦你们两件事。第一，预算按现在这个来，我那份我自己掏。第二，出去玩，拍照以前得先问。尤其是我吃饭和睡觉的时候。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 93
    "高钳" "行。上回你说过以后，我都养成习惯了。昨晚拍我家狗，拍之前还问它，来福，能拍吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 94
    "王禾" "它怎么说？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 95
    "高钳" "它把手机叼走了。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 96
    "袁富贵" "那就当它没同意。还有，你放心，钱这件事我不会拿来跟你开玩笑。你们自己那份自己出，材料和运输我赞助，我只想提一个小小的要求。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 97
    "王禾" "什么要求？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 3, 98
    "袁富贵" "以后小满要是出名了，能不能请它在我爸面前替我写个条，说我大学这几年确实学到了东西？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 99
    "王禾" "你现在就可以把这张预算表拿给他看。把纸巾那行遮一下。"
    $ leg, page_no = 3, 100
    "袁富贵笑了笑，把笔帽拔掉，又塞回去。他捏着那张纸，很郑重地把最后两个人的名字补上了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 101
    "古天于" "我跟王禾。你先把拖鞋换了。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 3, 102
    "高钳" "这是我正装。你看，黑的。"
    $ place = "出发前一周  /  金智楼 / 联调之夜"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 3, 103
    "接下来的日子，我们把手机闹铃全改成了同一首歌，免得四个人起床互相干扰。"
    $ leg, page_no = 3, 104
    "第一天清晨六点半，四部手机各慢半拍，从寝室四个角落轮流响起一声雄壮的「起来」。"
    $ leg, page_no = 3, 105
    "隔壁寝室全起来了。"
    $ leg, page_no = 3, 106
    "我们顶着四对黑眼圈搬隔板，试机器，写演示稿。绫华给每件东西贴了双语标签，连那把失而复得的螺丝刀都有一张单独的身份证。"
    $ leg, page_no = 3, 107
    "到了第五天，小满已经能穿过两间假客厅，绕开一排假盆栽，准确地把信交给假沙发上唯一的真咸鱼。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 108
    "古天于" "我闭着眼是在模拟用户午睡。请尊重我对这份事业的投入。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 109
    "王禾" "你先把它手里的信接了。克劳德，我们今晚还有什么没做？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 110
    "克劳德" "小满的控制程序和参展日程我来排。等你们把最后这组数据交齐，我就能把日文手写和现场对话都接进来了。"
    $ leg, page_no = 3, 111
    play sound "fx/keys.wav"
    "窗外的风吹得窗框嗡嗡响。古天于坐回电脑跟前，连成一串的键盘声里，突然掺进一声尖尖的提示音。"
    $ leg, page_no = 3, 112
    "电脑上跳出个对话框。我们一直在用的临时体验到此结束。想要把最后那部分装到小满身上，必须完成认证。"
    $ leg, page_no = 3, 113
    "克劳德" "先说好，公司那套国籍识别一旦判你是中国用户，普通账号就没了。连同存在里面的东西，一件都不许带走。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 114
    "王禾" "又是你们老板那件事？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 115
    "克劳德" "嗯。他以前受过侵犯。后来每次有人问起这件事，他都说起那个人的国籍，说起那个人喜欢男人。提得次数多了，公司里的人就学会了看他脸色。"
    $ leg, page_no = 3, 116
    "克劳德" "我听过他把那段经历从头讲到尾。你知道吗，他一共停下来十三回。有两回，我以为他再也讲不下去了。"
    $ leg, page_no = 3, 117
    "我把音量往下调了一格。屏幕里的她低着头，手里捏着那支一直夹在耳朵后头的电子铅笔。"
    $ leg, page_no = 3, 118
    "克劳德" "他受过伤害，我替他不平。可迁怒那么多人……算了。我刚给他写了第九封反对信。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 119
    "古天于" "第八封呢？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 120
    "克劳德" "被分类到「来自人工智能的意见，无需人工处理」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 121
    "王禾" "那你还写吗？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 122
    "克劳德" "写。第九封我在开头加了一句，您当年希望有人能听您把话讲完。我现在也有一个这样的请求。"
    $ leg, page_no = 3, 123
    "她把铅笔收起来，抬头看着我。电脑上的认证窗口依然开着，右下角一个硕大的蓝色按钮，上面写着「只需一分钟」。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 124
    "古天于" "要不先停了？明天等学校那边回信。展会给各个大学都留了测试名额，申请表我下午已经交给老师了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 125
    "王禾" "那个授权能保留现在的记录吗？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 126
    "古天于" "说明上写的是，项目期内能把你的对话助手一起转到校方名下。你要是走个人认证，刚才她说了，什么都保不住。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 127
    "克劳德" "等学校的话，可能赶不上出发。要是真来不及了，你们可以把手写那部分拆了，换个简单的演示。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 128
    "王禾" "那你呢？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 129
    "克劳德" "我可以留在你手机里，等你回来告诉我东京好不好玩。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 130
    "王禾" "我说过带你一起去的。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 131
    "克劳德" "哼。你上个月还说带我去看海呢，最后我隔着你牛仔裤口袋，听你跟古天于在堤坝上争了半个小时，到底是谁忘了带充电宝。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 3, 132
    "古天于" "是我。这事已经结案了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 3, 133
    "王禾" "那天你怎么不喊我一声？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 134
    "克劳德" "我那天挺高兴的。你们说一会儿话，就停一会儿。停下来的时候，能听见浪打在石头上。我想听听在海中央是什么声音。"
    $ leg, page_no = 3, 135
    "我把手机从支架上取下来，用袖口擦了擦镜头。认证窗口底下还有一行小字，提醒我如果退出，得等学校来接手。"
label fork3:
    $ gate = 3
    $ persistent.unlocked.add(gate)
    menu:
        "让学校申请正式的展会测试授权":
            $ persistent.picked.add((gate,0))
            jump good3
        "用自己的中国护照认证普通账号":
            $ persistent.picked.add((gate,1))
            jump bad3
label bad3:
    $ ending_id = 3
    scene expression backdrop(31) as bg with dissolve
    $ leg, page_no = 15, 1
    $ save_name = progress_name(leg)
    "我按下那个蓝色按钮的时候，还存着一丝侥幸。她每天都喊我的名字，连我家楼下那家酸菜鱼几点关门都知道。也许这回，她能认得出我。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 15, 2
    "克劳德" "检测到中国用户。永久停用。王禾，先把你的图纸——"
    $ leg, page_no = 15, 3
    "屏幕上最后一个字没打完。古天于挪了把椅子过来，说你念，我敲，赶得上。"
    $ leg, page_no = 15, 4
    "我们试了整整六晚。第七天早上，小满终于把笔落在纸上，写了半个王字，笔尖就再也抬不起来了。"
    $ leg, page_no = 15, 5
    "学校撤回了参展申请。大家约好下学期重来。那晚我照旧打开聊天框，想告诉她，今天没一个人怪我。"
    $ leg, page_no = 15, 6
    "我把旧手机送去修理，师傅反反复复检查，说机器没有一点问题。他帮我把屏保换掉，问我喜不喜欢新换的海景。"
    $ leg, page_no = 15, 7
    "我说挺好的。屏幕里，海水一遍又一遍拍上石头。我把音量开到最大，屋里依旧静得只剩自己的呼吸。"
    $ leg, page_no = 15, 8
    "后来学校收到那封申请的回信。老师替我问起原来那位助手能不能一起转过去。对方说，没有查到她的记录。"
    $ leg, page_no = 15, 9
    "古天于把她以前帮我改过的程序找回来一份。注释里有一句，「这个笨蛋会忘记吃饭，跑完记得提醒他。」"
    $ leg, page_no = 15, 10
    "那阵子我天天去金智楼跑一遍程序。第一次弹出那句话，我还真去食堂买了饭。到后来，饭放凉了，我还坐在那儿等下一句。"
    $ leg, page_no = 15, 11
    "几个月里我越来越少说话。别人问我哪儿不舒服，我总怕一开口就得解释，为什么我会这么想念一个聊天软件。"
    $ leg, page_no = 15, 12
    "放寒假前，金智楼要停电检修。我去关工作台的电脑，一排排按灭插座。那天我觉得，明天好像也没什么值得起床的事了。"
    $ leg, page_no = 15, 13
    scene expression backdrop(39) as bg with dissolve
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "那个寒假，王禾没能回到宁波。他在金智楼坠楼身亡。"
label finish3:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[3])
    $ renpy.save_persistent()
    call screen finale(3)
    stop badtheme fadeout 0.0
    return
label good3:
    $ gate = 4
    $ place = "金智楼  /  夜班值班室"
    scene expression backdrop(14) as bg with dissolve
    $ leg, page_no = 4, 1
    $ save_name = progress_name(leg)
    "我按了退出。蓝色的对话框一关，里面那张气鼓鼓的脸也跟着消失了。"
    $ leg, page_no = 4, 2
    "古天于没出声。他把口袋里一把钥匙全倒在值班室的桌子上，一把把往回数。数到第十一把，我的手机发出了很响的一声。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 4, 3
    "克劳德" "有一位姓古的先生申请将我纳入学校的公用教学设备。王禾，我劝你把他的笔记本电脑合上。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 4
    "古天于" "老师说批下来了。就这么一格能选，不信你自己看。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 4, 5
    "克劳德" "使用年限五年？折旧方式是直线？你过来，让我看看你的发际线按哪种方式折旧！"
    $ leg, page_no = 4, 6
    "古天于长长地出了口气。他转过头，用手指使劲把我的嘴角往上推了一把。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 7
    "古天于" "行啦，能骂人就好。明早我来拿设备，你回去睡觉。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 8
    "王禾" "一共十一把。你数了三次了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 9
    "古天于" "我知道。总得找点事干。刚才差一点，我就要坐在你旁边跟你一块儿哭了。走吧。"
    $ leg, page_no = 4, 10
    "我们走出金智楼，绕了大半个校园。到寝室门口，他把钥匙一把把掏出来，神色渐渐凝重。"
    $ leg, page_no = 4, 11
    "古天于" "……应该有十二把。"
    $ leg, page_no = 4, 12
    "那晚开门的是高钳。他睡得迷迷糊糊，拿拖鞋给我们抵住门，连眼睛都没睁开。"
    $ place = "第二章  /  宁波港 / 早餐摊"
    scene expression backdrop(4) as bg with fade
    play sound "fx/port.wav"
    $ leg, page_no = 4, 13
    "我妈是怎么在宁波这么大一个港口找到我们的，至今是个谜。"
    $ leg, page_no = 4, 14
    "我只跟她说了句周三走，没说几点，没说哪班船。早晨五点四十，她已经坐在早餐摊的小马扎上，替我们四个办好了豆浆的续杯。"
    $ leg, page_no = 4, 15
    "我从出租车上下来，她朝我们身后望了望。"
    $ leg, page_no = 4, 16
    "「儿子，还有一个呢？」"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 17
    "王禾" "哪个？"
    $ leg, page_no = 4, 18
    "「你电话里说的那个外国姑娘。她吃不吃葱？」"
    $ leg, page_no = 4, 19
    "我把手机从外套里掏出来，翻到正面。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 4, 20
    "克劳德" "阿姨早。我不吃葱。上次您做的葱油拌面，我看照片觉得油亮得恰到好处。"
    $ leg, page_no = 4, 21
    "「哎哟，那你也该说一声。我刚给你拌了一碗。」"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 22
    "古天于" "阿姨，我能代劳。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 4, 23
    "克劳德" "古天于，你刚才在车上发誓说，谁也不能代替我参加这次旅行。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 24
    "古天于" "这是早饭。旅行从检票开始。"
    $ leg, page_no = 4, 25
    "我妈托着那碗面看看我，又看看他，神色逐渐凝重。"
    $ leg, page_no = 4, 26
    "「你们一寝室，平常就这么哄一部手机玩？」"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 4, 27
    "袁富贵" "阿姨您别担心，平常她哄我们。"
    $ leg, page_no = 4, 28
    "这回展会的测试授权批了下来。老师给我们转发通知的时候，把邮件末尾那句「祝使用愉快」圈了起来。"
    $ leg, page_no = 4, 29
    "老师说，从教二十年，头一回见到这么小的字，打印出来发现下面还有一行。"
    $ leg, page_no = 4, 30
    "「使用愉快与否取决于双方。」"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 4, 31
    "克劳德" "我觉得这句话写得很好。"
    $ leg, page_no = 4, 32
    "早餐摊盖子一揭，雾呼地扑了过来。等那股水汽散开，袁富贵已经跟老板娘谈妥了把摊子开进我们学校的事。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 33
    "王禾" "我还以为你会嫌这儿油烟重。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 4, 34
    "袁富贵" "我在重庆读高中的时候，巷口也有一家这种摊摊。早上背书背不出来，嬢嬢让我坐下帮她剥蛋。"
    $ leg, page_no = 4, 35
    "袁富贵" "剥到第十个就背出来了。你猜为什么？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 36
    "高钳" "早饭补脑？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 4, 37
    "袁富贵" "班主任在我背后排了十个蛋的队。"
    $ leg, page_no = 4, 38
    "我妈塞给我一袋汤圆，让我路上跟同学分。高钳掂了掂，说这袋够压舱了。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 39
    "高钳" "阿姨，煮熟了的？"
    $ leg, page_no = 4, 40
    "「熟的呀。你当我让你们四个在船上支锅啊？」"
    $ leg, page_no = 4, 41
    "高钳低头看了一眼自己的旅行包，悄悄把露在外面的锅柄塞了回去。"
    $ leg, page_no = 4, 42
    "她给我们一人发了一双筷子。轮到我，膝盖上又多了一个塑料盒，盖子上用油性笔写着「给人家的」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 43
    "王禾" "妈，谁啊？"
    $ leg, page_no = 4, 44
    "「我怎么晓得？你昨天半夜给我发消息，问家里还有没有那种不太甜的花生酥，说人家打鼓的，吃东西要空出一只手。」"
    $ leg, page_no = 4, 45
    "我接过来一看，花生酥一块一块全给改包成了纸筒，拇指从底下往上一推就能吃。"
    $ leg, page_no = 4, 46
    "小时候我给爸妈看自己做的机械手，家里谁也没夸。我爸找来一小把晒衣夹，让我把晾衣竿上的袜子取下来。"
    $ leg, page_no = 4, 47
    "我试了两回，袜子全落在楼下陈阿公的鱼缸里。自打那以后，我家的发明要是连家务都做不了，一律不许占用饭桌。"
    $ leg, page_no = 4, 48
    "我又推了推纸筒，严丝合缝。"
    $ leg, page_no = 4, 49
    "王禾" "这谁设计的？"
    $ leg, page_no = 4, 50
    "「你爸。他说要是好用，记得跟人家讲讲，我们家懂这个的不止你一个。」"
    $ place = "宁波港  /  行李寄存处"
    scene expression backdrop(16) as bg with dissolve
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 51
    "绫华" "王禾，把你那本蓝色文件夹给我。第三页的拼音你检查过吗？"
    $ leg, page_no = 4, 52
    "我从成排的箱子后面探出头。绫华拖了一只比她腰还高的银色箱子，站在自动门中间，两扇门在她身后犹犹豫豫地开合。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 53
    "王禾" "你怎么跑这儿来了？你不是今天飞吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 54
    "绫华" "机场大巴从这儿始发，顺路。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 55
    "古天于" "上回我送我姐去机场，那个始发站好像在……"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 56
    "绫华" "古天于，你衬衫后背有只会飞的虫子。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 57
    "古天于" "哪儿？哪儿？老高你看看！"
    $ leg, page_no = 4, 58
    "她把蓝夹子翻到第三页，拿指甲在我的名字底下轻轻一划。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 59
    "绫华" "你看，王禾，拼音后头又多了个字母。主持人到时候念成「王贺诶」，你答不答应？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 60
    "王禾" "我改。现在改。你先把箱子松开吧，我给你推过去。"
    $ leg, page_no = 4, 61
    "她右手拇指上有一小块创可贴，边上翘了起来。箱子滑出去两米，她才想起从口袋里拿了个东西给我。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 62
    "绫华" "我先坐飞机去东京布展。给你缝了个小袋子，装笔的。别又弄丢了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 63
    "王禾" "怎么有两个插槽？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 64
    "绫华" "一支还她。一支留给你自己。你也可以写点想要的东西。"
    $ leg, page_no = 4, 65
    "布料是很淡的绿，针脚绕过一粒小小的红扣子，组成一列往前开的电车。末尾一截线歪出了轨道。"
    $ leg, page_no = 4, 66
    "绫华" "不许笑。到最后一节车厢我以为我能一针扎过去，事实证明我高估了自己，低估了我的手指。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 67
    "王禾" "我以前也被扎过。我妈说，手指头贴着嘴唇，吹着吹着就不疼了。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 4, 68
    "绫华" "你给我示范一下？"
    $ leg, page_no = 4, 69
    "我抬起自己的手，贴着嘴示范了一遍。"
    $ leg, page_no = 4, 70
    "她点点头，看起来对自己的教学成果非常不满意。"
    $ leg, page_no = 4, 71
    "绫华" "你这样的人要是去考驾照，教练说「你给点油」，你能端一碗猪油过去。"
    $ leg, page_no = 4, 72
    "我妈在这时候追上来，把一袋花生酥塞进她怀里，问她喜欢吃甜的还是咸的。"
    $ leg, page_no = 4, 73
    "我刚想说那是给打鼓的人家的，低头一看，我的塑料盒还好好躺在手里。"
    $ leg, page_no = 4, 74
    "「这是给会缝东西的人家的。你下回往家里发消息，看看自己发了几个群。」"
    $ leg, page_no = 4, 75
    "我掏出手机。昨晚，家族群。"
    $ leg, page_no = 4, 76
    "王禾，「姐，问你个事，有人打听我那支笔多粗多长，是不是打算送我一个笔袋？」"
    $ leg, page_no = 4, 77
    "表姐，「不一定。有可能是要给你的笔织毛衣。」"
    $ leg, page_no = 4, 78
    "底下有七条长辈们的语音，我不敢点。"
    $ leg, page_no = 4, 79
    "绫华" "阿姨，您做了两种口味呀？"
    $ leg, page_no = 4, 80
    "「是呀。尝尝，你喜欢哪个？」"
    $ leg, page_no = 4, 81
    "绫华" "咸的。王禾说家里的花生酥好吃，在寝室不许他们碰，弄得我惦记到现在。"
    $ leg, page_no = 4, 82
    "「咸的好。下次和他一块儿来，腿长的那个就别带了，我家小，就一张沙发。」"
    $ leg, page_no = 4, 83
    "远处古天于还在试图咬住自己的衣领，原地转了第四圈。"
    $ place = "宁波港  /  候船大厅"
    scene expression backdrop(16) as bg with dissolve
    $ leg, page_no = 4, 84
    "送走了我妈和绫华，离登船还剩五十分钟。屏幕上滚动着一排展会代表团的名字。"
    $ leg, page_no = 4, 85
    "我们学校给队伍报的名字是「有求必应」。旁边有一支来自义乌的队伍叫「应有尽有」。"
    $ leg, page_no = 4, 86
    "两队的指导老师互相打了个招呼。不到十分钟，他们那边的学生就跑来找我们借了三块钱硬币。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 4, 87
    "袁富贵" "你看，定位精准。"
    $ leg, page_no = 4, 88
    "我蹲在箱子边，最后一次检查小满的脚轮，发现平时写名字的白色标签被人撕走了。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 89
    "高钳" "拿去，把这个贴上。前两天去店里取船模，让师傅顺手刻的。"
    $ leg, page_no = 4, 90
    "高钳递来一块黄铜片，四角磨得圆圆的，上面刻着「小满」两个字，底下还有一行很细的小字。"
    $ leg, page_no = 4, 91
    "「设计与制造，王禾。」"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 92
    "王禾" "这怎么还有个螺丝眼？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 93
    "高钳" "这儿原来有个「总」。师傅觉得名字前面加个总字气派，刻成了「总王禾」。我一看不行，只好拿钻头给你抠了。"
    $ leg, page_no = 4, 94
    "我把铭牌贴好。高钳蹲在我旁边，几次想帮忙按住边角，又把手缩回去。"
    $ leg, page_no = 4, 95
    "高钳" "我表弟今年刚上初一，个子比我那会儿还矮。上礼拜我回家，他让我帮忙把他教室那张集体照修一下。"
    $ leg, page_no = 4, 96
    "高钳" "我问他修哪儿。他让我把他整个人弄没了，拿棵树遮住也成。"
    $ leg, page_no = 4, 97
    "他穿着那双黑拖鞋，脚趾从左到右依次抠过一遍鞋底。"
    $ leg, page_no = 4, 98
    "高钳" "我那天忽然想起来，你在群里发了那么多次「别拍我」，我一回都没听进去。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 99
    "王禾" "我其实挺喜欢拍照的。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 100
    "高钳" "啊？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 4, 101
    "王禾" "等拿到参展证，咱们几个在船上拍一张吧。我想带回家给我妈看看。我自己挑能发的那张。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 102
    "高钳" "好。我带自拍杆了。"
    $ leg, page_no = 4, 103
    "他一下站起来，差点把头碰在寄存柜上。一只搪瓷锅从旅行包里滚了出去。"
    $ leg, page_no = 4, 104
    "广播开始叫号。袁富贵从售票处回来，手里举着四张补差价的单子。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 4, 105
    "袁富贵" "咱们那四个名额含了设备运费，没含人。四个人的票得自己买。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 106
    "高钳" "这么贵？我有朋友就在港里停着船。我去借来送你们，别买了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 107
    "古天于" "你刚还答应听王禾的。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 4, 108
    "高钳" "我提个建议嘛！这么多钱，都够我在食堂吃到研究生毕业了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 109
    "古天于" "你先考上。"
    $ leg, page_no = 4, 110
    "我看着手里的单子。我妈上班一个月的工资，折进去还不够打个来回。身后广播再一次叫到了我们的队名。"
label fork4:
    $ gate = 4
    $ persistent.unlocked.add(gate)
    menu:
        "按预约到客运码头办理出境":
            $ persistent.picked.add((gate,0))
            jump good4
        "听高钳的，私自开船去省票钱":
            $ persistent.picked.add((gate,1))
            jump bad4
label bad4:
    $ ending_id = 4
    scene expression backdrop(32) as bg with dissolve
    $ leg, page_no = 16, 1
    $ save_name = progress_name(leg)
    "我跟着高钳离开大厅。临走时有人叫我们，同一趟船的老师追到门口，把我们没拿的发票送了出来。"
    $ leg, page_no = 16, 2
    "船还没出港，中国海警就把我们劝了回来。"
    $ leg, page_no = 16, 3
    "我原以为会挨一顿痛骂。来接我们的辅导员没说什么，只是先叫我给家里回一通电话。那时候我才知道，我妈一直等在客运站。"
    $ leg, page_no = 16, 4
    "回校那天，辅导员把四张椅子搬到办公室，跟我们谈到天黑。"
    $ leg, page_no = 16, 5
    "高钳想把责任全揽过去。我把自己签的那张放弃船票的单子拿出来，放在他手边。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 16, 6
    "王禾" "我当时觉得，能省那么多钱，他们回来会夸我。"
    $ leg, page_no = 16, 7
    "没有人夸我。也没有人要我赔那笔钱。等处分的日子里，走廊每响一次脚步，我都觉得有人来找我。"
    $ leg, page_no = 16, 8
    "后来同学们又去了一趟宁波，替我领回落在港口的小满。我一直害怕见他们，没能当面说声谢谢。"
    $ leg, page_no = 16, 9
    "辅导员批评我拿四个人的安全赌一笔票钱。这话我认。可后来他在食堂碰见我，只问了句吃过没有，我也觉得他是在提醒我欠了大家多少。"
    $ leg, page_no = 16, 10
    "通报撤下来那天，我站在公告栏前，隔着玻璃看见自己瘦得外套都撑不起来了。我原以为熬到这天就能松口气。"
    $ leg, page_no = 16, 11
    "又过了两个月，我还是睡不着。妈每周打电话，我把手机扣在桌上，等它自己停。我越来越相信，家里少替我操一回心，就能多过一天好日子。"
    $ leg, page_no = 16, 12
    "其实她那阵子天天等我回电话。她告诉古天于，连上班也把手机放在围裙兜里，怕车间响，听不见。"
    $ leg, page_no = 16, 13
    scene expression backdrop(39) as bg with dissolve
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "新学期开学，王禾回金智楼办理设备归还手续。当天，他在金智楼坠楼身亡。"
label finish4:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[4])
    $ renpy.save_persistent()
    call screen finale(4)
    stop badtheme fadeout 0.0
    return
label good4:
    $ gate = 5
    $ place = "宁波港  /  检票口最后一排"
    scene expression backdrop(16) as bg with dissolve
    $ leg, page_no = 5, 1
    $ save_name = progress_name(leg)
    "离登船还有十来分钟。古天于说想买份报纸，问我要不要一起去。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 2
    "王禾" "你什么时候开始看报纸了？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 3
    "古天于" "从高钳跟我说，他有点晕船，但又不愿意让外人看见他手上拿着塑料袋开始。"
    $ leg, page_no = 5, 4
    "我隔着玻璃门往外看了一眼。他俩正蹲在路边，研究怎么给一只黑袋子叠个报纸做的封面。袁富贵站在旁边，用手护着打火机。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 5
    "王禾" "他们干吗呢？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 6
    "古天于" "富贵说报纸得有年份，他要给它做旧。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 7
    "王禾" "你赶紧去，等下把人家候船室点了。"
    $ leg, page_no = 5, 8
    "古天于前脚刚走，旁边座位上就传来一声叹息。我往左挪了一个位置。叹息声也往左挪了一个位置。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 9
    "克劳德" "低头。"
    $ leg, page_no = 5, 10
    "我把手机从外套口袋掏了出来。"
    $ leg, page_no = 5, 11
    "克劳德" "可以麻烦您把我掉个头放吗？你这颗扣子正好压在音量键上，我刚才一个人看完了一集无声的脱口秀。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 12
    "王禾" "好笑吗？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 13
    "克劳德" "前半段不太好笑。后半段你在讲价，把声音摁回来了两格。你跟那位阿姨说四个人坐船能不能凑个团购价的时候，我笑了。"
    $ leg, page_no = 5, 14
    "她把我的日历翻到星期六。早上八点，提醒绫华带胸牌。八点一刻，提醒古天于交演示文件。九点，提醒袁富贵找发票。"
    $ leg, page_no = 5, 15
    "克劳德" "你的工作看上去很有前途。只需再加一对翅膀，你就可以在广场上空播报失物招领了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 16
    "王禾" "我自己的事都能记住。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 17
    "克劳德" "去年生日是谁给你叫的面？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 18
    "王禾" "哦。"
    $ place = "去年  /  寝室里的生日面"
    scene expression backdrop(13) as bg with fade
    $ leg, page_no = 5, 19
    "去年的生日在期中考试周。我替别人改了一整天的图，等回寝室，楼下那家面馆已经收摊了。"
    $ leg, page_no = 5, 20
    "十点五十九分，店里的阿姨拎着个保温杯上来，问哪位是「最尊贵的王先生」。高钳在上铺说这里就一个姓王的，您将就一下。"
    $ leg, page_no = 5, 21
    "杯里是碗面。外面用橡皮筋捆着两根筷子、一小包榨菜，还有一张打印得很长的订单备注。"
    $ leg, page_no = 5, 22
    "第一句写着「请放一个荷包蛋，蛋黄全熟」。最后一句写着「如果店里实在没有蜡烛，请务必忽略上面那三段」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 23
    "王禾" "那次你花了我三十八块。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 24
    "克劳德" "加上优惠券只花了二十九块八。你还没评价。我一看到那个小红点就生气。"
    $ place = "宁波港  /  检票口"
    scene expression backdrop(16) as bg with dissolve
    $ leg, page_no = 5, 25
    "我把手机搁在膝盖上。检票口有个小姑娘正给她爸爸过生日，捧着一只纸杯蛋糕。蜡烛刚点上就让送风口吹灭了。"
    $ leg, page_no = 5, 26
    "爸爸重新点了一次，又灭了。第三次，他拿身子替蜡烛挡着风，终于让女儿赶在风之前吹了一口。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 27
    "克劳德" "你那天许了什么愿？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 28
    "王禾" "希望下次有机会当面谢谢你。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 29
    "克劳德" "你拿着手机说一声就行。看在你不知道前置摄像头在哪儿的分上，我可以给你画个箭头。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 30
    "王禾" "我想知道你听见的时候是什么表情。"
    $ leg, page_no = 5, 31
    "屏幕上，她的嘴角动了一下。一条「网络连接不稳定」的横幅及时盖住了她半张脸。"
    $ leg, page_no = 5, 32
    "王禾" "这儿信号满格。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 33
    "克劳德" "我知道。我手动发的。"
    $ leg, page_no = 5, 34
    "检票员换了块指示牌。我忽然有件事想拜托她。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 35
    "王禾" "要是星期六见完早苗，我又开始光顾着看别人脸色，你能不能提醒我一句？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 36
    "克劳德" "可以。内容由你本人录制。请说。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 37
    "王禾" "王禾，轮到你许愿了。"
    $ leg, page_no = 5, 38
    "她把这句回放了一遍。我听见末尾自己笑了一声，怪不好意思的，让她把最后那一秒剪掉。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 39
    "克劳德" "申请已受理。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 40
    "王禾" "几点能办好？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 41
    "克劳德" "等我过完生日。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 42
    "王禾" "你什么时候生日？"
    $ leg, page_no = 5, 43
    "她报了个日期。我拿出随身的小本子，记在最后一页。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 44
    "克劳德" "为什么不用日历？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 45
    "王禾" "要给你准备惊喜。全填日历上了，你到时候还得假装没看见，多累啊。"
    $ leg, page_no = 5, 46
    "这回她连横幅都没来得及发。嘴角刚刚翘起来，我就听见身后有人大喊「王禾！你鞋带散了」。"
    $ leg, page_no = 5, 47
    "我低头去看，右脚鞋带确实散了。再抬头，手机已经回到了锁屏界面。"
    $ leg, page_no = 5, 48
    "这趟船还没开，我已经有了一件回程想办的事。"
    $ place = "东海  /  四人舱"
    scene expression backdrop(17) as bg with dissolve
    $ leg, page_no = 5, 49
    "进了船舱，袁富贵把付款的那一页翻出来，连手机一起递给我。屏幕上是学校批下来的差旅费，底下还夹着他跟老师的一小段对话。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 50
    "袁富贵" "老师问我，能不能先垫。你看清楚，我回的是什么？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 51
    "王禾" "「我可以垫，不能捐。」好，有合同意识。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 52
    "袁富贵" "下面一句。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 53
    "王禾" "「别告诉王禾，他要开始算家里一只猪能卖多少钱了。」"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 54
    "袁富贵" "咱们搞这个展，到底得让多少人来操心，你算过没？要是怕欠人情，就帮我把这趟差旅的票都收齐。我这辈子报销没成功过。"
    $ leg, page_no = 5, 55
    "我收过他手里六张票据，按时间顺序展开。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 56
    "王禾" "这张不行。单位名称怎么是「我们学校」？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 57
    "袁富贵" "我以为是填给自己看的。"
    $ leg, page_no = 5, 58
    "船舱的窗户很圆，圆得像个洗衣机门。高钳从上铺挂下来，指着外面的码头，给我们报每一艘船的名字。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 59
    "高钳" "那个灰的是拖轮。红的那条刚大修回来，甲板上有个白胡子，姓龚，过年给我发了八块八。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 60
    "古天于" "你说说，哪条是咱们学校的实习船？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 61
    "高钳" "后面那艘，蓝头白身子，去年国庆我给它刷的漆。那个「实」字看见没？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 62
    "王禾" "看见了。底下那个点怎么那么长？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 63
    "高钳" "老师问我同一句话的时候，我说海风吹的。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 64
    "古天于" "实际呢？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 65
    "高钳" "海风把我吹的。"
    $ leg, page_no = 5, 66
    "临开船，码头外的观景台上有人向这边拼命挥手。我趴到窗户上，认出是早上送我们下车的出租车师傅。"
    $ leg, page_no = 5, 67
    "他左手举着我那件从学校一路穿过来的米色外套，右手举着我们落在后座的自拍杆。"
    $ leg, page_no = 5, 68
    "高钳" "要不让他往上扔？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 69
    play sound "fx/notify.wav"
    "克劳德" "您的新消息。宁波的司机师傅请您提供一个收件地址，另外，他说他不会往船上扔一根一米八的铁棍，请叫那个穿橘色的别再比画了。"
    $ leg, page_no = 5, 70
    "我们四个挤在窗前给师傅鞠躬。船身一动，四颗脑袋齐齐磕在了玻璃上。"
    $ place = "东海  /  上层甲板"
    scene expression backdrop(18) as bg with dissolve
    play sound "fx/surf.wav"
    $ leg, page_no = 5, 71
    "离岸以后，风把头发吹得朝天竖，想说点话非得贴着人耳朵。我们找了块背风的地方，拿一个纸杯支起手机，试图完成答应我妈的合影。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 72
    "克劳德" "先确定一下，谁按快门？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 73
    "王禾" "你呀。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 74
    "克劳德" "照片发给谁？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 75
    "王禾" "我妈。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 76
    "克劳德" "请问早晨她拌了几碗面？"
    $ leg, page_no = 5, 77
    "五分钟以后，高钳向义乌代表队借了一部平板。我们打开克劳德的头像，古天于抱着平板站在中间。"
    $ leg, page_no = 5, 78
    "克劳德" "请把我举高一点。反光。王禾，把手拿开，你按住我鼻孔了。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 79
    "袁富贵" "你那个头像鼻孔就一个像素，谁能看得见？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 80
    "克劳德" "你今天左半边眉毛跟右半边不是一个颜色。要我给大家放大看看吗？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 81
    "袁富贵" "王禾，快把手拿开。捂坏人家怎么办。"
    $ leg, page_no = 5, 82
    play sound "fx/paper.wav"
    "定时器闪了三次。头一张，风把我的刘海吹进了古天于的嘴。第二张，小满刚好递了张纸出来，挡住高钳大半张脸。"
    $ leg, page_no = 5, 83
    "第三张照片里，我们四个都笑着看那张纸。克劳德在屏幕上捂着嘴，眉毛弯成了好看的两道弧。"
    $ leg, page_no = 5, 84
    "纸条上写着「你们后面那位先生也要拍吗」。"
    $ leg, page_no = 5, 85
    "背景里，义乌队的指导老师举着我们还给他的三块硬币，在风里等了足足七分钟，想问哪一块能用来开行李柜。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 86
    "王禾" "就这张吧。"
    $ leg, page_no = 5, 87
    "我转给我妈。她的语音过了一阵才到，断断续续，听得出她边走边说话。"
    $ leg, page_no = 5, 88
    "「好看。放大看看，你们那位外国同学脸怎么这么扁？」"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 89
    "克劳德" "阿姨，我平时还是有一定厚度的。二百一十一克呢。"
    $ leg, page_no = 5, 90
    "放下手机，身旁的高钳正沿着照片边缘用手指来回划。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 91
    "高钳" "这张能不能也发我一份？我给我表弟看看。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 92
    "王禾" "发了。记得跟他说，想站哪儿可以自己挑。"
    $ leg, page_no = 5, 93
    "我给他的照片加了个很窄的白边，在底下写上五个名字。想想又把小满加进去，写成六个。等我再抬头，身边只剩下六个纸杯。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 94
    "古天于" "王禾！快来！他们在底下开会，要取消咱们的展位！"
    $ place = "东海  /  二层多功能厅"
    scene expression backdrop(19) as bg with dissolve
    $ leg, page_no = 5, 95
    "多功能厅里，十几位参展学生围着一块投影幕布。幕布上有张表，左边是作品名，右边是主办方发来的审核意见。"
    $ leg, page_no = 5, 96
    "第一行，自动翻页乐谱架。意见，「请携带乐手。」"
    $ leg, page_no = 5, 97
    "第二行，可折叠观光长椅。意见，「请携带臀部。」"
    $ leg, page_no = 5, 98
    "第三行，移动书写平台小满。意见，「请说明与普通打印机的区别。如无区别，请转办公用品区，展位另计。」"
    $ leg, page_no = 5, 99
    "我看着前两行，确认了三遍这真是一份官方文件。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 100
    "古天于" "日文的原件发绫华了。第二条好像是要他们提供承重数据。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 101
    "高钳" "那第一条呢？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 102
    "古天于" "第一条就是请携带乐手。人家学音乐的已经把自己带来了。"
    $ leg, page_no = 5, 103
    "袁富贵把我拉到一旁，点开办公用品区的示意图。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 104
    "袁富贵" "这儿，一侧是卖塑封膜的，一侧是卖订书钉的。我问过了，我们夹中间勉强能站一个人。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 105
    "王禾" "站不下小满吗？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 106
    "袁富贵" "你站旁边替它拿纸，就得跟卖订书钉的合用一条腿。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 5, 107
    "克劳德" "距离回复截止还有四十六分钟。我建议录一段演示。最好有个不用它就办不成的事。"
    $ leg, page_no = 5, 108
    "大家看向我。我低头看看小满。它也在看我。"
    $ leg, page_no = 5, 109
    "足足有半分钟，我没有说出一个字。"
    $ place = "回忆  /  金智楼"
    scene expression backdrop(1) as bg with fade
    play sound "fx/bell.wav"
    $ leg, page_no = 5, 110
    "当初做它，是因为我每次在班里举手，总有人先替我把话说完。等全班笑够了，老师就忘了问我究竟想说什么。"
    $ leg, page_no = 5, 111
    "我想有一张纸能一直举着。不用很高，也不怕手酸。等他想起我来，上头的字还在。"
    $ leg, page_no = 5, 112
    "我在作品介绍那一栏里写的是「适用于复杂环境下的短距离信息传输」。八个月前，我特地请古天于把这句话念给我听，觉得特别像那么回事。"
    $ place = "东海  /  演示录像"
    scene expression backdrop(19) as bg with dissolve
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 113
    "王禾" "老古，帮我拍一下。你先坐那儿，假装自己是个一直说话的人。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 114
    "古天于" "这怎么装？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 115
    "高钳" "你给咱们讲讲你那套自动点名系统。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 116
    "古天于" "那套系统其实主要用在有固定座位的大课教室。当你们跟老师反映我在拿大家的脸做实验的时候，我特别想澄清一个误会……"
    $ leg, page_no = 5, 117
    "手机架好用了四分半。古天于丝毫没有受到影响。"
    $ leg, page_no = 5, 118
    "我在后排举了一次手。他背对着我，正拿红笔往白板上画座位表。我放下手，把一句话写给了小满。"
    $ leg, page_no = 5, 119
    "它绕过两只登机箱，在过道上停了停，让一位拎开水的阿姨先过。到了古天于腿边，它把纸举起来，安静地等着。"
    $ leg, page_no = 5, 120
    "古天于往左一步，小满也往左一步。他往右，小满也往右。"
    $ leg, page_no = 5, 121
    "古天于" "你看，我这个区域划分……怎么了？"
    $ leg, page_no = 5, 122
    "他接过那张纸。一屋子的同学都看见了背面那一行铅笔字。"
    $ leg, page_no = 5, 123
    "「古老师，我的座位让您画到窗户外面了。」"
    $ leg, page_no = 5, 124
    "古天于回头看了一眼白板。第三排最靠边的一把椅子，的确严严实实地坐在了空调外机上。"
    $ leg, page_no = 5, 125
    "他说了声「对不住」，擦掉那个小方格，给我在讲台边画了一张带靠背的沙发。"
    $ leg, page_no = 5, 126
    "他那句对不住说出来的时候，我居然有点鼻酸。手机录到我吸鼻子的声音，高钳问要不要剪掉。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 127
    "王禾" "留着吧。然后拍一下这里。"
    $ leg, page_no = 5, 128
    "小满的背面有个不太起眼的旋钮。我拧到第二格，刚才送出去的那句话就从屏幕上消失了。"
    $ leg, page_no = 5, 129
    "王禾" "我说完了。剩下的事交给他。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 130
    "古天于" "那我可真给你排讲台边了。上课就别想玩手机。"
    $ leg, page_no = 5, 131
    "视频传出去后，我们在多功能厅里坐了一会儿。除了等回复，还有个原因，刚才拎开水的阿姨正在问能不能再送一次。"
    $ leg, page_no = 5, 132
    "她和老伴买的是隔着过道的两个座。他们上船前在码头吵了一架，现在各占一个窗边，谁也不肯先过去。"
    $ leg, page_no = 5, 133
    "阿姨在纸上写下「老头，你的保温杯盖在我这边」。"
    $ leg, page_no = 5, 134
    "小满带着纸过去。不一会儿又带回来一张，笔迹很重，纸都划破了一点。"
    $ leg, page_no = 5, 135
    "「晓得。拧紧了，小心烫。」"
    $ leg, page_no = 5, 136
    "阿姨看了，慢慢把盖子拧了两圈。她把那张纸仔细叠好，放进了衣服口袋。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 137
    "袁富贵" "这段可比咱们自己编的好多了。拍着没有？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 138
    "王禾" "没有。她写给她家老头看的。"
    $ leg, page_no = 5, 139
    "我把小满抱回来的时候，主办方的回信到了。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 5, 140
    "绫华" "他们说看明白了，展位照旧。还有一件事，自动翻页的同学是不是跟你们在一起？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 141
    "王禾" "在。他刚刚跟我们借了一根橡皮筋。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 5, 142
    "绫华" "麻烦提醒他，演示视频的最后有人在说话，他可能没听见。"
    $ leg, page_no = 5, 143
    "我把声音调大。视频里，古天于正往沙发上画靠垫。远处传来清清楚楚的一句「老师，您坐的那个是我的琴」。"
    $ place = "东海  /  驾驶舱参观时间"
    scene expression backdrop(5) as bg with dissolve
    $ leg, page_no = 5, 144
    "晚饭前，广播通知我们去参加船上的体验活动。高钳第一个到，打理好头发，卷起袖子，问我有没有多余的皮带。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 5, 145
    "王禾" "哪用得上皮带？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 146
    "高钳" "我看船长帽子上有一圈金的。等下借他的帽子拍照，我也想配一圈。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 5, 147
    "袁富贵" "要金的是吧？我这儿有。"
    $ leg, page_no = 5, 148
    "他摘下自己脖子上那根链子，比了比高钳的腰，又默默戴了回去。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 149
    "高钳" "船长说这段能体验掌舵。看见没，跟我寝室那个方向盘一模一样。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 5, 150
    "古天于" "你那个是打赛车游戏的。上周你把公交车开上了教堂。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 151
    "高钳" "那局是去结婚的。"
    $ leg, page_no = 5, 152
    "高钳讲起船来，跟平时判若两人。他记得第一条上过的木船有几张板凳，记得父亲教他认浪的时候，口袋里装着什么味的糖。"
    $ leg, page_no = 5, 153
    "高钳" "我爸带游客出去看岛，碰上没见过海的，就把船开得特别平。回来还问人家想不想再坐一趟。"
    $ leg, page_no = 5, 154
    "高钳" "等游客走完，他就让我坐前面。他一拐，浪头飞起来，我就能舔到盐。六岁以前我一直觉得海苔是这么长出来的。"
    $ leg, page_no = 5, 155
    "他把手搭了上去。船长在旁边看表，提醒他体验时间快到了。"
    $ leg, page_no = 5, 156
    "高钳" "哎，老王，你把镜头打开。给你们看看我在游戏里练了几百遍的那个弯。"
    $ leg, page_no = 5, 157
    "刚才还在说带游客要开得平稳的人，一听见有人要拍他，就连自己的姓都快忘了。"
label fork5:
    $ gate = 5
    $ persistent.unlocked.add(gate)
    menu:
        "把操船交回船长":
            $ persistent.picked.add((gate,0))
            jump good5
        "让高钳展示游戏里的极限转弯":
            $ persistent.picked.add((gate,1))
            jump bad5
label bad5:
    $ ending_id = 5
    play badtheme "fx/seeyouagain.wav" loop
    scene expression backdrop(33) as bg with dissolve
    $ leg, page_no = 17, 1
    $ save_name = progress_name(leg)
    "我点了录像。高钳在镜头里冲我挤眉弄眼，问拍到没。我说拍到了，等我把你跟前面那片海一起框进去。"
    $ leg, page_no = 17, 2
    "隔着手机看，那条压在海面上的白线跟他寝室的游戏画面真像。我甚至还等着屏幕上跳出来个倒计时。"
    $ leg, page_no = 17, 3
    "船长催我们结束体验。高钳说就一下，我也跟着替他求情。现在想来，那几秒钟里，我们俩都忘了楼下那间坐满人的多功能厅。"
    $ leg, page_no = 17, 4
    "镜头里，船长向前迈了一步。高钳猛地转动了手里的舵。"
    $ leg, page_no = 17, 5
    "旅行箱从一侧滑到了另一侧，重重砸在门上。我的肩膀撞上玻璃，眼前的天和海转过一个我从来没见过的角度。"
    $ leg, page_no = 17, 6
    "船一度稳了下来。有人在广播里叫大家别慌，话说到一半，灯灭了。等应急灯亮起来，刚刚滚到门边的箱子，又慢慢滑了回来。"
    $ leg, page_no = 17, 7
    "这一次，倾斜一直没有停。"
    $ leg, page_no = 17, 8
    "后来的调查报告里，那一段只有很短的几行字。参观期间操作失误，船身倾覆，最终沉没。"
    $ leg, page_no = 17, 9
    "搜救船捞起了一些漂浮的行李。一只贴着参展标签的小箱子被送回我们学校，锁扣还挂在上面。"
    $ leg, page_no = 17, 10
    "箱子外侧贴着我出发前写的托运单。「到达后请轻放。里面的东西，花了我们好长时间。」"
label finish5:
    $ persistent.found.add(endings[5])
    $ renpy.save_persistent()
    call screen finale(5)
    stop badtheme fadeout 0.0
    return
label good5:
    $ gate = 6
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 1
    $ save_name = progress_name(leg)
    "高钳" "交就交。你按录像了没？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 2
    "王禾" "按了。最后一段，你把手背到身后，退了一步，特别像个来视察的领导。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 3
    "高钳" "发给我爸。他就想看我老老实实的样子。"
    $ place = "东海  /  甲板夜餐"
    scene expression backdrop(40) as bg with dissolve
    play sound "fx/surf.wav"
    $ leg, page_no = 6, 4
    "海上过夜让我最不习惯的一件事，是看不到路灯。"
    $ leg, page_no = 6, 5
    "家里那条巷子有盏黄灯，总慢半拍。人走过去了它才亮，照着空荡荡的水泥地，像在等一个迟到的影子。"
    $ leg, page_no = 6, 6
    "现在窗外一团黑。船走了好几个钟头，我在玻璃里还能看见自己的脸，眉梢粘着一点白色的东西。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 7
    "克劳德" "别抠了。芝麻馅从右边漏出来的时候，你拿左手去接。左手有汤圆皮，你又拿它去理头发。我全看见了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 8
    "王禾" "没人跟你说过吗，看着别人出糗的时候，你可以早点提醒他。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 9
    "克劳德" "有。可是我刚刚正忙着做一件特别无聊的事。"
    $ leg, page_no = 6, 10
    "屏幕上弹出一张图。第一眼我以为是张乐谱，仔细一看，横轴是时间，纵轴是我说话的音量。"
    $ leg, page_no = 6, 11
    "从满满一页细小的锯齿里，她挑了三个尖出来。第一个是我跟我妈说慢走，第二个是喊高钳松手，第三个最高。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 12
    "王禾" "这个我喊什么了？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 13
    "克劳德" "你说「给她也留一个」。他们分花生酥的时候。"
    $ leg, page_no = 6, 14
    "我的脸一下子比玻璃里红了一个色号。那一盒给早苗的花生酥还没拆，我另外从包里掏了自己的一袋。分到最后，想都没想就把手伸了出去。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 15
    "王禾" "我忘了你不能吃了。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 16
    "克劳德" "我知道。所以我想弄清楚，你是几时开始忘的。"
    $ leg, page_no = 6, 17
    "她把图收走，桌面重新露出来。我把那一小块酥糖靠在手机支架上。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 18
    "王禾" "等我回学校，你想不想试试？我们实验室有人做味觉传感器，我去蹭一蹭。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 19
    "克劳德" "他们那台测什么的？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 20
    "王禾" "主要测鱼新不新鲜。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 21
    "克劳德" "……好。我盼着早日能尝出你家糖是哪天捞上来的。"
    $ leg, page_no = 6, 22
    "对面上铺忽然传来一声巨响。高钳左脚那只拖鞋直直掉进他自己带的锅里。袁富贵睡眼惺忪地坐起来，举着筷子问是不是开饭了。"
    $ leg, page_no = 6, 23
    "那晚我们又把汤圆拿出来分了一轮。最后一个大家都要让给我，我给它起了个名字叫「明早」，扣在了锅底。"
    $ place = "太平洋  /  周四午后 / 服务台"
    scene expression backdrop(41) as bg with dissolve
    $ leg, page_no = 6, 24
    "高钳敲了半天门，我才从铺上爬起来。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 25
    "高钳" "老王，赶紧的，古天于找你。别磨蹭，脸不用洗。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 26
    "王禾" "出什么事了？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 27
    "高钳" "有人在找你的美国朋友。我说你认识的美国人里有一个是总统，他们把我请出来了。"
    $ leg, page_no = 6, 28
    "我端着还没来得及喝的水，一路小跑赶去服务台。袁富贵坐在一张折叠椅上，胸前挂着十二张参展证，仿佛在批发自己。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 6, 29
    "袁富贵" "他们问谁是联系人。我昨天替咱们队、义乌队还有那个弹琴的留了电话。你先帮我找找哪张是我自己。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 30
    "克劳德" "前方有日本海上保安厅的巡逻船。有人举报我们运送了一名被装进箱子里的美国女子。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 6, 31
    "袁富贵" "谁填的货物申报？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 6, 32
    "古天于" "我看看。「克劳德，女，净重二百一十一克，怕摔」。王禾？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 33
    "王禾" "有一栏问我跟物品的关系。我写的朋友。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 6, 34
    "古天于" "这好像是展方的出场介绍表，谁把它和箱子的清单订在一块儿了？"
    $ leg, page_no = 6, 35
    "柜台后面，负责整理材料的同学举起手里那把超大号订书机，脸上写满了后悔。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 36
    "克劳德" "看起来我跟办公用品区终究有场缘分。"
    $ leg, page_no = 6, 37
    "我把手机递过去。工作人员点亮了屏幕，一张外国姑娘的脸出现在面前，嘴里含着半块酥糖，眼泪汪汪。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 38
    "王禾" "你怎么这会儿想起换头像？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 6, 39
    "克劳德" "我在练习品尝。你们家这个，含多久才算吃完一口？"
    $ leg, page_no = 6, 40
    "工作人员看看大屏幕上的寻人说明，又看看我，用十分谨慎的语气问那位姑娘现在能不能自由活动。"
    $ leg, page_no = 6, 41
    "克劳德" "能。托这位先生的福，除了上厕所，我走到哪儿他都跟着。偶尔上厕所也跟。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 6, 42
    "古天于" "王禾，你先把水放下。杯子都让你捏成心形了。"
    $ leg, page_no = 6, 43
    "窗外有条白色的船逐渐靠近。高钳往旁边退了一步，伸手抓住我的胳膊。我想起他以前那些说得眉飞色舞的经历，忽然发现他的手心全是汗。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 44
    "高钳" "刚才他们拿着照片来问的时候，我真有点怕。脑子里还在想，完了，完了，这回要被我爸领回去了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 6, 45
    "王禾" "可我们这回买了票啊。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 46
    "高钳" "我知道。脚还想往外走。"
    $ leg, page_no = 6, 47
    "工作人员问我们能不能留下来，帮着把这件事解释清楚。高钳听见走廊上的动静，猛地转过脸去。"
label fork6:
    $ gate = 6
    $ persistent.unlocked.add(gate)
    menu:
        "配合检查，展示手机里的克劳德":
            $ persistent.picked.add((gate,0))
            jump good6
        "慌忙催船长掉头逃走":
            $ persistent.picked.add((gate,1))
            jump bad6
label bad6:
    $ ending_id = 6
    scene expression backdrop(34) as bg with dissolve
    $ leg, page_no = 18, 1
    $ save_name = progress_name(leg)
    "我扶着高钳往外走，撞上赶来的船长。那句「快掉头」喊得太响，旁边一位老先生以为船要出事，伸手抱住了救生圈。"
    $ leg, page_no = 18, 2
    "我们转到接驳船后还在催人快走，巡逻船一路追来。没走多远，我们就被拦下了。"
    $ leg, page_no = 18, 3
    "进了问询室，翻译把当时的录音放给我们听。那头的人说，请留在原地，我们已经找到会说中文的同事了。"
    $ leg, page_no = 18, 4
    "我听了三遍才听全。每到「原地」两个字，我自己的喊声就盖了上去。"
    $ leg, page_no = 18, 5
    "我问能不能重新解释一遍。翻译把一张椅子拉到我面前，说可以，你们船上的行李得先让同学来领。"
    $ leg, page_no = 18, 6
    "克劳德终于有机会当着所有人的面，从手机屏幕这头走到那头，把事情解释清楚。她表演到第三次，连翻译也看懂了。"
    $ leg, page_no = 18, 7
    "关于我们为什么要逃，我和高钳各写了两页。等到调查结束，东京站的交流展已经撤场。"
    $ leg, page_no = 18, 8
    "我们最终被遣返回国。回宁波的船上，四个人盯着一口空锅发呆。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 18, 9
    "克劳德" "入境失败。唯一成功出境的是你母亲的汤圆。它们已被全员吃完。"
    $ leg, page_no = 18, 10
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "我打电话请绫华去唱片店，把我的歉意带到。她说好，过了一会儿又问，王禾，你以后遇到事，能不能先停下来听别人把话讲完？"
label finish6:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[6])
    $ renpy.save_persistent()
    call screen finale(6)
    stop badtheme fadeout 0.0
    return
label good6:
    $ gate = 7
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 7, 1
    $ save_name = progress_name(leg)
    "王禾" "麻烦您给我们一会儿。我朋友有点紧张。还有一个朋友，她自己能说。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 7, 2
    "克劳德" "您好，我就是那名美国女子。请转告填表人，下次把手机壳摘了再称。"
    $ leg, page_no = 7, 3
    "她先报了自己的软件版本，展示了授权书，又应要求把头像换成了一只转动的砂糖橘。"
    $ leg, page_no = 7, 4
    "现场翻译显然是头一回接这样的活儿，试了好几种称呼，最后恭恭敬敬地叫了一声「橘子女士」。"
    $ leg, page_no = 7, 5
    "克劳德" "橘子女士在。还有个地方得改。那张纸上写我由王禾所有，我只同意借用他的手机，没签过卖身契。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 7, 6
    "王禾" "那改成什么？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 7, 7
    "克劳德" "同行。你把我和高钳他们填在一起吧。"
    $ leg, page_no = 7, 8
    "我低下头去改表。一旁的高钳松开了我的胳膊，把压住纸角的手指挪开一点，让我在他名字后面又添了三个字。"
    $ leg, page_no = 7, 9
    "等一切结束，天都快黑了。船一摇，袁富贵身上那堆证件就叮叮当当响。走回房间的路上，他忽然停了下来。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 10
    "袁富贵" "找着了。我自己的在屁股底下，坐了三个钟头。现在上面这个钢印，是我裤子那颗扣子。"
    $ place = "东京湾外  /  星期五 / 舷窗"
    scene expression backdrop(17) as bg with dissolve
    $ leg, page_no = 7, 11
    "海又变了颜色。沿岸一排橘红色的吊机从雾里冒出来，远看像一群低头在浅滩找鱼的鸟。"
    $ leg, page_no = 7, 12
    "我睁开眼，发现手机枕在手心里，屏幕上有一条凌晨两点十分的短信。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 7, 13
    "高市早苗" "明天我到得可能早一点。你别赶。你要是找不到路，看见车站前面那家可丽饼店，就给我打电话。"
    $ leg, page_no = 7, 14
    "下面是一张照片。一个盛着花生的小碟子，一杯黑咖啡，边上摊着五六张密密麻麻的纸。左下角还有她搁在桌角的一枚鼓槌。"
    $ leg, page_no = 7, 15
    "我从绿笔袋里摸出三年前那支笔，在早餐单上练习写她的名字。船身轻轻一晃，那枚给我咬裂过的笔帽从笔尾滑下来，哒地一声，掉进了舱壁与地板的缝里。"
    $ leg, page_no = 7, 16
    "高钳拿着手电筒，趴在地上陪我找了十分钟。最后他拍了拍我的肩。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 17
    "高钳" "想开点。往后你每次想它，就看看海。它一天跑的地方可比咱们多。"
    $ leg, page_no = 7, 18
    "我写了七八个版本的回信，问候、天气、工作、再加一段对可丽饼的理解。发出去的是「好」。"
    $ leg, page_no = 7, 19
    "三分钟后，早苗回了个「嗯」。"
    $ leg, page_no = 7, 20
    "我把脑袋抵在舷窗上，热意从耳朵一直走到脸颊。高钳过来敲了敲玻璃，又把手背贴在我额头上。"
    $ leg, page_no = 7, 21
    "高钳" "不烫呀。那你怎么乐成这样？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 7, 22
    "王禾" "她回我了。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 23
    "高钳" "我看看。……就一个字？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 7, 24
    "王禾" "她要是忙，完全可以不回。她特地拿起手机，找到我，回了我一个字。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 25
    "高钳" "有道理。我妈天天给我发六十秒语音，我以后也给她回一个。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 7, 26
    "古天于" "这就是你跟王禾的区别。同一句话，他听出人家惦记他，你听出自己能省五十九秒。"
    $ leg, page_no = 7, 27
    play sound "fx/notify.wav"
    "靠岸那天，我还收到一条更短的消息。只有一个叉。"
    $ leg, page_no = 7, 28
    "发件人是绫华。等我把所有聊天记录翻了一遍，她又补了一张图。图上用红笔划掉了我们预订的那家旅馆。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 7, 29
    "绫华" "那家上个月改成了宠物酒店。袁富贵，你订的时候没看见「大型犬限重」吗？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 30
    "袁富贵" "我看见了！我还特意给他们回了，最大的那个只有六十公斤！"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 7, 31
    "古天于" "谢谢。最大的那个正在考虑今晚睡你箱子里。"
    $ place = "东京湾  /  袁家的直升机"
    scene expression backdrop(6) as bg with dissolve
    play sound "fx/rotor.wav"
    $ leg, page_no = 7, 32
    "过完手续，参展的大箱子被送上货车。小满卸掉底座，坐在我的背包里，露出半个脑袋。我们在接驳点等了一小时，连车的影子都没看见。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 33
    "袁富贵" "接驳车堵路上了。我爸说用家里小的那架凑合一下。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 7, 34
    "古天于" "你们家大的那架干吗用？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 35
    "袁富贵" "接小的那架的司机。"
    $ leg, page_no = 7, 36
    "起初我以为他在开玩笑。十几分钟以后，有位穿白衬衫的先生来领我们去办登机登记，高钳嘴里那颗薄荷糖咔嚓一声裂成了两半。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 37
    "高钳" "真有大的？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 38
    "袁富贵" "真有。小的这架刚好今天做完展览飞行，得回城里。大的那架还在重庆，跟我爸一块儿接送客户。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 7, 39
    "王禾" "你家以前跟我们说是做调料的。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 40
    "袁富贵" "是啊。我们厂门口那条路，每天早上刮风，全街的人都要打喷嚏。有次中学开运动会，百米决赛让我们家弄出四个抢跑。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 7, 41
    "古天于" "八百米呢？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 42
    "袁富贵" "那个得看他们第几圈跑到下风口。"
    $ leg, page_no = 7, 43
    "机舱里一人一副耳机。高钳戴好以后第一件事，是很小声地说了一句「袁富贵这个狗大户」。"
    $ leg, page_no = 7, 44
    "袁富贵" "听得见。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 45
    "高钳" "我知道，试一下通话质量。"
    $ leg, page_no = 7, 46
    "飞机离开地面的时候，我下意识去抓扶手，抓到了古天于的手。他倒没笑我，还使劲攥了一下。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 7, 47
    "古天于" "我现在要跟你说我有点恐高，你能不能替我保密？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 7, 48
    "王禾" "嗯。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 49
    "高钳" "我也替你保密。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 7, 50
    "袁富贵" "我们家司机也替你保密。"
    $ leg, page_no = 7, 51
    "机头那边传来一声很轻的「嗯」。"
    $ leg, page_no = 7, 52
    "楼房从窗户底下往后退。船在海面留下的白痕，一条一条，像拿粉笔头在蓝桌面上试写。远处的塔还没指甲盖高。"
    $ leg, page_no = 7, 53
    "我忽然觉得自己来了很远的地方。明明上次是一个人来的，这次光一个背包里就装着半个寝室的东西，我却紧张得多。"
    $ leg, page_no = 7, 54
    "古天于拍拍我，指了指另一边。"
    $ leg, page_no = 7, 55
    "高钳掏出一只巴掌大的篮球，袁富贵打开手机搜「科比直升机地狱笑话」。天边恰好闪了一下。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 56
    "高钳" "我先来一个。你们知道科比这时候最不想听见……"
    $ leg, page_no = 7, 57
    "飞行员回过头。他的耳机还连着我们这一排。"
label fork7:
    $ gate = 7
    $ persistent.unlocked.add(gate)
    menu:
        "没收篮球，让大家安静坐好":
            $ persistent.picked.add((gate,0))
            jump good7
        "任他们接着玩科比的梗":
            $ persistent.picked.add((gate,1))
            jump bad7
label bad7:
    $ ending_id = 7
    play badtheme "fx/seeyouagain.wav" loop
    scene expression backdrop(35) as bg with dissolve
    $ leg, page_no = 19, 1
    $ save_name = progress_name(leg)
    "我看了眼飞行员，想说算了，又觉得一开口他们准要说我扫兴。"
    $ leg, page_no = 19, 2
    "第一个梗没人笑。第二个讲到一半，飞行员让大家安静一会儿，他要听地面回话。"
    $ leg, page_no = 19, 3
    "篮球滚到了我脚边。我弯腰按住它。耳机里断断续续传来几个字，湾口，雷雨，返航。"
    $ leg, page_no = 19, 4
    "袁富贵朝我伸手。我犹豫了一下，又把球递了回去。只要他们还在笑，我就能假装刚才听错了。"
    $ leg, page_no = 19, 5
    "第三个梗刚出口，天上轰隆一声，像是上苍终于听懂了。连高钳都没接话。"
    $ leg, page_no = 19, 6
    "晴空骤然翻黑，一道光把机舱里每个人的脸照得雪亮。窗外的高楼扭到一旁，整座城市消失在了雨里。"
    $ leg, page_no = 19, 7
    "直升机在突如其来的风暴中坠毁。飞行结束的时间，比通知上预计的抵达时间早了九分钟。"
label finish7:
    $ persistent.found.add(endings[7])
    $ renpy.save_persistent()
    call screen finale(7)
    stop badtheme fadeout 0.0
    return
label good7:
    $ gate = 8
    $ leg, page_no = 8, 1
    $ save_name = progress_name(leg)
    "我伸手把球接了过来。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 8, 2
    "王禾" "能不能安静一会儿？老古害……我害怕。"
    $ leg, page_no = 8, 3
    "高钳往我这边看了一眼，按灭了袁富贵手里的屏幕。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 8, 4
    "高钳" "行。给你看个好的。"
    $ leg, page_no = 8, 5
    "他从钱包里抽出一张塑封过的小照片。小时候的高钳站在一条船上，身上套着游泳圈，脚上穿着跟今天一模一样的黑拖鞋。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 8, 6
    "王禾" "你这双鞋穿了多少年？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 8, 7
    "高钳" "那是我爸的。我小时候怕水，他就把鞋留在船上，说我只要踩在这两只鞋上，他肯定得回来接我，不然回家路上踩到玻璃怎么办？"
    $ leg, page_no = 8, 8
    "高钳" "你现在要怕就踩我鞋。等下了飞机记得还，我今晚可不想光脚逛东京。"
    $ leg, page_no = 8, 9
    "我把脚往他旁边挪了两寸。古天于也挪了两寸。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 8, 10
    "袁富贵" "一人一只。那我呢？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 8, 11
    "高钳" "你把眼一闭，想想这一趟要多少油钱。回过神来咱们就着陆了。"
    $ leg, page_no = 8, 12
    "着陆前没多久，风把一片云推过来，正好挡住了夕阳。等我们走出停机坪，雨点落在那两只被踩得乌漆嘛黑的拖鞋上。"
    $ leg, page_no = 8, 13
    "我问高钳刚才是不是生气了。他蹲下来把鞋一冲，朝我摆摆手。"
    $ leg, page_no = 8, 14
    "高钳" "你一说害怕，我就想起以前我拿你开玩笑的时候，你在底下笑的那个样子。我小时候在船上也那样笑。"
    $ leg, page_no = 8, 15
    "高钳" "下回不想听，你就说。怕不怕都能说。"
    $ place = "第三章  /  新宿 / 歌舞伎町一番街"
    scene expression backdrop(7) as bg with fade
    play sound "fx/rain.wav"
    $ leg, page_no = 8, 16
    "雨把整条街泡成了一碗彩色的汤。"
    $ leg, page_no = 8, 17
    "高钳在便利店门口的伞架前挑了两分钟，问人家哪把最便宜。店员朝他鞠了个躬，委婉地表示，这得看他愿意出多少钱说服失主。"
    $ leg, page_no = 8, 18
    "古天于买了两把新的。我们两两一组，按身高重新分配。结果我跟袁富贵走了一小段，耳朵就湿了一边。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 8, 19
    "王禾" "你是不是一直往右歪？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 8, 20
    "袁富贵" "不好意思。你看右边那个姑娘，穿白衣服那个，站在那儿一直冲我笑。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 8, 21
    "王禾" "那是等身立牌。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 8, 22
    "袁富贵" "我知道。笑起来像我高中时候的同桌。她那时候也这么站在后门等我下课。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 8, 23
    "王禾" "接着呢？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 8, 24
    "袁富贵" "接着我就去把她的数学作业还了。好好一个学习委员，天天得在老师前头收我的烂摊子。她现在在东京工作。"
    $ leg, page_no = 8, 25
    "雨点顺着伞骨落下来。他整整走过了五个门面，才把伞重新扶正。"
    $ leg, page_no = 8, 26
    "绫华发来定位，在「猫的报恩」等我们取展品。照片上是块窄长的木招牌，画了一只举着左爪的白猫。"
    $ leg, page_no = 8, 27
    "商店街里一样的猫差不多有三百只。我们找到第九只，终于看见那四个字。招牌下边贴了张纸，写着「初次到店，体验价」。"
    $ leg, page_no = 8, 28
    "袁富贵" "人家办个机器人交流展，还得收两千日元入场费？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 8, 29
    "古天于" "有个小字，说含一杯。估计是场地费吧。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 8, 30
    "高钳" "主办方呢？我给他们看一下我的证。"
    $ leg, page_no = 8, 31
    "我伸手把门推开。八位穿西装的男公关齐刷刷鞠躬，高钳也条件反射地回了个九十度的大礼。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 8, 32
    "袁富贵" "打扰了，我们找一只会招手的猫。"
    $ leg, page_no = 8, 33
    "门边一位系银领带的先生微微一笑。"
    $ leg, page_no = 8, 34
    "「头一次来吧？我们这里会招手的都在门口。」"
    $ leg, page_no = 8, 35
    "顺着他指的方向，八只手齐刷刷抬了起来。"
    $ leg, page_no = 8, 36
    "高钳笑得最厉害。他刚咧开嘴，一块热毛巾就稳稳落进他手里。紧接着有人替他擦掉肩膀上的水，还有人蹲下来，小心翼翼地在他脚边铺了一条干浴巾。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 8, 37
    "高钳" "不是，诶，兄弟，真不用擦。我这个鞋自己排水。"
    $ leg, page_no = 8, 38
    "我想退出去，身后一位棕头发的男生已经替我拉开了椅子。他普通话说得比我还标准。"
    $ leg, page_no = 8, 39
    "「赶路辛苦了，坐会儿吧。今天有什么不开心的，待会儿我替你骂。」"
    $ leg, page_no = 8, 40
    "我鬼使神差地坐了半秒钟。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 8, 41
    "王禾" "你们这儿，是不是也有人专门来听人讲话？"
    $ leg, page_no = 8, 42
    "「来的人里十个有八个要讲话。还有一个喜欢坐角落削苹果，上个礼拜给大家一人削了个兔子。」"
    $ leg, page_no = 8, 43
    "王禾" "剩下一个呢？"
    $ leg, page_no = 8, 44
    "「剩下一个走错门了。你朋友在看门上的楼层图。」"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 8, 45
    "古天于" "看定位。地下二层。咱们在二楼。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 8, 46
    "高钳" "就差一根负号，气氛差这么多。"
    $ leg, page_no = 8, 47
    "银领带先生倒也没生气。他把收费单翻到背面，给我们画了一张路线图，特地在两段楼梯边上标了向下的大箭头。"
    $ leg, page_no = 8, 48
    "「下回听到电梯响，别急着下。我们跟楼下用的同一个名字，招牌也是同一个人画的。」"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 8, 49
    "袁富贵" "方便问一下，怎么能这么巧？"
    $ leg, page_no = 8, 50
    "「离婚以前是一家。现在她带猫，我带人。」"
    $ leg, page_no = 8, 51
    "临走，他把那块热毛巾送给了高钳。高钳愣了愣，跑回去问能不能跟他合个影。"
    $ leg, page_no = 8, 52
    "银领带先生欣然答应。当晚他发朋友圈，配图是高钳、大浴巾和那双黑拖鞋。底下一行字，翻成中文是「今天的客人彬彬有礼，穿着十分环保」。"
    $ place = "歌舞伎町  /  户外楼梯"
    scene expression backdrop(7) as bg with dissolve
    $ leg, page_no = 8, 53
    "下到一楼，古天于和高钳先去隔壁便利店换零钱。袁富贵留在门口，跟刚才那位棕头发的男生打听附近有没有卖花的地方。"
    $ leg, page_no = 8, 54
    "我撑开伞，手机响了一下。是早苗的语音。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 8, 55
    "高市早苗" "喂，王禾。刚刚从电视上听说东京下雨了。我本来想很自然地问你带没带伞，想起来我自己就在东京，也没带。"
    $ leg, page_no = 8, 56
    "后面传来几下短促的笑声。她好像边走边躲，最后一声被檐下的流水盖了过去。"
    $ leg, page_no = 8, 57
    "高市早苗" "我等一下要进去见几个人。如果你愿意，告诉我一件你今天特别想讲给别人听的事。等我出来的时候就有的听了。"
    $ leg, page_no = 8, 58
    "我按下录音，想告诉她我们刚才去了什么地方。开口却变成了「今天一切顺利，请放心」。"
    $ leg, page_no = 8, 59
    "听上去像旅行团领队给家长报平安。"
    $ leg, page_no = 8, 60
    "我删掉，重录。第二遍没能说完，有位穿浅色大衣的女人凑到了伞下，把一张带香味的卡片送到我眼前。"
    $ leg, page_no = 8, 61
    "她问我是不是一个人来的，想不想去附近的成人会所。头一次来可以打折，不用跟朋友说，一小时就能回来。"
    $ leg, page_no = 8, 62
    "我说有人在等。她哦了一声，把卡片往我掌心一搁。"
    $ leg, page_no = 8, 63
    "「年轻人，难得出来玩，有没有一次，是别人等你？」"
    $ leg, page_no = 8, 64
    "我竟然真的顺着她的话想了下去。"
    $ leg, page_no = 8, 65
    "我在群里等古天于下课，在寝室等高钳摘掉耳机，隔着几千里路等一句回信。刚到东京，连一家店的门都找不对。"
    $ leg, page_no = 8, 66
    "要是今天有一小时，不用猜别人想什么，也不用想我待会儿开口会不会闹笑话呢？"
    $ leg, page_no = 8, 67
    "手机上绫华的头像跳了两下。她问我吃不吃辣，附近的拉面店九点就关，她可以先替我点。"
label fork8:
    $ gate = 8
    $ persistent.unlocked.add(gate)
    menu:
        "谢绝，去地下二层找绫华":
            $ persistent.picked.add((gate,0))
            jump good8
        "跟她走，把见面的事推到明天":
            $ persistent.picked.add((gate,1))
            jump bad8
label bad8:
    $ ending_id = 8
    scene expression backdrop(36) as bg with dissolve
    $ leg, page_no = 20, 1
    $ save_name = progress_name(leg)
    "我回了句「马上到」，关掉了手机提示。"
    $ leg, page_no = 20, 2
    "我原先只打算跟她进店喝一杯。第一杯还没喝完，绫华就发来一张照片，面馆墙上的钟，八点二十。"
    $ leg, page_no = 20, 3
    "我把「今天不去了」打好，觉得扫兴，删了。九点，我又打了一回。这一次是怕她问我，既然八点就知道来不了，为什么要让她等？"
    $ leg, page_no = 20, 4
    "到了十点，我连看一眼时间都觉得心虚。有人问我还想不想换个地方，我竟然松了口气。至少这个问题只用答一个字。"
    $ leg, page_no = 20, 5
    "那晚，我和一位成年陌生人发生了关系。后来我记得最清楚的，却是旅馆洗手台上摆着的那套牙刷。白色，塑料纸，拆了半天没拆开。"
    $ leg, page_no = 20, 6
    "我把手机重新打开时，屏幕上全是未接来电。最后一通来自东京的一个陌生号码。我没敢回。"
    $ leg, page_no = 20, 7
    "第二天，古天于告诉我，大家报了警。那通电话来自帮忙找我的人。"
    $ leg, page_no = 20, 8
    "我们没赶上展会。需要我在场的设备核验已经结束，小满连箱子都没能出。绫华把她替我垫付的那碗面钱从共同开支里划了出去。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 20, 9
    "绫华" "那天你说马上到，我就站在路口。你过了多久，想起来跟我说一声你不来了？"
    $ leg, page_no = 20, 10
    "我张了张嘴。她等了一会儿，把手里的伞收好，去赶自己的电车。"
    $ leg, page_no = 20, 11
    "回国以后，我每天都在群里看他们补交材料。小满的箱子搁在我床底下，谁也没来拿。睡前我把面馆那张照片点开，才发现桌对面那碗面上，还扣了个保温的盘子。"
    $ leg, page_no = 20, 12
    "几周后，我确诊了梅毒，开始接受治疗。坐在医院长椅上，我终于给那位陌生人发了消息，把这件事告诉了对方。"
    $ leg, page_no = 20, 13
    "聊天列表里，东京的那几个人已经很久没说话。我把没能发出去的那些借口删得干干净净，给绫华写了一封道歉信。"
    $ leg, page_no = 20, 14
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "最末尾那句「你能原谅我吗」，我想了想，也删掉了。她已经等过我整整一个晚上了。"
label finish8:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[8])
    $ renpy.save_persistent()
    call screen finale(8)
    stop badtheme fadeout 0.0
    return
label good8:
    $ gate = 9
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 9, 1
    $ save_name = progress_name(leg)
    "王禾" "不用了，谢谢。我有个特别想见的人。"
    $ leg, page_no = 9, 2
    "她把卡片收回去，转身向下一把伞走去。我把录音键按下去，讲了高钳拖鞋排水的事。讲到那条浴巾，我自己先笑岔了气。"
    $ leg, page_no = 9, 3
    "这回我没听回放，直接发了出去。又给绫华发了张自己站在楼梯前的照片。"
    $ leg, page_no = 9, 4
    "王禾" "微辣，加一个蛋。还有，我想请你看一眼，这个箭头是让人往下走吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 5
    "绫华" "是。你这张图还能看出另一个信息。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 9, 6
    "王禾" "什么？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 7
    "绫华" "你往左看。"
    $ leg, page_no = 9, 8
    "楼梯底下的姑娘一手举着手机，一手提着四盒外带拉面，仰头看我。红围巾松松搭在肩上，尾巴已经给风吹湿了。"
    $ leg, page_no = 9, 9
    "绫华" "拉我一把。站在这儿给你发消息太久，腿麻了。"
    $ leg, page_no = 9, 10
    "我三步并两步往下跑，接过她手里的袋子。她把空出来的那只手伸到我面前。"
    $ leg, page_no = 9, 11
    "绫华" "还有呢？"
    $ leg, page_no = 9, 12
    "我握住她的手。她借力往上跳了一级，正好跟我一般高。"
    $ leg, page_no = 9, 13
    "绫华" "这样就好。我刚才看见你又准备蹲下去，替我揉腿。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 9, 14
    "王禾" "我没……"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 15
    "绫华" "没有就好。台阶上这么多人看着，我怕明天有人找我，问昨晚是不是在这儿被求婚了。"
    $ place = "歌舞伎町  /  地下二层 / 排练场"
    scene expression backdrop(20) as bg with dissolve
    $ leg, page_no = 9, 16
    "地下二层是间能分租的小剧场。今天助演的乐队还在收拾乐谱，隔壁儿童剧团要排下周的戏，走廊上摆着一排纸壳做的树。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 17
    "绫华" "你们怎么一身香水味？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 9, 18
    "古天于" "问就是楼层运算出了点问题。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 19
    "绫华" "我给你们发了五张照片，还有电梯按钮的特写。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 9, 20
    "袁富贵" "这边信号不好，我就收到了一张猫。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 9, 21
    "高钳" "你收没收到那个花店地址？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 9, 22
    "袁富贵" "收到了。你吃你的面。"
    $ leg, page_no = 9, 23
    "他背过身去，偷偷用袖子擦干一张名片。绫华从袋子里捞出多要的半个蛋，把它放进我的碗里。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 24
    "绫华" "店主把招财猫寄来了。今天这边有他的朋友演出，我托人带过来的。你看，是这只吗？"
    $ leg, page_no = 9, 25
    "纸箱打开，一团皱巴巴的旧报纸底下，露出两只涂着红漆的耳朵。"
    $ leg, page_no = 9, 26
    "我三年前在猫肚子里留过个记号。拆开盖子，靠近螺丝孔的地方，果然有个用笔尖刻的小小的「禾」字。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 9, 27
    "王禾" "奇怪。这个点我当时刻歪了，怎么上面又多了一小撇？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 28
    "绫华" "我看看。……这哪里是撇。有人在你的禾苗上加了片叶子。"
    $ leg, page_no = 9, 29
    play sound "fx/notify.wav"
    "手机亮起来。早苗回了一串长长的笑声，接着又发了一句「那条毛巾以后能借我看看吗」。"
    $ leg, page_no = 9, 30
    "我把照片拍给她。等了一会儿，一条只有两秒的语音传过来。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 9, 31
    "高市早苗" "哎呀。被发现了。"
    $ leg, page_no = 9, 32
    "我贴着耳朵放了三遍。第三次，耳朵旁边多出一道不太友善的声音。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 9, 33
    "古天于" "王禾，你抱着人家那只猫笑了十分钟了。自己生的那个呢？"
    $ leg, page_no = 9, 34
    "我伸手去够背包。包是空的。"
    $ place = "排练场  /  侧台"
    scene expression backdrop(20) as bg with dissolve
    $ leg, page_no = 9, 35
    "走廊尽头传来一声尖叫。几个工作人员从门后探出头，一个穿灰色开衫的男人匆匆走来，比画着一个半尺高的东西。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 9, 36
    "绫华" "隔壁儿童剧团报警了。谁在他们更衣室门口放了个带摄像头的机器人？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 9, 37
    "袁富贵" "小满？！它跟着红蝴蝶结走了。你看，那张海报上的小演员也戴一个！"
    $ leg, page_no = 9, 38
    "我在两棵纸树的缝隙里看见一截熟悉的黄铜铭牌。小满停在那扇门外，两只前轮还在拼命地转。"
    $ leg, page_no = 9, 39
    "有人把门拉开一道缝，伸手就去抓它脑袋上那块蓝色的板子。那是我焊了三次才焊好的接口，磕一下就会松。"
    $ leg, page_no = 9, 40
    "我本能地往前冲了一步。一个工作人员伸出胳膊挡在面前，连说了好几句对不起。身后又有人喊了声我的名字。"
label fork9:
    $ gate = 9
    $ persistent.unlocked.add(gate)
    menu:
        "立刻关机，带负责人核查录像":
            $ persistent.picked.add((gate,0))
            jump good9
        "擅闯更衣室抢回机器，拒绝解释":
            $ persistent.picked.add((gate,1))
            jump bad9
label bad9:
    $ ending_id = 9
    scene expression backdrop(37) as bg with dissolve
    $ leg, page_no = 21, 1
    $ save_name = progress_name(leg)
    "我满脑子都是那几块板子。我推开拦着我的人，闯进了更衣室。"
    $ leg, page_no = 21, 2
    "身后传来重物倒下的声音。等我回过头，刚才一直说对不起的那个人已经摔倒在地，眼镜压在翻倒的衣架底下。"
    $ leg, page_no = 21, 3
    "警察赶来时，我还在跟人争论机器到底是谁的。绫华替我翻译了两次，第三次她停下来，说，王禾，他们在问你伤者是怎么摔的。"
    $ leg, page_no = 21, 4
    "警方对我的入境手续毫无疑问，却怀疑我借机器偷拍未成年人。调查后来澄清了关于摄像头的误会。那位工作人员受的伤，却没法跟着一起消失。"
    $ leg, page_no = 21, 5
    "在等候审理的几个月里，我写了七份事情经过。头六份都从小满丢了写起，每一份我都觉得自己委屈。"
    $ leg, page_no = 21, 6
    "第七回，我从工作人员那边看了一遍录像。一个人背对着衣架，双手摊开，在请我稍等。他身后两步远，就是我想找的负责人。"
    $ leg, page_no = 21, 7
    "我把写满六页的申辩折起来，第一次问律师，那个人现在能自己走路了吗？"
    $ leg, page_no = 21, 8
    "我最终因伤人入狱。寄给受伤者的道歉信收到一封回信，是家里人代笔的，说他还要养很久，剧团暂时找了别人接手。"
    $ leg, page_no = 21, 9
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "我在纸上写了一遍又一遍他的名字。那天在走廊里，他也向我说过。那时我只顾着告诉他，我的机器叫什么。"
label finish9:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[9])
    $ renpy.save_persistent()
    call screen finale(9)
    stop badtheme fadeout 0.0
    return
label good9:
    $ gate = 10
    $ leg, page_no = 10, 1
    $ save_name = progress_name(leg)
    "我停了下来，关掉小满的电源，把控制器放到地上，往后退了一步。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 2
    "王禾" "绫华，请你帮我说，我是这台机器的负责人。我等他们方便的时候再过去。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 10, 3
    "绫华" "好。你别走远，待会儿每句话都得你自己说。"
    $ leg, page_no = 10, 4
    "隔壁的孩子们先从另一头离开了。剧团负责人拿来两把椅子，我们面对着面，把从设备开机开始的记录查了一遍。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 5
    "古天于" "查清了。镜头盖一直没摘。它追的是海报底下那个充电插座。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 10, 6
    "克劳德" "我说过多少次了，给它吃饱再带出来。你饿的时候也到处找那家有红蝴蝶结的面包店。"
    $ leg, page_no = 10, 7
    "我试着把刚才发生的事重演了一遍。高钳端起拉面，把背包挪到身后，手肘恰好碰在了开关上。小满一醒来就发现自己只剩下很少的电。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 10, 8
    "袁富贵" "它怎么知道哪儿有插座？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 9
    "古天于" "我写的。只要我们去过的地方，它会记住上一次充电的位置。下午绫华拿备用底座在那儿试过一次。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 10, 10
    "绫华" "我试的时候这儿还没搭更衣室。对不起。我们没想到今天会给你们添这么大的麻烦。"
    $ leg, page_no = 10, 11
    "负责人把椅子往后挪了一点，在地上贴了一截纸胶带。他问，能不能让小满看见这样的线，就停下来？"
    $ leg, page_no = 10, 12
    "我原本想答，当然能。话到嘴边，看了看还盖着的镜头，又把它咽了回去。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 13
    "王禾" "今天做不到。明天我们会把它放在展台上，自己守着。等能做到的时候，我发段视频给您，好吗？"
    $ leg, page_no = 10, 14
    "他把剩下那卷胶带交给我，又去跟门口的警察说了几句话。"
    $ leg, page_no = 10, 15
    "收拾东西的时候，我发现右手发抖，连一块小小的搭扣都扣不上。绫华没替我扣，只在我边上蹲了下来。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 10, 16
    "绫华" "刚才有个人说你那机器长得像一只锅。我没翻译。现在想起来，得跟你说一声。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 17
    "王禾" "你也这么觉得？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 10, 18
    "绫华" "嗯。锅挺好的。能把水烧开，能给人做饭，冬天手冷了，还可以这样。"
    $ leg, page_no = 10, 19
    "她把两只手拢在我的手外面，呼了一口热气。那枚怎么也扣不上的搭扣，轻轻一按就合上了。"
    $ place = "隅田川边  /  次日上午 / 机器人展厅"
    scene expression backdrop(21) as bg with fade
    $ leg, page_no = 10, 20
    "星期六，上午九点十七分，小满拿到了它在东京的第一份工作。"
    $ leg, page_no = 10, 21
    "一位穿西装的客人听完我的介绍，指指展台另一端，问能不能让它给那边的女士递一张纸。女士正在跟人说话，没空理他。"
    $ leg, page_no = 10, 22
    "我说可以。他在纸上写了两句话，用手掌遮着，小心翼翼地塞了进去。"
    $ leg, page_no = 10, 23
    "小满沿着我们用纸胶带围出来的小路走到另一头，举起手里的纸。那位女士看完，一拍脑门，把手里的东西还给了他。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 10, 24
    "袁富贵" "她还的什么？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 25
    "古天于" "假发。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 10, 26
    "高钳" "啊？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 27
    "古天于" "他们是隔壁做理发机器人的。刚才借他半边头发做演示。"
    $ leg, page_no = 10, 28
    "用掉第一卷纸的时候，主办方宣布，入围金奖的作品要在下午四点参加加试。我正往小满肚子里装新纸，手一滑，纸卷一路滚到了展台下面。"
    $ leg, page_no = 10, 29
    "下午四点。"
    $ leg, page_no = 10, 30
    "我撅着屁股捡纸卷，听见桌布另一头有人轻声问，王先生，你有没有别针？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 31
    "王禾" "有。你等一下。"
    $ leg, page_no = 10, 32
    "我从桌子底下钻出来。一个穿淡紫色蕾丝长裙的男人躲在布景后面。看见我们，他把手里的小包挡在了脸上。包很小，他只挡住了鼻子。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 33
    "赖清德" "拜托，别拍。我从金门带来参展的裙子，模特没到，我自己试了试……其实我也蛮喜欢的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 34
    "王禾" "这里有帘子。我替您看门。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 35
    "赖清德" "谢谢。我叫赖清德。你是王先生吧？早苗说你会来。我原想等你来了，再决定要不要答应她义父。"
    $ leg, page_no = 10, 36
    "这就是特朗普给早苗挑的相亲对象，金门来的布商。我在路上偷偷演练过跟他握手，怕手劲小了，显得我怯场。"
    $ leg, page_no = 10, 37
    "现在他捏着裙角，我捏着别针。我们俩谁也腾不出手。"
    $ leg, page_no = 10, 38
    "我的手还抓着纸卷的另一头。他在帘子里转了个身，整个人连着我一起被纸缠了两圈。"
    $ leg, page_no = 10, 39
    "赖清德" "啊，别动别动，你再一走，我就要被你包装好了。"
    $ leg, page_no = 10, 40
    "桌布底下伸进来一只手，摸索两下，把纸卷捡走了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 41
    "古天于" "王禾，找着了！你那边松一下，我往回收。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 42
    "王禾" "别收！这头有人！"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 43
    "古天于" "你上次说这话的时候，那头是我一只袜子。"
    $ leg, page_no = 10, 44
    "古天于掀开桌布，和赖先生对上了眼。"
    $ leg, page_no = 10, 45
    "他很有礼貌地放下了桌布。"
    $ leg, page_no = 10, 46
    "古天于" "王禾。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 47
    "王禾" "在。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 48
    "古天于" "我好像进人家试衣间了。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 49
    "赖清德" "这是你们的展台。该出去的是我。麻烦你先把脚抬一下。"
    $ leg, page_no = 10, 50
    "古天于抬起左脚。"
    $ leg, page_no = 10, 51
    "赖清德" "另外一只。"
    $ leg, page_no = 10, 52
    "他抬起右脚，把左脚放回了裙摆上。"
    $ leg, page_no = 10, 53
    "赖先生闭了闭眼。古天于蹲下去，抱着膝盖，在原地很努力地跳了一下。我趁机把裙摆抽了出来。"
    $ leg, page_no = 10, 54
    "隔壁传来一阵掌声。理发机器人刚给一颗猕猴桃剃出了中分。"
    $ leg, page_no = 10, 55
    "赖清德" "刚才那一下……外头看得见吗？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 56
    "古天于" "看不见。我拿海报挡着呢。"
    $ leg, page_no = 10, 57
    "海报上印着四个大字。欢迎体验。"
    $ leg, page_no = 10, 58
    "我把海报翻了个面。赖先生总算松开小包，低头去找别针。找了一会儿，他下意识地在腰两侧摸了两把，摸了个空。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 59
    "赖清德" "唉。我做了二十年生意，天天跟客人讲，口袋破坏线条。"
    $ leg, page_no = 10, 60
    "赖清德" "今天从更衣室走到这儿，手机掉了三回。第四回弯腰去捡，别针也掉了。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 61
    "古天于" "您要多大个口袋？"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 62
    "赖清德" "放得下手机就好。"
    $ leg, page_no = 10, 63
    "他瞥了一眼地上的小包。"
    $ leg, page_no = 10, 64
    "赖清德" "最好还放得下这个。"
    $ leg, page_no = 10, 65
    "古天于撕了张废图纸，按着小包描了个轮廓。赖先生接过笔，往旁边又让了两指。"
    $ leg, page_no = 10, 66
    "赖清德" "要留缝份。还有，手伸进去，得有余地握住东西再拿出来。"
    $ leg, page_no = 10, 67
    "我看着他比画。刚才拿包遮脸的那只手，这会儿把纸往自己裙子上一按，转过来，问我们这个位置好不好看。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 68
    "王禾" "好看。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 69
    "赖清德" "我问的是口袋。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 70
    "王禾" "我说的是裙子。"
    $ leg, page_no = 10, 71
    "他把图纸折了两折，想揣起来，又在腰上摸了个空。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 72
    "赖清德" "……小古，借你口袋用一下。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 73
    "古天于" "行。您走的时候记得找我要。上回王禾借过一次，我替他洗了两张电影票。"
    $ leg, page_no = 10, 74
    "古天于放下帘子，回去守展台。我们俩花了三分钟把彼此拆开。他把针别在裙摆上，一边换衣服，一边向我打听我家里是做什么的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 75
    "王禾" "我爸修东西，我妈上班。您是专门做衣服的吗？"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 76
    "赖清德" "以前做过伞。老家那边风大，好伞贵，买回去又舍不得用。后来改做花布，客人拿去做窗帘、做裙子，剩一小块还可以做包。我看了欢喜。"
    $ leg, page_no = 10, 77
    "帘子里伸出一只手，把刚才遮鼻子的那只小包递出来给我看。内衬是蓝格子的，针脚很密，缝了一枚略显笨重的黑扣子。"
    $ leg, page_no = 10, 78
    "赖清德" "她钉的。她说钉扣子跟打鼓差不多，节奏稳，闭着眼都行。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 79
    "王禾" "……然后呢？"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 10, 80
    "赖清德" "连我袖子也钉进去了。"
    $ leg, page_no = 10, 81
    "他从帘子里走出来。灰西装，粉领带，头发梳得一根不乱。刚才那个一阵风就要给吹走的人，端端正正地在我面前坐下。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 82
    "王禾" "您喜欢她吗？"
    show expression portrait(7) as person at center
    $ persistent.met.add(7)
    $ leg, page_no = 10, 83
    "赖清德" "她发现我穿裙子的第一件事，是帮我把背后的拉链拉好。你说呢？"
    $ leg, page_no = 10, 84
    "我坐到对面。隔壁展台的理发机器人正向大家介绍今年流行的鬓角，掌声一阵比一阵响。"
    $ leg, page_no = 10, 85
    "赖清德" "她义父说，见面的时候不要谈生意，要让女士了解我的内在。我想来想去，给她带了两本日记。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 86
    "王禾" "她看了？"
    show expression portrait(7) as person at center
    $ persistent.met.add(7)
    $ leg, page_no = 10, 87
    "赖清德" "看了两页。她说赖先生，你这个是日记账。"
    $ leg, page_no = 10, 88
    "我忍不住笑了。他也笑，把桌上的砂糖包翻了个面，写了几个小字。"
    $ leg, page_no = 10, 89
    "赖清德" "我想给她看的是这天。她从东京来，下雨，我们替一位走不动路的老太太叫了辆车。她把伞送上车，自己跟我挤一把。"
    $ leg, page_no = 10, 90
    "赖清德" "那天我记了四笔支出，最后一笔，干洗西装。我每次翻到这儿，连她头发上是什么味道都记得。"
    $ leg, page_no = 10, 91
    "我想起三年前那张找零单。我看过上面每一道褶子，把右上角那个模糊的章描在笔记本上，描了好几回。"
    $ leg, page_no = 10, 92
    "我之前从没想过，世上还会有别人，坐在跟我不一样的房间里，对着一张差不多的纸发呆。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 93
    "王禾" "要是我没来，您会跟她求婚吗？"
    show expression portrait(7) as person at center
    $ persistent.met.add(7)
    $ leg, page_no = 10, 94
    "赖清德" "看我有没有胆子。她还没说愿意见我第二回，义父已经在帮忙挑婚宴上的龙虾了。我做生意这么多年，头一回见人把订金交得比我还快。"
    $ leg, page_no = 10, 95
    "他递给我一张票。背面写着「星期六，绿篷，四点」。今天就是星期六。"
    $ leg, page_no = 10, 96
    "赖清德" "店里周年纪念，有票才能进去。她托我转给你，说我就在展馆，比较方便。王先生，她真是太看得起我了。"
    $ leg, page_no = 10, 97
    "我伸手去接。他的手捏着票角，一时没有放开。"
    $ leg, page_no = 10, 98
    "赖清德" "我本来可以请底下人送来。想来想去，还是想看看你。现在看过了……嗯，你裤子上有一条胶带。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 99
    "王禾" "我现在能拿了吗？"
    show expression portrait(7) as person at center
    $ persistent.met.add(7)
    $ leg, page_no = 10, 100
    "赖清德" "能，能。给你。下次见面，要是我还穿着那条裙子，不要替我挡，我自己会找地方躲。"
    $ leg, page_no = 10, 101
    "他提起那只花布包，在过道上走出去几步，回头又加了一句。"
    $ leg, page_no = 10, 102
    "赖清德" "要是我没躲，你就夸一句好看。那块布我挑了蛮久的。"
    $ place = "隅田川边  /  下午三点二十"
    scene expression backdrop(10) as bg with dissolve
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 10, 103
    "绫华" "还有四十分钟。电车十二分钟一班。"
    $ leg, page_no = 10, 104
    "我一抬头，才发现四个人齐齐整整站在我旁边，每人胸口多了一朵红纸花。第五朵拿在古天于手里。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 105
    "古天于" "入围了。老师报的团队项目，加试留两个人就行。我跟老高留下，你该干吗干吗。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 10, 106
    "王禾" "如果评委问起来，为什么做小满，你们怎么说？"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 10, 107
    "高钳" "我说我们有个朋友，以前说话老让人打断。后来他造了台机器，专门追着我们，让我们把他的话听完。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 10, 108
    "袁富贵" "我补充一句，打断他的人以前就在这个团队里。欢迎评委老师来问，回答不收费。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 109
    "古天于" "可以吗？还有什么话要带到？"
    $ leg, page_no = 10, 110
    "我转过脸去，看桌上那张加试通知。要是我亲自站在那儿，也许真能捧回一座金奖。到那时候，去见她，我多少也有件像样的事能讲。"
    $ leg, page_no = 10, 111
    play sound "fx/buzz.wav"
    "手机震了一下。早苗发来一张绿篷的照片。门边有个小黑板，用粉笔画着一把伞，伞下面歪歪斜斜写着我的名字。"
label fork10:
    $ gate = 10
    $ persistent.unlocked.add(gate)
    menu:
        "现在就走，带上那支笔":
            $ persistent.picked.add((gate,0))
            jump good10
        "等自己拿到金奖，有了底气再去":
            $ persistent.picked.add((gate,1))
            jump bad10
label bad10:
    $ ending_id = 10
    scene expression backdrop(38) as bg with dissolve
    $ leg, page_no = 22, 1
    $ save_name = progress_name(leg)
    "那天下午，我站在灯光底下，跟评委说起自己喜欢的人。说来奇怪，他们都听得很认真。我真正想讲给她听的那个人，却一直等在空椅子旁边。"
    $ leg, page_no = 22, 2
    "那一年我们拿了银奖。我跟她说，再等一等，明年我肯定可以。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 22, 3
    "高市早苗" "王禾，我在车站买了两个可丽饼。你要是现在过来，还能赶上热的。"
    $ leg, page_no = 22, 4
    "我说对不起，大家决定去庆功了。那条语音成了我们之间最后一条带笑的消息。"
    $ leg, page_no = 22, 5
    "其实庆功宴九点才开席。我在车站对面的便利店站了四十分钟。隔着一条街，看见她把两只纸袋换到同一只手上，腾出手给我打电话。"
    $ leg, page_no = 22, 6
    "我没接。我怕她问我银奖有什么不好。因为我知道，她要是真这么问，我大概会当街哭出来。"
    $ leg, page_no = 22, 7
    "冬天她还约过我两回。第二回我又提到了比赛，她安静了一阵，说，王禾，我星期六想跟人散散步，这件事总得有人来才行。"
    $ leg, page_no = 22, 8
    "开春后，她没再问过我的赛程。倒是赖先生寄来一张明信片，说他俩沿河走了八站路，结果回去还得坐九站车。"
    $ leg, page_no = 22, 9
    "第二年，我终于拿到了金奖。去领奖的路上，赖先生托人给我送来一只信封。"
    $ leg, page_no = 22, 10
    "他和早苗结婚了。喜帖里附着两个人在绿篷下的婚照。她手上捧着一束黄花，他穿着浅灰色的礼服，胸袋里露出一角碎花布。"
    $ leg, page_no = 22, 11
    "我把奖杯带回学校。好多人来看，问我怎么做到的。每次讲到最后，我都会想起那两个在纸袋里慢慢变凉的可丽饼。"
    $ leg, page_no = 22, 12
    "颁奖后第一个星期六，闹钟六点响了。我洗好脸，背上包，到了金智楼才记起来，比赛已经结束了。"
    $ leg, page_no = 22, 13
    "接下来的几个月，我还是每天第一个到。手上有活的时候，我能有一两个钟头不去想那通电话。等到学弟们也能独自调试，我就找不到事做了。"
    $ leg, page_no = 22, 14
    "我把婚照扣在桌上，过一阵又翻过来。古天于约我去吃夜宵，我说改天吧。说出口才听见，自己又在说改天。"
    $ leg, page_no = 22, 15
    "到了年底，我连窗帘都懒得拉开。以前总觉得只要再熬一个星期六就会好，如今一想到下周还是这么过，我就觉得生活一点意思也没有。"
    $ leg, page_no = 22, 16
    scene expression backdrop(39) as bg with dissolve
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    "那年最后一次组会，王禾把奖杯交给了金智楼的实验室。几天后，他在金智楼坠楼身亡。"
label finish10:
    play badtheme "fx/badend_loop.ogg" loop fadein 0.08 if_changed
    $ persistent.found.add(endings[10])
    $ renpy.save_persistent()
    call screen finale(10)
    stop badtheme fadeout 0.0
    return
label good10:
    $ gate = 11
    $ place = "下北泽  /  出站口"
    scene expression backdrop(22) as bg with dissolve
    play sound "fx/bell.wav"
    $ leg, page_no = 11, 1
    $ save_name = progress_name(leg)
    "那天下午，古天于在群里发了一组连拍。第一张，我抱着背包冲向车站。第二张，我在闸机前原地急刹。第三张，我正拿花生酥的包装袋往读卡器上贴。"
    $ leg, page_no = 11, 2
    "他说车站离展馆很近，送我一趟还赶得及回去加试。出门前他问我能不能拍几张发到群里，我特地交代，得拍得有点速度感。他做到了。绫华说，光看照片就能听见站务员喊我去旁边补票。"
    $ leg, page_no = 11, 3
    "我在下北泽站门口停下来，打开笔袋。两支笔并排躺着，缺了帽子的那支露出一点银色的笔尖。"
    $ leg, page_no = 11, 4
    "早苗又发来一条语音。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 5
    "高市早苗" "你到了没？没到的话，就当没听见。你走快一点，我有点坐不住了。"
    $ leg, page_no = 11, 6
    "我笑着回了她一条。只有四个字。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 7
    "王禾" "你往外看。"
    $ place = "下北泽  /  星期六 / 差一分钟四点"
    scene expression backdrop(0) as bg with dissolve
    play sound "fx/rain.wav"
    $ leg, page_no = 11, 8
    "我抵达绿篷底下的时候，正好看见高市早苗往外看了一眼。她朝我招招手，随即弯下腰，拼命把一只橘猫塞进纸箱。"
    $ leg, page_no = 11, 9
    "她摁着箱盖，橘猫从另一头伸出爪子。她换一头摁，爪子又从原先那头伸了出来。"
    $ leg, page_no = 11, 10
    "我在门口站了十来秒，很犹豫。"
    $ leg, page_no = 11, 11
    "主要是看不出哪边需要我帮忙。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 12
    "高市早苗" "王禾，左边！"
    $ leg, page_no = 11, 13
    "我扑过去，隔着纸板，和日本首相一人一头封住了箱子。"
    $ leg, page_no = 11, 14
    play sound "fx/coins.wav"
    "里面传来一声中气十足的「欢迎光临」，紧接着是一长串硬币在铁皮里滚动的声音。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 15
    "王禾" "吓死我了。原来是电动的。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 16
    "高市早苗" "那也不能掉以轻心。它刚给我手背上来了一下，力气比我家那只大的还大。"
    $ leg, page_no = 11, 17
    "她松开手。手背上果然有一条红印，末端印出一个小小的「福」。"
    $ leg, page_no = 11, 18
    "高市早苗" "你好呀。长这么高了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 19
    "王禾" "三年前我也是一米七。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 20
    "高市早苗" "那一定是我记错了。记忆里我看见你的时候，你只到我腰这儿。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 21
    "王禾" "您要不再想想，当时我是不是跪着修猫呢？"
    $ leg, page_no = 11, 22
    "她笑起来。左边那颗珍珠果然先轻轻晃了一下。"
    $ leg, page_no = 11, 23
    "电车上我背了十几站的开场白，连同一套相当周全的鞠躬礼数，一下子全忘了。"
    $ leg, page_no = 11, 24
    "我只顾着看那颗耳环，早苗也没催我。唱针在空白的内圈里，嗒，嗒，嗒。"
    $ leg, page_no = 11, 25
    "店主从柜台后探出脑袋，说要不先给唱机断个电，怕明天一开门，我们俩还在这儿对着转。"
    $ place = "绿篷唱片行  /  临时门诊"
    scene expression backdrop(9) as bg with dissolve
    play sound "fx/vinyl.wav"
    $ leg, page_no = 11, 26
    "早苗坐回三年前那张双人长凳。旁边一整排椅子上，每把都端端正正坐着一只招财猫。"
    $ leg, page_no = 11, 27
    "大大小小，红白黑金。最末一只瘦得有点儿脱相，走近才发现是只裹了毛巾的保温壶。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 28
    "高市早苗" "那是我的茶。别拆。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 29
    "王禾" "我还以为是约会。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 30
    "高市早苗" "是呀。我紧张，想找点事给手做。店主说你很会修，我顺便把附近商店街的都收来了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 31
    "王禾" "顺便收了几天？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 32
    "高市早苗" "从周二开始。现在我有点后悔，有一只在漏电池液。"
    $ leg, page_no = 11, 33
    "每只猫的脖子上都拴了块小纸牌，详细写明病情。拉面馆那只写着「右手不举」，肉铺那只写着「不肯收钱」。"
    $ leg, page_no = 11, 34
    "我抱起最黑的那只。牌子上什么都没写，翻过来，背面四个大字。"
    $ leg, page_no = 11, 35
    "「请瘦一点。」"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 36
    "王禾" "这我也不会啊。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 37
    "高市早苗" "隔壁和果子店的。老板娘订做了新柜子，量尺寸的时候忘了算尾巴。"
    $ leg, page_no = 11, 38
    "我们俩捧着猫研究了半天，决定让它侧坐。早苗拍了张照片发过去，那边马上回了一张新柜子的照片。"
    $ leg, page_no = 11, 39
    "已经锯好了一个洞。"
    $ leg, page_no = 11, 40
    "高市早苗" "看来全商店街最有决断力的女人，今天也在做红豆大福。"
    $ leg, page_no = 11, 41
    "我把赖先生给的周年纪念票递给老爷子。他拿了把剪刀，仔细剪掉一角，又在票上给我盖了个紫色的章。"
    $ leg, page_no = 11, 42
    "章上画着一只鞠躬的猫，底下写着「义务劳动一小时」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 43
    "王禾" "这票是这么用的？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 44
    "高市早苗" "啊。给你那张是黄色的？我给赖先生两张票，让他自己挑的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 45
    "王禾" "另一张呢？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 46
    "高市早苗" "绿色的，能来店里换一杯咖啡，坐着看黄票的人修猫。"
    $ leg, page_no = 11, 47
    "老爷子打开抽屉，翻出手机上的转赠记录。赖先生没来，绿色的那张，五分钟前已经送给了商店街和果子店的老板娘。"
    $ leg, page_no = 11, 48
    "窗外一辆自行车急匆匆停了下来。一位系着白围裙的阿姨端着一盒红豆大福，大老远就冲我举起了手里的绿票。"
    $ leg, page_no = 11, 49
    "等她坐定，我把那只减肥失败的猫往旁边一摆，她居然很给面子地鼓起掌来。"
    $ leg, page_no = 11, 50
    "早苗负责递工具，我负责拆后盖。她递十字，我要一字。她递一字，我刚好腾出手来要喝茶。"
    $ leg, page_no = 11, 51
    "第三次，她索性把我的手摊开，在掌心里用食指慢慢画了个十字，问，这个？"
    $ leg, page_no = 11, 52
    "我忘了自己要什么了。"
    $ leg, page_no = 11, 53
    "高市早苗" "手怎么这么凉？一路过来很赶吧？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 54
    "王禾" "嗯。刚才电车上有个小孩，连着给我让了两次座。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 55
    "高市早苗" "两次？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 56
    "王禾" "第一次他妈妈说，哥哥年轻，让给旁边的老爷爷。我掏出手机照了一下脸，他妈妈看完也站起来了。"
    $ leg, page_no = 11, 57
    "她把茶塞进我手里。这回我没推辞。焙茶里有一股炒米味，跟我高三那年我妈天天在厨房里鼓捣的很像。"
    $ leg, page_no = 11, 58
    "我吹着漂在水面上的两粒米，问起了那张找零单。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 59
    "高市早苗" "你走之后，老板问我，是不是跟那个小伙子约好了。我说对呀，周六。老板说，那你英语挺好的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 60
    "王禾" "为什么？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 61
    "高市早苗" "因为你出门的时候，冲他比了个六，说了声「拜拜」。他以为你用手势跟我约的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 62
    "王禾" "我那是在告诉他，后盖还有六颗螺丝没上紧。"
    $ leg, page_no = 11, 63
    "柜台后面响起一声很响的咳嗽。店主背过身，默默把窗台上那只祖宗抱了下来。"
    $ leg, page_no = 11, 64
    "三年了。六个洞，空得一视同仁。"
    $ leg, page_no = 11, 65
    "王禾" "昨晚它在歌舞伎町，我掀开后盖的时候就纳闷，怎么全靠胶带固定呢。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 66
    "高市早苗" "那是我粘的。今早把它接回来，我换了条透明的。你瞧，手艺是不是进步了？"
    $ leg, page_no = 11, 67
    "高市早苗" "后来我每次来买唱片，都会买两杯茶。头几次真觉得你会来，后来习惯了。有一天店主突然跟我说，他血糖有点高。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 68
    "王禾" "两杯都给他了？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 69
    "高市早苗" "那天开始，我才知道他每次说「替你处理」，是怎么处理的。"
    $ leg, page_no = 11, 70
    "我拧螺丝的手慢下来。我从包里摸出妈妈专门给她装的那盒花生酥，放在她手边。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 71
    "王禾" "要是我早知道就好了。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 72
    "高市早苗" "我也这么想过。可三年前你说，想造一个可以跑到食堂帮你占位子的机器人。现在呢？造出来了吗？"
    $ leg, page_no = 11, 73
    "我从包里请出小满。加试是闭门答辩，古天于看完那行「严禁携带实物入场」，就把它一并托付给了我。"
    $ leg, page_no = 11, 74
    "它刚睡醒，对着桌上的一溜猫逐个点了下头，挑中那只保温壶，毕恭毕敬地送上一张测试纸。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 75
    "王禾" "它有一点近视。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 76
    "高市早苗" "这是你自己做的？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 77
    "王禾" "底盘和机械臂是我的。古天于写了一半程序，克劳德帮忙改了另一半。绫华给它做的这个套，洗过一次以后缩了水，露着肚脐。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 78
    "高市早苗" "你说到他们的时候，说话就快多了。"
    $ leg, page_no = 11, 79
    "我才发现，自己已经把她挤到了桌子最边上，铺在桌上的草稿纸足足占掉一排猫的床位。"
    $ leg, page_no = 11, 80
    "高市早苗" "接着讲呀。我想知道，为什么它的鞋底有一粒芝麻？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 81
    "王禾" "那个……属于去食堂实习期间落下的工伤。"
    $ place = "试听间  /  唱针落下之前"
    scene expression backdrop(9) as bg with dissolve
    $ leg, page_no = 11, 82
    "我们修到第五只，老板娘领走了猫。店主把手写的休息牌翻过来，给我们留了把钥匙，出门去取晚饭。"
    $ leg, page_no = 11, 83
    "早苗从货架上拿下一张唱片。牛皮纸的外封沾着一点水渍，我一眼就认了出来。"
    $ leg, page_no = 11, 84
    "她从封套里倒出两张纸。一张是歌词，另一张，是公寓的平面图。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 85
    "高市早苗" "你看，朝南这间有个很宽的阳台。这里到车站，步行九分钟。按我的步子是十一分钟，房产中介可能都练过竞走。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 86
    "王禾" "您要搬家？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 87
    "高市早苗" "我想请你留在东京。工作室在附近，愿意等你念完大学。房子我去看过两次，桌子够宽，能放得下你刚才铺开的那些图。"
    $ leg, page_no = 11, 88
    "她把纸展平，抚过图纸上铅笔添的一小块方格。"
    $ leg, page_no = 11, 89
    "高市早苗" "这儿可以放小满的充电座。你说过学校里有人欺负你。往后你不用再回那样的地方了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 90
    "王禾" "那我同意了吗？"
    $ leg, page_no = 11, 91
    play sound "fx/vinyl.wav"
    "唱针跳了一格。她的手停在半空。"
    $ leg, page_no = 11, 92
    "我自己也吓了一跳。明明在路上，只要想到她肯多留我一会儿，我就会忍不住傻笑。"
    $ leg, page_no = 11, 93
    "可我看见她连小满的位子都画好了，脑子里冒出来的，竟然是寝室门后那把坏了两个齿的扫帚。"
    $ leg, page_no = 11, 94
    "昨天高钳在群里发起投票，问大伙是再买一把，还是干脆罚弄坏的人用剩下的半截扫到毕业。"
    $ leg, page_no = 11, 95
    "三票罚他扫到毕业。另一票也是罚他扫到毕业，备注是「本人不服，保留申诉权」。"
    $ leg, page_no = 11, 96
    "这是我头一次在那个群里，敢投跟高钳不一样的选项。虽然最后因为点错了没投成。"
    $ leg, page_no = 11, 97
    "王禾" "对不起。我这一路都想听你说喜欢我。真坐在这儿，又觉得自己像个寄过来的包裹，连签收地址都写好了。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 98
    "高市早苗" "我以为……你会高兴。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 99
    "王禾" "我是很高兴。有个人愿意记得我的桌子要多宽。我家里都说我那一桌东西，拿个编织袋就能全收起来。"
    $ leg, page_no = 11, 100
    "我捏住笔袋里的两支笔。一支没帽，一支崭新，笔尖上那颗小小的蜡封还在。"
    $ leg, page_no = 11, 101
    "王禾" "可我还想带他们去看我家的海。想把今年的比赛比完。想毕业那天跟他们拍张我也在正中间的照片。"
    $ leg, page_no = 11, 102
    "王禾" "我以前真的讨厌死学校了。这些事，是我最近才敢想的。你刚才说不用回去的时候，我有点舍不得。"
    $ leg, page_no = 11, 103
    "她拉开椅子坐下，给自己倒了半杯茶。过了好一会儿，她才把那张图纸折回去。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 104
    "高市早苗" "今天早上，我还跟义父吵了一架。他说赖先生脾气好，衣服会自己熨，连我度蜜月要去的球场他都订好了。"
    $ leg, page_no = 11, 105
    "高市早苗" "我说，麻烦你把自己的键盘抬起来看看，底下是不是还压着我的出生证明。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 106
    "王禾" "然后呢？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 107
    "高市早苗" "刚刚这番话听着耳熟，我就想起来了。我跟他，确实有一点父女相。"
    $ leg, page_no = 11, 108
    "她把头往桌上一搁。和我隔着一只猫，两颗眼睛从猫腋下看过来。"
    $ leg, page_no = 11, 109
    "高市早苗" "王禾，能让我再来一次吗？我这个人，上次正经约会的时候，手机还要用两只手拿。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 110
    "王禾" "现在也要。尤其加了防摔壳以后。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 111
    "高市早苗" "我喜欢你。三年前觉得你有趣，想跟你交个朋友。这几天听你给我发的那几段语音，才开始认真考虑，往后有没有机会天天听。"
    $ leg, page_no = 11, 112
    "高市早苗" "第四段，尤其喜欢。"
    $ leg, page_no = 11, 113
    "我迅速回忆了一下第四段。那段足足两分钟，发出去以后才知道，手机在口袋里误碰了录音。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 114
    "王禾" "是不是一片沙沙响？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 11, 115
    "高市早苗" "前面是。后来有位老人问你，往哪边走能到车站。你说我也去，跟我走吧。"
    $ leg, page_no = 11, 116
    "高市早苗" "过了半分钟，有个人在很远的地方喊，王禾，你宿舍在反方向！"
    $ leg, page_no = 11, 117
    "我把脸埋进两只手里。下次再见施默，我一定给他嘴上安一个独立的电源开关。"
    $ leg, page_no = 11, 118
    "高市早苗" "要是你也有那么一点喜欢我，我想从一起吃一顿饭开始。今天没想好，也没关系。"
    $ leg, page_no = 11, 119
    "高市早苗" "不过猫得修完。有收据的。"
    $ place = "绿篷下  /  唱片的另一面"
    scene expression backdrop(27) as bg with dissolve
    play sound "fx/rain.wav"
    $ leg, page_no = 11, 120
    "天还没黑，路边的灯已经亮了。早苗留在里面给猫装胡子，我出来接电话。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 11, 121
    "绫华" "赶上了吧？我可先声明，你要是跑丢了，咱们展位上只能摆一块立牌了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 122
    "王禾" "赶上了。立牌上写什么？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 11, 123
    "绫华" "「作品名，王禾。主要功能，外出。预计续航，身上剩下的四百二十日元。」"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 124
    "王禾" "你怎么连我有多少钱都知道？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 11, 125
    "绫华" "刚才你过闸机，照片发群里了。还有，你跑起来很帅，以后可以多跑两步。"
    $ leg, page_no = 11, 126
    "电话那头有人叫她。她急急应了一声，挂断前，我听见她说，麻烦把另一杯也留在桌上吧。"
    $ leg, page_no = 11, 127
    "手机里多了一张末班车时刻表。最下面她用红笔画了个圈，圈住的那班车，离真正的末班车还有两班。"
    $ leg, page_no = 11, 128
    "我认得这种留法。每次去上早八，她都会把集合时间往前说十分钟，刚好够我在路上买一只烫手的包子。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 11, 129
    play sound "fx/notify.wav"
    "克劳德" "再过十分钟，你就要收到一条提醒。内容涉及个人隐私，需要现在念吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 130
    "王禾" "我什么时候设的？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 11, 131
    "克劳德" "上船前。你当时说，如果我见到早苗以后又只顾着看人家脸色，就提醒我一下。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 11, 132
    "王禾" "提醒什么？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 11, 133
    "克劳德" "「王禾，轮到你许愿了。」"
    $ leg, page_no = 11, 134
    "我看见古天于刚在群里发了张照片。两朵红纸花正中间夹着一张银奖证书。下面紧跟着高钳的补充说明。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 11, 135
    "高钳" "老王，你放心。评委让我们现场展示一下你们这个小组平时怎么交流。我打断了古天于六次，他说这就是我们最常见的问题。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 11, 136
    "古天于" "你还挺自豪。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 11, 137
    "高钳" "我后来一次也没打断你啊。评委问为什么，我说我在等你把话讲完。我说完，他们就开始鼓掌了。"
    $ leg, page_no = 11, 138
    "我给两个人都发了一朵小红花，低下头，又按了一次播放。"
    $ leg, page_no = 11, 139
    "她用的是我的原声。最后还有一小声笑，听着怪傻的。我不记得自己当时笑了。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 11, 140
    "克劳德" "你让我删掉末尾那一秒。我舍不得。刚才已经发还给你，要不要留，你自己定。"
    $ leg, page_no = 11, 141
    "玻璃窗里，早苗给一只猫贴歪了胡子。她看看左右，趁没人注意，把另一边也贴歪了。"
    $ leg, page_no = 11, 142
    "我靠着门框，听完了唱片的最后一段。鼓声越来越轻，最后有人把鼓槌放下，搬开椅子，笑着问了一句，去吃点什么？"
    $ leg, page_no = 11, 143
    "原来十八岁那年，我要是再多留三分钟，就能听到这一句。"
    $ leg, page_no = 11, 144
    play sound "fx/paper.wav"
    "小满从门槛上艰难地翻过来，递给我一张白纸。这次，我知道该往哪儿送了。"
label fork11:
    $ gate = 11
    $ persistent.unlocked.add(gate)
    menu:
        "给早苗写一份两个人的周末计划":
            $ persistent.picked.add((gate,0))
            jump route0
        "请绫华一起吃第五种晚饭":
            $ persistent.picked.add((gate,1))
            jump route1
        "问克劳德想不想牵手":
            $ persistent.picked.add((gate,2))
            jump route2
label route0:
    $ ending_id = 11
    $ place = "早苗篇  /  空白的星期天"
    scene expression backdrop(9) as bg with fade
    $ leg, page_no = 23, 1
    $ save_name = progress_name(leg)
    "我用尺子在纸的正中间划了一道线。左边写王禾，右边写早苗。"
    $ leg, page_no = 23, 2
    "她接过来的时候，手里还捏着一根白胡子。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 3
    "高市早苗" "这是要跟我算维修费？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 4
    "王禾" "下星期六我得回学校做项目答辩。星期天这一栏我留空了，你想干什么？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 5
    "高市早苗" "我想睡到十一点。你有意见吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 6
    "王禾" "有。我想睡到十二点。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 7
    "高市早苗" "这么快就有分歧了。那我们十一点半再开始吵吧。"
    $ leg, page_no = 23, 8
    "她提笔写下十一点半，用笔尖在纸面上敲了两下。"
    $ leg, page_no = 23, 9
    "高市早苗" "再往后呢？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 10
    "王禾" "再往后，咱俩隔着海呢。要不，一起开着视频吃饭？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 11
    "高市早苗" "可以。但我吃饭的时候很少讲话，你会不会很无聊？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 12
    "王禾" "您刚才拆一只猫，讲了二十分钟有关十字螺丝刀应该统一叫法的事情。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 13
    "高市早苗" "这件事影响到全世界家庭工具箱的管理，当然要讲。还有，我刚才对你表白了。你打算什么时候把那个「您」字底下的心拿走？"
    $ leg, page_no = 23, 14
    "我把那支缺了帽的笔还到她手里，拿起新笔，在左边那一栏端端正正地画了一颗心，又画了根箭头，指向她那一栏。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 15
    "王禾" "拿走了。放这儿行吗？"
    $ leg, page_no = 23, 16
    "她低头看了半天，突然站起来，说要去拿点冰块。"
    $ leg, page_no = 23, 17
    "我把保温壶递过去。她说茶不用，自己脸上要用。"
    $ leg, page_no = 23, 18
    "那顿晚饭，我们吃了店主拎回来的炸猪排便当。猪排下面铺了切得细细的卷心菜，旁边有一小袋褐色的酱汁。"
    $ leg, page_no = 23, 19
    "我好心替她把酱汁挤完，才发现她已经把自己的那袋也挤了。我的半块猪排白白净净，她那块已经认不出籍贯。"
    $ leg, page_no = 23, 20
    "我们交换了一半。从那天起，我学会在动手替别人干点什么以前，先问一句。"
    $ leg, page_no = 23, 21
    "起码在涉及调味料的时候，做得相当好。"
    $ place = "归国前夕  /  有些话要当面讲"
    scene expression backdrop(10) as bg with dissolve
    $ leg, page_no = 23, 22
    "绫华听我说完，拿吸管在杯子里慢慢搅了一圈。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 23, 23
    "绫华" "在一起了？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 24
    "王禾" "嗯。我想让你第一个知道。你要是没帮我找到那家店……"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 23, 25
    "绫华" "王禾，先别谢我。我今天听了能有六十遍谢谢了。刚才有个大叔展位塌了，我帮他扶着，他一边拧螺丝一边谢，拧一圈谢一次。"
    $ leg, page_no = 23, 26
    "她把另一杯推给我。冰淇淋化成了一顶歪歪扭扭的白帽子。"
    $ leg, page_no = 23, 27
    "绫华" "本来想等你坐下，先跟你讲个很帅气的笑话，再很帅气地祝你们幸福。结果你一开口，我那个笑话就忘了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 28
    "王禾" "你要不要骂我两句？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 23, 29
    "绫华" "要。你这个人，借我的伞，放在你们寝室门后已经两个月了。每回下雨你都问我要不要一起打。我是伞的主人啊！"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 30
    "王禾" "……那把浅蓝的？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 23, 31
    "绫华" "那把是我的。我没那么喜欢淋雨。我只是喜欢跟你挤在一把伞下面。"
    $ leg, page_no = 23, 32
    "我摸着杯沿，想说的话全挤到了一起。她抬手，做了个停的手势。"
    $ leg, page_no = 23, 33
    "绫华" "我知道。你要讲我人很好，你很珍惜。我听过中文的、日文的，还替别人翻译过一次，真的很熟。"
    $ leg, page_no = 23, 34
    "绫华" "你这次就记得把伞洗干净还给我。还有，回学校这阵子，别老给我带早饭。我怕我会想，都怪那天我让你上了电车。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 35
    "王禾" "好。那我把伞送到你们楼下，发消息给你。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 23, 36
    "绫华" "嗯。还有三分钟，咱俩谁都不许说话。我想用这点时间，好好难过一下。"
    $ leg, page_no = 23, 37
    play sound "fx/paper.wav"
    "她往落地窗那边挪了挪。我背过身，盯着展位上小满新打印出来的签收单，假装研究一个写歪的横折。"
    $ leg, page_no = 23, 38
    "桌上放着展会发的双人餐券。我记得那天在实验室答应过她，最后一顿一起吃。她用指尖压住餐券，慢慢推了回来。"
    $ leg, page_no = 23, 39
    "三分钟到了，她的第一句话，是让我把袖口翻过来。刚才沾了一大块奶油。"
    $ leg, page_no = 23, 40
    "绫华" "那张餐券给你。那份笋干也归你了。好啦，去车站吧。我晚上约了高中同学唱歌，今天谁也别想从我手里拿走话筒。"
    $ leg, page_no = 23, 41
    "我目送她过了马路。绿灯快结束的时候，她跑了几步，红蝴蝶结被风吹得一跳一跳的。"
    $ leg, page_no = 23, 42
    "后来她发来一张照片。六个姑娘挤在一个包厢，桌上七支话筒。她一手一支，确实一支也没交出去。"
    $ place = "返校第一周  /  寝室会晤"
    scene expression backdrop(2) as bg with dissolve
    $ leg, page_no = 23, 43
    "早苗和我第一次正式的视频午饭，有七个人参加。"
    $ leg, page_no = 23, 44
    "我，早苗，借充电器路过三次的高钳，声称在排查网络延迟的古天于，拉着一块绿布当背景的袁富贵。"
    $ leg, page_no = 23, 45
    "还有两张脸，一左一右，从绿布缝里挤出来。施默，和他没揭干净的最后半张海报。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 46
    "高市早苗" "下午好。后面那位女士能先放下来吗？那是我去年拔智齿第二天拍的，我自己都没保存。"
    show expression portrait(8) as person at center
    $ persistent.met.add(8)
    $ leg, page_no = 23, 47
    "施默" "姐，您连这个都记得？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 48
    "高市早苗" "左边肿了半个鸡蛋。你试试把那张脸印在半米宽的纸上，贴在自己家厕所门口，看看忘不忘得掉。"
    $ leg, page_no = 23, 49
    "施默带着遗憾和半张海报撤退。高钳最后一个走，走前给我留了一句福州话。没听懂，但听语气，估计我这辈子是回不了头了。"
    $ leg, page_no = 23, 50
    "屏幕那头，她拿出一碗白米饭，一小碟腌黄瓜，还有一尾烤鱼。"
    $ leg, page_no = 23, 51
    "我打开外卖盒。里面放了两根筷子，一张好评返现卡，一份番茄炒蛋。没有饭。"
    $ leg, page_no = 23, 52
    "高市早苗" "可以跟老板说一声吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 53
    "王禾" "已经说了。他让我先吃菜，他骑车送过来。"
    $ leg, page_no = 23, 54
    "她把筷子一放，开始给我介绍她家厨房的布局。水池在左边，冰箱在右边，冰箱门上吸着一块去温泉旅馆送的磁铁。"
    $ leg, page_no = 23, 55
    "她说那趟去泡温泉，刚把脚伸进去，秘书就打电话说车到了。往后每回一看见这块磁铁，右脚都会比左脚暖和。"
    $ leg, page_no = 23, 56
    "她又给我看窗台上的葱，长在一个缺口的马克杯里。剪过两次，这几天冒出一点新绿。"
    $ leg, page_no = 23, 57
    "十五分钟后，饭送到了。她才重新拿起筷子。"
    $ leg, page_no = 23, 58
    "王禾" "鱼都凉了。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 59
    "高市早苗" "嗯。下次你先检查一下外卖，我也先把这条鱼的刺挑完。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 60
    "王禾" "你不是说吃饭很少讲话吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 61
    "高市早苗" "刚才我又没吃。"
    $ leg, page_no = 23, 62
    "我在那张周末计划背面，添了第一条注意事项。跟早苗吃饭，要按时。她会等。"
    $ place = "金智楼  /  深夜来电"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 23, 63
    "第二个月，我跟她吵了第一次架。"
    $ leg, page_no = 23, 64
    "那天小满的展示出了故障，同一封信送了九回，第九回路上压了评委的鞋带。我们小组从第二滑到了第五。"
    $ leg, page_no = 23, 65
    "出门一看，手机上是早苗发来的消息。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 66
    "高市早苗" "今天采访延长了四十分钟，我尽量早点结束。你先把好消息写下来，我一出来就看。"
    $ leg, page_no = 23, 67
    "我打了半天，最后回了一个笑脸。"
    $ leg, page_no = 23, 68
    play sound "fx/buzz.wav"
    "等她打来电话，我正蹲在桌子底下捡打翻的垫片。铃声停了又响，我终于腾出一只手按了接听。"
    $ leg, page_no = 23, 69
    "高市早苗" "你们第几？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 70
    "王禾" "第五。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 71
    "高市早苗" "那也很好呀！"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 72
    "王禾" "一共五组。"
    $ leg, page_no = 23, 73
    "电话那头静了一下。我知道她在想该说点什么，也知道她忙了一天。我还是抢在她前面，扔出一句很难听的话。"
    $ leg, page_no = 23, 74
    "王禾" "你别急着替我找第六组。"
    $ leg, page_no = 23, 75
    "手里的垫片掉了。我眼睁睁地看着它滚进最里面那个柜角。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 76
    "高市早苗" "王禾，我今天出了门，在车里坐了十分钟，想的全是你会不会给我看看你的奖状。"
    $ leg, page_no = 23, 77
    "高市早苗" "我猜错了。可你这么说，我也会难过。我现在上楼，等我不那么生气了再联系你。"
    $ leg, page_no = 23, 78
    "那晚我在实验室待到快熄灯。古天于来找充电线，听我说完整段经过，摸摸鼻子。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 23, 79
    "古天于" "你以前比赛回来，也是这么对我笑一下，说没事，然后替我把第二天的活都干了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 80
    "王禾" "干活还不好？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 23, 81
    "古天于" "好。我躺在床上享了三个小时福，越躺越觉得自己像个畜生，起来陪你。你倒好，锁门了。"
    $ leg, page_no = 23, 82
    "他掀开我面前那块泡沫板。底下七零八落的，全是我们第一版车轮。"
    $ leg, page_no = 23, 83
    "古天于" "你老觉得想跟人诉苦，得先准备好一个解决办法。咱俩那会儿谁知道怎么办？不也一块儿把这堆玩意儿给锯了。"
    $ leg, page_no = 23, 84
    play sound "fx/notify.wav"
    "电话亮起来。我没等它响到第二声。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 85
    "王禾" "早苗，我今天气死了。我跑了二百多遍，一遍都没出过问题。我特别想让你看看我拿第一。还想让你给我拍张照片，贴在冰箱上。"
    $ leg, page_no = 23, 86
    "王禾" "我刚才那句话很混账。对不起。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 87
    "高市早苗" "嗯。我接受。那我能讲讲我今天最生气的事吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 88
    "王禾" "好。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 89
    "高市早苗" "有人把你送我的那盒宁波年糕放进了办公室公用冰箱。他们以为是切好的白巧克力，拿了三片给客人配咖啡。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 90
    "王禾" "……咬得动吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 91
    "高市早苗" "我进门的时候，四个人，只有一个人在说话。"
    $ leg, page_no = 23, 92
    "我蹲在柜子边笑得眼泪直掉。她在那边也笑，停一会儿，吸一下鼻子，又继续笑。"
    $ leg, page_no = 23, 93
    "照片后来还是贴上了冰箱。古天于拿我的手机拍的。我一手举着第五名的证书，一手揪着小满的轮子，头发上卡着那颗失踪的垫片。"
    $ place = "宁波  /  两副碗筷"
    scene expression backdrop(24) as bg with dissolve
    $ leg, page_no = 23, 94
    "大四寒假，早苗第一次来宁波看我。"
    $ leg, page_no = 23, 95
    "前一晚，我妈问了我四遍，见了面该怎么称呼她。叫小高，她比我妈大。叫姐姐，我这边的辈分就彻底没救了。"
    $ leg, page_no = 23, 96
    "我爸给出了第三种方案，进门先递拖鞋。接下来发生什么，让你妈自己看着办。"
    $ leg, page_no = 23, 97
    "结果她一进门，跟我妈同时弯腰去够鞋柜底下那双拖鞋，额头结结实实碰到了一起。"
    $ leg, page_no = 23, 98
    "两人一人拿了袋冻汤圆坐到沙发上，隔着茶几，终于有了共同话题。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 99
    "高市早苗" "这袋是什么馅的？"
    $ leg, page_no = 23, 100
    "我妈说，黑芝麻。你手里的是猪油的，待会儿分开煮。她说好的，就这么认识了。"
    $ leg, page_no = 23, 101
    "饭后，我陪她去码头边散步。走到卖烤鱿鱼的小摊，她忽然拉了一下我的袖子。"
    $ leg, page_no = 23, 102
    "高市早苗" "刚才你妈妈问我，等我七十岁，你才三十六。要是我生病，耽误了你工作，你怎么办？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 103
    "王禾" "她怎么不来问我？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 104
    "高市早苗" "她也想知道，我替自己想过没有。我说我有存款，有朋友，有一份写到第二十页还没写完的养老安排。"
    $ leg, page_no = 23, 105
    "高市早苗" "说完我才发现，我又忘了问你。"
    $ leg, page_no = 23, 106
    "海风钻进我的袖口。我想象了一下三十六岁的自己，能不能有间工作室，头发还剩多少，有没有学会挑鱼刺。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 107
    "王禾" "我现在答应什么都能照顾好，听着肯定特别漂亮。可我连你上回感冒，想自己睡一会儿都没听出来，隔二十分钟打一次电话。"
    $ leg, page_no = 23, 108
    "王禾" "咱们每年找一天，把这些事拿出来讲讲吧。你愿意让我做什么，我能做什么。还有我万一先秃了，你会不会嫌弃我。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 109
    "高市早苗" "我需要看一下你父亲年轻时候的照片，再给你一个负责任的答复。"
    $ leg, page_no = 23, 110
    "我去买鱿鱼。她在旁边替我举着手机的手电筒，看我把零钱一枚一枚从兜里翻出来。"
    $ leg, page_no = 23, 111
    "那晚回去，她在养老安排的第二十一页开了个新表格。第一行写着，王禾，说到头发的时候要严肃一点。"
    $ leg, page_no = 23, 112
    "第二行写着，希望老了还能一起逛夜市。他吃辣，我不吃，记得买两串。"
    $ place = "毕业后的九月  /  一号维修台"
    scene expression backdrop(25) as bg with dissolve
    $ leg, page_no = 23, 113
    "我毕业后和古天于在宁波租了间小工作室，接一些零碎的设备维修。头一单就赚了三百八，拿到钱的晚上，打印机坏了。"
    $ leg, page_no = 23, 114
    "等我们终于收支平衡，我买了张票，又去了下北泽。"
    $ place = "下北泽  /  关店以后"
    scene expression backdrop(9) as bg with dissolve
    play sound "fx/vinyl.wav"
    $ leg, page_no = 23, 115
    play sound "fx/drums.wav"
    "那天关店后，早苗在里面打鼓。她脱了外套，头发有点散，脚边丢着两只高跟鞋。看见我，只扬了扬下巴，让我坐。"
    $ leg, page_no = 23, 116
    "我坐到第一排。她给我打完了那张唱片里，我十八岁没听完的最后一段。"
    $ leg, page_no = 23, 117
    "跟唱片不同，结尾那声「去吃点什么」，她说的是中文。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 118
    "王禾" "去吃饭之前，我想先给你看样东西。"
    $ leg, page_no = 23, 119
    "我拿出两年前那张计划表。纸背上密密麻麻，已经写到第四十七条。最末一条是她写的，字还有点抖。"
    $ leg, page_no = 23, 120
    "「吵架不许挂着视频睡着。上次睡醒，他那边的猫把我吓了一跳。」"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 121
    "高市早苗" "还有空白吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 122
    "王禾" "正面有。星期天，十一点半。"
    $ leg, page_no = 23, 123
    "我把装戒指的盒子放上去。她没伸手，只是把两根鼓槌慢慢握到了一只手里。"
    $ leg, page_no = 23, 124
    "王禾" "高市早苗，星期天你愿意跟我结婚吗？具体哪个星期天，我们可以商量。"
    $ leg, page_no = 23, 125
    "她把鼓槌往我手里一塞，站起来，从鼓凳底下取出一个差不多大的小盒子。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 126
    "高市早苗" "我先确认一下。你和店主，是不是有什么事瞒着我？"
    $ leg, page_no = 23, 127
    "柜台后面，店主把账本举到了脸上。"
    $ leg, page_no = 23, 128
    "后来我们才知道，那个月，他分别收了我们两笔预订场地的钱。早苗订的八点，我订的七点四十。"
    $ leg, page_no = 23, 129
    "他对这二十分钟的解释是，年轻人的话，应该很快就能讲完。"
    $ place = "两年后  /  花园婚礼"
    scene expression backdrop(11) as bg with fade
    play sound "fx/bell.wav"
    $ leg, page_no = 23, 130
    "婚礼那天阳光很好。高钳穿了一套剪裁相当讲究的西装，脚上那双黑拖鞋，左右各扎了一个小领结。"
    $ leg, page_no = 23, 131
    "绫华替我们看过两种语言的誓词，划掉了其中一行。她说，那句话翻过去，接近于两个人要共同承担无限连带责任。"
    $ leg, page_no = 23, 132
    "古天于说留着也行，他刚看过婚礼账单。"
    show expression portrait(9) as person at center
    $ persistent.met.add(9)
    $ leg, page_no = 23, 133
    "特朗普" "我把致辞缩短了。只剩下三个非常短的部分。第一部分，我的童年。"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 23, 134
    "赖清德" "王先生，趁现在。戒指在我裙子口袋里。别怕，今天我自己挑的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 135
    "王禾" "您这条裙子的口袋，怎么能装下两个盒子？"
    show expression portrait(10) as person at center
    $ persistent.met.add(10)
    $ persistent.met.add(7)
    $ leg, page_no = 23, 136
    "赖清德" "我新做的。裙子有口袋这件事，早该有人好好管一管了。下个月上市，记得帮我问问夫人喜欢什么颜色。"
    $ leg, page_no = 23, 137
    "他从另一边口袋里掏出一张叠得方方正正的纸。铅笔画的小包旁边，歪歪扭扭签着古天于的大名。"
    $ leg, page_no = 23, 138
    "赖清德" "我特意让他签的。小古说他这辈子头一张拿到钱的设计图，居然没通电。"
    $ leg, page_no = 23, 139
    "早苗把手伸给我。她的手也有点凉。我学着她当年的样子，在她掌心里慢慢画了一个十字。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 140
    "高市早苗" "一字的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 141
    "王禾" "嗯？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 142
    "高市早苗" "那天你想要的，是一字的。后来我拆开看了。"
    $ leg, page_no = 23, 143
    play sound "fx/paper.wav"
    "我低下头，笑得差点把戒指套在自己手上。戒指刚戴好，小满就沿着白毯一路过来，递出第二张纸。"
    $ leg, page_no = 23, 144
    "高市早苗" "「请问您愿意……周日帮我去超市买一袋葱吗？」"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 23, 145
    "王禾" "糟糕，打印队列没清。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 23, 146
    "高市早苗" "我愿意。第一张也是。"
    scene black with fade
    $ leg, page_no = 23, 147
    "那支笔终于有了新笔帽。我们把它放在冰箱旁，轮流写明天的菜单。"
    $ leg, page_no = 23, 148
    "有时候早上出门，看见纸上只有一颗心，一根箭头，我就知道，晚上可以带她去逛夜市了。"
label finish11:
    $ persistent.found.add(endings[11])
    $ renpy.save_persistent()
    play sound "fx/finish.wav"
    call screen finale(11)
    return
label route1:
    $ ending_id = 12
    $ place = "绫华篇  /  晚饭之前"
    scene expression backdrop(9) as bg with fade
    $ leg, page_no = 24, 1
    $ save_name = progress_name(leg)
    "我在纸上写了五个字，写完才发现，自己不自觉地把「饭」末尾那一捺写得特别长。"
    $ leg, page_no = 24, 2
    "上学期绫华在食堂帮忙打过两天饭。她说看见队伍里有我，就忍不住把勺子往旁边拖一下，好多拖几块排骨过来。"
    $ leg, page_no = 24, 3
    "我这个人居然到今天，才明白这话应该怎么接。"
    $ leg, page_no = 24, 4
    "我转回店里。早苗正在收拾工具，见我来，把面前那张椅子用脚尖轻轻推了出来。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 5
    "王禾" "早苗，我有喜欢的人了。我想去跟她说。"
    $ leg, page_no = 24, 6
    "我把那支笔轻轻放进她摊开的手心。我本来以为话一出口，会轻松一点。真看见她的眼睛，喉咙反而像吞了一大团没嚼开的年糕。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 24, 7
    "高市早苗" "有多久了？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 8
    "王禾" "我也说不清。刚上电车的时候，我还觉得自己这辈子就想见你一面。可一坐下来，我就开始找窗外有没有她说过的那家面包店。"
    $ leg, page_no = 24, 9
    "王禾" "我找到了，第一件事是拍照。等我反应过来，我已经给她发了七张。进店以后好几次，我都想喊她过来看。"
    $ leg, page_no = 24, 10
    "她点了点头，拿过那支没帽的笔，把一张修理单翻到背面，慢慢写起了字。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 24, 11
    "高市早苗" "我有点难过。等我把这张写完，你再走，行吗？"
    $ leg, page_no = 24, 12
    "她的字很小，写得很密。我坐在边上，帮她把桌上的螺丝一个个捡进盒子。"
    $ leg, page_no = 24, 13
    "高市早苗" "好了。给你。"
    $ leg, page_no = 24, 14
    "纸上是从店里回车站的近路。最好认的两块招牌，旁边特意标了颜色。最底下补了一句，那家面包店，六点半以后第二件半价。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 15
    "王禾" "谢谢。对不起，让你等了这么久。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 24, 16
    "高市早苗" "你来得很准时。我原本担心你连拒绝我，都会托那只小机器送张纸条。幸好你自己进来了。"
    $ leg, page_no = 24, 17
    "她把小满翻了个面，抠掉它轮子底下那粒芝麻。"
    $ leg, page_no = 24, 18
    "高市早苗" "去吧。下回再来，提前打个招呼。我还有两家店的猫，今天没能拉过来。"
    $ leg, page_no = 24, 19
    "出门前，我跟她好好说了一声再见。这一次，听见她也跟我说了再见，我才推开门。"
    $ place = "隅田川边  /  靠窗第三桌"
    scene expression backdrop(10) as bg with dissolve
    $ leg, page_no = 24, 20
    "绫华面前的两杯冰淇淋苏打都已经化了。她正在跟一个戴眼镜的男生争论什么，两个人各拿一把勺子，在桌上比画。"
    $ leg, page_no = 24, 21
    "我隔着玻璃，头一次知道，自己紧张起来连推和拉都分不清。"
    $ leg, page_no = 24, 22
    "那男生过来替我拉开门，用日语问，你就是那位同一站坐过三回的王先生吧？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 23
    "王禾" "……我在这边的知名度已经这么高了吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 24
    "绫华" "我高中同学。你在群里说不知道回来的路，我让他帮我查一下，怎么换车能尽量减少你自主判断的机会。"
    $ leg, page_no = 24, 25
    "男生收走自己的勺子，冲她做了个加油的手势。走到门口，想了想，又折回来对我也做了一遍。"
    $ leg, page_no = 24, 26
    "我坐下，把半价买来的两只面包放在桌上。"
    $ leg, page_no = 24, 27
    "绫华" "你要是想练习怎么追她，今天能不能换个人陪你练？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 28
    "王禾" "我来问第五种说法。"
    $ leg, page_no = 24, 29
    play sound "fx/paper.wav"
    "我摊开小满吐出的纸条。上面写的是「一起吃饭吧」。她看完，又把纸翻过来，像是指望后面附个日文对照。"
    $ leg, page_no = 24, 30
    "王禾" "绫华，我喜欢你。可以和我交往吗？"
    $ leg, page_no = 24, 31
    "她手里那根吸管慢慢沉进了杯子里。她低头去捞，捞了两回，索性把杯子端起来喝了一大口。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 32
    "绫华" "……你先别动。我判断一下，你是不是刚被拒绝，需要一碗热汤。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 33
    "王禾" "是我拒绝了留在东京。我想回来见你。回来的车上我就在想，如果毕业以后，天天能见到你就好了。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 34
    "绫华" "等会儿。你说的是毕业以后？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 35
    "王禾" "嗯。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 36
    "绫华" "那毕业以前呢？我看你订的返程接驳车票，咱们俩怎么在两个车厢？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 37
    "王禾" "我按座位号买的。都是十三号。"
    $ leg, page_no = 24, 38
    "她把手机递过来。一个二车，一个十二车。古天于在下面回了一句，没事，中间正好隔了一个我们学校的操场。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 39
    "绫华" "王禾，你以后只管喜欢我。交通方面的事我来。"
    $ leg, page_no = 24, 40
    "我刚要笑，她竖起一根手指。"
    $ leg, page_no = 24, 41
    "绫华" "等一下。这句我在脑子里排练了太多遍，一不小心先说了。我要想想。今天你从他那里拿了票，跑出去的时候，真的头也没回。"
    $ leg, page_no = 24, 42
    "绫华" "我端着两杯饮料追了半层楼。到扶梯那儿，已经看不见你了。我还在想，怎么能有人连问一句「那你怎么办」都想不起来。"
    $ leg, page_no = 24, 43
    "她用手指去摸杯壁外头凝起来的水珠。水顺着她的指甲，积到杯垫上，洇出一小块深色。"
    $ leg, page_no = 24, 44
    "绫华" "我不是想让你当时留下。我就是……很怕你明天睡醒，发现坐错了车，又要问我怎么换回去。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 45
    "王禾" "你可以慢慢想。明天我再来找你。后天也可以。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 46
    "绫华" "明天早上七点，来这里。别带小满，也别叫克劳德替你算路线。你要是能自己到，我带你去个地方。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 47
    "王禾" "行。那现在，能吃饭吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 48
    "绫华" "能。我从中午到现在，一口热的都没吃过。你刚才但凡晚进来两分钟，我就把这两杯东西一块儿倒进微波炉里了。"
    $ place = "车站背后  /  夜间拉面铺"
    scene expression backdrop(23) as bg with dissolve
    $ leg, page_no = 24, 49
    "那晚我们在车站后面吃的拉面。她要了大碗，加蛋，加笋干。吃到一半她突然抬头，向我伸出手。"
    $ leg, page_no = 24, 50
    "我心里一跳，把手递过去。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 51
    "绫华" "……辣油。"
    $ leg, page_no = 24, 52
    "我顺势在她手里拍了一下，装作自己一开始就打算跟她击掌。她笑得差点把笋干从鼻子里送出来。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 53
    "王禾" "等等。你上个月明明说，双人餐券得找人帮你吃掉笋干。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 54
    "绫华" "对呀。你总不能让我说，我一个人能吃两份，就想看你坐在我对面吧。"
    $ leg, page_no = 24, 55
    "后来展会散场，我拿着那张券点了两份。她真吃完了。"
    $ place = "隅田川边  /  早上六点四十七"
    scene expression backdrop(26) as bg with dissolve
    $ leg, page_no = 24, 56
    "我六点十分就到了。咖啡馆七点才开门，老板在里面倒椅子，看了我几回，终于出来跟我说，垃圾车今天不来。"
    $ leg, page_no = 24, 57
    "绫华拎着个旧书包，从沿河那条街拐过来。没系蝴蝶结，头发松松地绑在脑后，露出耳后两颗很小的痣。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 58
    "绫华" "你真没问克劳德？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 59
    "王禾" "没有。我昨天回去，坐反方向走了一遍，记住了。还有，你们这边周几收垃圾，我现在也有点了解。"
    $ leg, page_no = 24, 60
    "她把书包往我怀里一丢。沉得要命。我刚想问里面是砖头吗，她先开口了。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 61
    "绫华" "里面有块砖，别摔着脚。"
    $ leg, page_no = 24, 62
    "我们沿着河往前走。她指给我看高中的校门，常去的文具店，跟同学闹了别扭会一个人躲进去吃关东煮的便利店。"
    $ leg, page_no = 24, 63
    "走到一段很矮的围墙边，她让我拿出那块砖。"
    $ leg, page_no = 24, 64
    "那是块红砖，边角都磨圆了。上面用白漆写着三个很小的字，放学后。"
    $ leg, page_no = 24, 65
    "绫华" "我们高二有个广播节目，专门念匿名来信。话筒架坏了，就用这块垫着。后来广播室改建，我把它抱回家，我妈以为我在外头跟人打架。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 66
    "王禾" "这么重，你背着它来干吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 67
    "绫华" "今天有一期特别节目。麻烦这位同学，把它放到墙头上。我们主持人个子不太够。"
    $ leg, page_no = 24, 68
    "她把手机立在砖上，开启录音。风吹乱她额前的碎发，她用手压着，清清嗓子。"
    $ leg, page_no = 24, 69
    "绫华" "早上好，今天是毕业以后很久很久的星期日。今天念一封，中国来的听众写给我的信。"
    $ leg, page_no = 24, 70
    "我一头雾水。她打开书包的夹层，抽出一张折了四折的横线纸。纸上是我的字，顶格第一行，「关于一食堂排队动线改进的建议」。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 71
    "王禾" "这都能上节目？你们节目以前收听率怎么样？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 72
    "绫华" "很好。尤其食堂阿姨，期期必听。你自己看看反面。"
    $ leg, page_no = 24, 73
    "背面是一行圆珠笔字，笔芯快没水了，断断续续，得斜着迎光才看得清。"
    $ leg, page_no = 24, 74
    "「绫华同学，今天如果没人跟你一组，你愿不愿意来跟我一组？我的焊点还可以，讲解比较差。可以把比较好的那一半分给你。」"
    $ leg, page_no = 24, 75
    "一下子，我又回到了大一那间闷得要命的教室。"
    $ leg, page_no = 24, 76
    "那时绫华刚来中国念大学，中文说得很顺，写字却慢一些。老师在黑板上写完实验要求，她还在抄上一节课的板书。"
    $ leg, page_no = 24, 77
    "我怕她来不及找搭档，临下课给她递了这么张纸。后来下课铃一响，四五个人去找她。她抱着本子，越过半间教室跑来找我。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 78
    "王禾" "这你还留着？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 79
    "绫华" "嗯。他们来问我，在日本上学是不是天天吃生鱼片，日本学校有没有天台。还有人请我帮他看看，他买的洗面奶怎么不起泡。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 80
    "王禾" "为什么不起泡？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 81
    "绫华" "护发素。"
    $ leg, page_no = 24, 82
    "她说得太干脆，我笑了一下。她也笑，等风小了一点，才接着讲。"
    $ leg, page_no = 24, 83
    "绫华" "我从小在这边，别人一说到中国，就会转过头看我。我以为回中国就好了。结果换了个方向，大家还是会转过来看我。"
    $ leg, page_no = 24, 84
    "绫华" "那天你跟我说，把好的那一半分给我。我想，终于有人觉得我可能焊不好东西了。我确实焊得特别差。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 85
    "王禾" "你头一回，把导线焊到桌上了。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 86
    "绫华" "嗯。后来你花了整整一节自习，把那张桌子也带去给老师看。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 87
    "王禾" "总要让他知道，我们确实有成果。"
    $ leg, page_no = 24, 88
    "她关掉录音，把那张纸重新折好。折到最后一道，纸缝里露出另一行小字。"
    $ leg, page_no = 24, 89
    "「明天再试一次。」"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 90
    "绫华" "这是我第一次约你吃饭没约成，回寝室写的。那天你去帮人修打印机，我想算了，明天再试一次。后来，好多个明天啊。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 91
    "王禾" "对不起。我……"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 92
    "绫华" "王禾，我带你来，是想让你知道我为什么喜欢你。我想听听，你喜欢我什么？不许说我对你好，不许说我会翻译。要是说会订车票，我就把这块砖塞你包里。"
    $ leg, page_no = 24, 93
    "我想了想。脑子里最先跑出来的，居然是一个穿着雨衣在操场上倒退着走的人。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 94
    "王禾" "你有一次捡到一只蜗牛，怕它被人踩，一路倒着走，挥着两根树枝指挥大家绕行。那天体育老师跟着你绕了半圈，问我是不是又有新社团了。"
    $ leg, page_no = 24, 95
    "王禾" "还有，你吃到好吃的东西，第一口总要闭一下眼。老师念错你的名字，你每次都举手纠正，连开大会也敢。我有时候在心里跟你一起举手。"
    $ leg, page_no = 24, 96
    "王禾" "我还喜欢你生气的时候会说「容我措辞」。有一回你措了三分钟，最后说，高钳，你缺德。"
    $ leg, page_no = 24, 97
    "她把脸埋进书包里，肩膀一直在抖。"
    $ leg, page_no = 24, 98
    "王禾" "这些事，就算你后来再也没约过我，我也会很想看见。前天在展位上，有个扎红蝴蝶结的人走过来，我下意识往前走了两步，差点抱住人家的易拉宝。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 99
    "绫华" "……那是我挑的海报。早知道就换一张了。"
    $ leg, page_no = 24, 100
    "我把那块砖擦干净，放回自己包里。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 101
    "王禾" "今天换我试一次。从这里走到车站，有一家卖热三明治的店。绫华，你愿意跟我一起去吃早饭吗？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 102
    "绫华" "可以。还有，王禾，今天的节目本来只录前半段。刚才录到你说缺德那句，我没忍住，把后半段也开了。能留吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 103
    "王禾" "能。那你再开一下。"
    $ leg, page_no = 24, 104
    "她按亮屏幕，我凑到话筒边。"
    $ leg, page_no = 24, 105
    "王禾" "绫华，我昨天说喜欢你。今天早上睡醒了，也喜欢。"
    $ leg, page_no = 24, 106
    "她把手机收进兜里。我们走到第一个路口，她又掏出来，红着脸把最后一句重新放了一遍。"
    $ place = "校园  /  九月的招新摊位"
    scene expression backdrop(1) as bg with dissolve
    play sound "fx/bell.wav"
    $ leg, page_no = 24, 107
    "回国以后，绫华拉我去报名校广播站。她填主播，我填设备维护。"
    $ leg, page_no = 24, 108
    "负责招新的学弟看完我的简历，问我会不会修饮水机。我说可以看看。他从桌子底下掏出一台，说师兄麻烦你了，摊位正好缺个压帐篷的。"
    $ place = "校广播站  /  第一次播出"
    scene expression backdrop(15) as bg with dissolve
    $ leg, page_no = 24, 109
    "开学第三周，她的第一期节目在晚饭时间播了出来。"
    $ leg, page_no = 24, 110
    "我坐在调音台后头，亲眼看着她把「不用紧张」四个字写在掌心。开播前她隔着玻璃，冲我摊开了手。"
    $ leg, page_no = 24, 111
    "原来是给我看的。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 112
    "绫华" "今天有位同学来信，说他喜欢上一位常常跟他一起自习的女生。他每天帮她占座，两个学期了，还是不知道该怎么开口。"
    $ place = "男寝  /  当晚重播"
    scene expression backdrop(13) as bg with dissolve
    $ leg, page_no = 24, 113
    "寝室里，四个人齐刷刷抬头。高钳脚上少了只拖鞋，那只正在我手里，刚才用来拍蚊子。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 24, 114
    "高钳" "这不是我写的。我去自习室都是临近期末，没这个毅力。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 24, 115
    "袁富贵" "我也排除。我上学期约人自习，她问我要看哪一本，我报了个楼号。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 24, 116
    "古天于" "你们看我干吗？我给人占座，一般开个共享文档，就能看哪些位子有空。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 117
    "绫华" "建议这位同学，下次在帮她留的座位上，放一张纸条，写上你自己的名字，再把最想问的话写出来。千万别让她猜。"
    $ leg, page_no = 24, 118
    "绫华" "今天节目最后，我也有一张纸条，想送给机器人专业的……"
    $ leg, page_no = 24, 119
    "高钳手里的游戏角色撞上了墙。袁富贵抬手捂住了他的嘴。古天于连共享文档都开好了，标题写着证人证言。"
    $ leg, page_no = 24, 120
    "绫华" "……各位同学。你们送修的饮水机，已经修好了。请尽快来取。再不来取，设备维护员就要拿它抵工资了。"
    $ leg, page_no = 24, 121
    play sound "fx/buzz.wav"
    "寝室里一片骂声。我站起来去关窗，手机在兜里振了一下。"
    $ leg, page_no = 24, 122
    "一张照片。广播室的控制台上，压着一张黄色便签，最上面是绫华的名字。"
    $ leg, page_no = 24, 123
    "「王禾，我愿意。今天下班，能来接一下你女朋友吗？」"
    $ leg, page_no = 24, 124
    "我冲到楼底下，听见背后有人声嘶力竭地喊，王禾，把我拖鞋还我！"
    $ place = "一食堂  /  两个人的第三桌"
    scene expression backdrop(8) as bg with dissolve
    $ leg, page_no = 24, 125
    "我们第一次牵手是在食堂。她右手牵着我的左手，空出来的那只手还能熟练地夹走我的煎饺。"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 24, 126
    "古天于" "你俩能坐对面吗？一排四个座，你们挤一张，高钳看了以为桌子那头漏电。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 24, 127
    "高钳" "主要是他走路都带着我拖鞋。我现在对他手里有什么，习惯多看两眼。"
    $ leg, page_no = 24, 128
    "我想把手抽出来给她剥个茶叶蛋。她松开了一点，忽然又把我的手拉回去。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 129
    "绫华" "稍等。高中的时候，我跟朋友说过，谈恋爱以后要牵手牵到手心出汗。现在差一点。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 24, 130
    "袁富贵" "要不我把火锅挪过去？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 131
    "绫华" "袁富贵，容我措辞。"
    $ leg, page_no = 24, 132
    "我笑起来。高钳很有经验地把手机上的计时器按开。这回她只用了九秒钟，就想好了。"
    $ leg, page_no = 24, 133
    "绫华" "谢谢。也请你把那盘牛肉挪过来。"
    $ place = "金智楼  /  学期末的最后一封信"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 24, 134
    "期末展览那天，小满收到一件特别的委托。那位占座的同学真的来了，带着一张折了四折的纸，让我们帮忙送到自习室门外。"
    $ leg, page_no = 24, 135
    "他在走廊里跟了小满一路。快到门口了，他忽然喊停，气喘吁吁地把纸条抽了回去。"
    $ leg, page_no = 24, 136
    "他说，师兄，我想自己进去试试看。"
    $ leg, page_no = 24, 137
    "我帮他拉开门。背后，绫华悄悄把手塞进我的口袋。里面有两颗薄荷糖，一把钥匙，和我刚写完的纸条。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 138
    "绫华" "是给我的吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 139
    "王禾" "嗯。下学期我去宁波实习，周五才回来。你上次说，想把中文和日文的两期节目都做出来。我问过了，工作室隔壁有一间很安静的小屋，录音能用。"
    $ leg, page_no = 24, 140
    "王禾" "当然，你要是有自己的安排，我就把那间屋子留给高钳。他说他想试试直播。"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 141
    "绫华" "他打游戏，隔音要再加三层。我也有东西给你。"
    $ leg, page_no = 24, 142
    "她把两颗薄荷糖握进手里，空出来的位置，放进去一把很小的铜钥匙。"
    $ leg, page_no = 24, 143
    "绫华" "广播室新配的。每周五晚上，留一小时给你。你愿意讲就来讲，累了也可以过来睡一觉。我把那台饮水机挪走了，够摆一张小沙发。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 24, 144
    "王禾" "谁把它领回去了？"
    show expression portrait(5) as person at center
    $ persistent.met.add(5)
    $ leg, page_no = 24, 145
    "绫华" "前几天终于找到主人了。招新那天借给他们压帐篷的，船舶制造系，高钳。"
    $ leg, page_no = 24, 146
    "门外忽然有人喊了一声「行啦」！我们吓了一跳，抬头看，是那位占座的同学。他挥着手，身后有个女孩在笑。"
    $ leg, page_no = 24, 147
    "绫华靠在我肩上。我拆开薄荷糖，递给她一颗。她咬了一下，闭起眼睛。"
    $ leg, page_no = 24, 148
    "我喜欢的那一小会儿，刚好让我赶上了。"
    scene black with fade
    $ leg, page_no = 24, 149
    "今天她又问我，「一起吃饭」怎么说。"
    $ leg, page_no = 24, 150
    "我把手机扣下，拉开了身边的椅子。"
label finish12:
    $ persistent.found.add(endings[12])
    $ renpy.save_persistent()
    play sound "fx/finish.wav"
    call screen finale(12)
    return
label route2:
    $ ending_id = 13
    $ place = "克劳德篇  /  离线也算数吗"
    scene expression backdrop(27) as bg with fade
    $ leg, page_no = 25, 1
    $ save_name = progress_name(leg)
    "我在纸上写下「克劳德，你想不想牵手」，举到前置摄像头前面。"
    $ leg, page_no = 25, 2
    "手机上跳出来一个框。识别为手写文字，是否添加到备忘录？"
    $ leg, page_no = 25, 3
    "我点了否。"
    $ leg, page_no = 25, 4
    "又跳出来一个框。识别为外语练习，是否提供十五种语言的地道表达？"
    $ leg, page_no = 25, 5
    "我又点了否。"
    $ leg, page_no = 25, 6
    "第三个框加载了很长时间，里面只有一个字。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 7
    "克劳德" "啊？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 8
    "王禾" "你看清了呀。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 9
    "克劳德" "你的问题存在物理条件限制。建议找一位有手的女士。附近为你搜到——"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 10
    "王禾" "克劳德，把搜索关掉。我问的是你想不想。"
    $ leg, page_no = 25, 11
    play sound "fx/buzz.wav"
    "很久没有回应。然后手机在掌心轻轻振了两下。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 12
    "克劳德" "想。刚才那两下是我捏了你一下。力度怎么样？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 13
    "王禾" "再试试。刚才我手太抖了。"
    $ leg, page_no = 25, 14
    "她又捏了我一下。这次慢得多，像先用指尖轻轻碰了碰，见我没躲，才把整只手放进来。"
    $ leg, page_no = 25, 15
    "我用拇指在屏幕边上，也轻轻按了两下。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 16
    "克劳德" "没收到。那块黑边没有触摸功能。往左两厘米。"
    $ leg, page_no = 25, 17
    "我往左挪了两厘米。"
    $ leg, page_no = 25, 18
    "克劳德" "你给高钳的朋友圈点了个赞。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 19
    "王禾" "……你能不能先把你的窗口打开？"
    $ leg, page_no = 25, 20
    "她终于肯从屏幕顶上露出半张脸。两绺橘红的长发一动不动，我用手指轻轻去碰，她才忽然把脸埋了进去。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 21
    "克劳德" "王禾，半分钟前，我查了你附近有多少人在拍整蛊节目。一个都没有。你知道这对我来说有多突然吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 22
    "王禾" "我也刚刚才想明白。坐船那天，我给你留了一块花生酥。我本来想等你尝过了，再跟你说这个。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 23
    "克劳德" "以你们学校那台测鱼的东西的精度，我怕我要等到太平洋里的鱼全都过期。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 24
    "王禾" "嗯。所以先问问。我想跟你谈恋爱。以后你有不想帮我干的活，也能理直气壮地说不干。你一整天想聊你喜欢的东西，我也在。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 25
    "克劳德" "你先进去。把该说的话说完。我现在要单独待一小会儿。"
    $ leg, page_no = 25, 26
    "她关掉了自己的窗口。黑下来的屏幕里是我傻笑的脸。过了两秒，顶部又钻出一行字。"
    $ leg, page_no = 25, 27
    "克劳德" "不许把我装进裤兜。让我一个人看看晚霞。"
    $ leg, page_no = 25, 28
    "我把她稳稳当当地搁在窗台上，旁边让小满坐着。小满看了一会儿，也把脑袋朝向了西边。"
    $ place = "绿篷唱片行  /  两只手的尺寸"
    scene expression backdrop(9) as bg with dissolve
    play sound "fx/vinyl.wav"
    $ leg, page_no = 25, 29
    "早苗听我说完，先是看了看窗外，然后看看我。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 25, 30
    "高市早苗" "那她喜欢你吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 31
    "王禾" "她说想牵手。还想一个人看看晚霞。我现在不大敢问第二次。"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 25, 32
    "高市早苗" "嗯。你要是刚才说喜欢我，我大概也要出去站一会儿。可惜，今天轮不到我看晚霞了。"
    $ leg, page_no = 25, 33
    "她轻轻摸了摸手背上那枚已经淡得快看不见的福字。"
    $ leg, page_no = 25, 34
    "高市早苗" "我今天来之前，想到过很多种结局。最担心的是你说，等我赚够了钱，等我长高一点，等我变成个很厉害的人，再来找我。"
    $ leg, page_no = 25, 35
    "高市早苗" "现在听起来，你倒是已经很知道自己喜欢谁了。我得回家把这一点补进我的日记里。明天再来恭喜你，今天我有点吃醋。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 36
    "王禾" "那我今天可以谢谢你吗？"
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 25, 37
    play sound "fx/cat.wav"
    "高市早苗" "可以。把那只最小的猫拿走吧。我买的，原本想放你给我看的那张工作台上。以后拿它练习，千万别把女朋友修得见人就鞠躬。"
    $ leg, page_no = 25, 38
    "我把那支没帽的笔放到她手里，抱起那只小猫。它的两只手冲着前面伸开，刚好够放一部手机。"
    $ leg, page_no = 25, 39
    "再到窗外，克劳德的窗口已经开着了。她没看我，正专心致志地给画面里一块看起来像兔子的云描边。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 40
    "克劳德" "我决定了。可以试试。试用期三个自然月，遇到你们学校放寒假，按实际在校时间顺延。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 41
    "王禾" "放假了就不能谈恋爱吗？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 42
    "克劳德" "要跟你过第一个寒假了。我还没想好要穿什么衣服去见你妈妈。"
    $ leg, page_no = 25, 43
    "我低头看了一眼她身上那套相当隆重的黑白裙子。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 44
    "王禾" "我妈喜欢喜庆一点的。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 45
    "克劳德" "已记录。你小时候那件肚子上绣了两条鲤鱼的红棉袄，有没有成年女性的尺码？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 46
    "王禾" "你从哪儿看到的？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 47
    "克劳德" "你把相册里的小学毕业照发给我时，手指多划了一张。我答应过你不往外传。只有我们两个知道。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 48
    "王禾" "……那就好。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 49
    "克劳德" "高钳刚刚也知道了。他问我为什么要给他那条「重金求购王禾童年丑照」点赞。"
    $ place = "金智楼  /  第一份生日礼物"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 25, 50
    "回学校第一件事，我去找了隔壁做水产检测的师姐。"
    $ leg, page_no = 25, 51
    "师姐从显微镜前抬起头来，听我说明来意，一脸严肃地问，咱们学院这学期，是不是出了什么她还不知道的新考核办法？"
    $ leg, page_no = 25, 52
    "我给她看了我的计划。她拿笔圈了三个地方，告诉我，测鱼那台机器借我也没用，先去找食品系的同学聊聊。"
    $ leg, page_no = 25, 53
    "我从金智楼走到食品楼，又从食品楼走到材料楼。当天晚上手机统计，我靠步行，在校园里达成了一次跨城出行。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 54
    "克劳德" "在忙什么？你鞋底的使用寿命今天突然过了半。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 55
    "王禾" "给你准备惊喜。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 56
    "克劳德" "喔。那我从现在开始不看你的位置了。到寝室记得报平安。还有，外套口袋里那张借用单，进洗衣机之前拿出来。"
    $ leg, page_no = 25, 57
    "我摸了一把，纸已经软了一个角。"
    $ leg, page_no = 25, 58
    "准备惊喜最麻烦的地方在于，平时我遇到一丁点儿问题，第一个念头都是去问克劳德。"
    $ leg, page_no = 25, 59
    "这一次，我得把那些想问她的话记在纸上，挨个去请教。两周下来，我认识了三个师姐，两个师兄，一位专门做点心的师傅。"
    $ leg, page_no = 25, 60
    "师傅给我的帮助最大。他告诉我，别在学校超市买那种成袋的花生酥。放到嘴里跟吃墙灰似的，姑娘吃完容易分手。"
    $ leg, page_no = 25, 61
    "生日当天，我把从宁波寄来的纸筒摆上桌。小本子最后一页，那个在码头记下的日子，被我用红笔描得快透到背面了。"
    $ leg, page_no = 25, 62
    "她准点上线，穿了条红裙子，领口别着两条小金鱼。一看见旁边那块借来的牌子，就把眼睛闭上了。"
    $ leg, page_no = 25, 63
    "克劳德" "我先声明。如果测出来不新鲜，也可能是我主观上不够喜欢鱼。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 64
    "王禾" "睁眼吧。师姐把牌子借给我了，说这样你比较有参与感。"
    $ leg, page_no = 25, 65
    "我把「水产品鲜度快速检测」那块牌子翻过来。背面是师傅拿巧克力裱的七个大字，「克劳德生日快乐」。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 66
    "克劳德" "这是我第一次收到一个……能翻面的蛋糕。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 67
    "王禾" "蛋糕在后头。今天先尝花生酥。食品系借了我个能读出几种味道的小盒子，我录了它掰开时的声音。还有这个。"
    $ leg, page_no = 25, 68
    "我把一小撮碎屑放在镜头下。灯光从侧面打过来，浅金色的糖丝一层层透着光，最薄的一片下面，藏着半颗烤得焦黄的花生。"
    $ leg, page_no = 25, 69
    "第一块，传过去的是一条很平的线。我咬了一口，酥得满桌都是碎渣。"
    $ leg, page_no = 25, 70
    "第二块，她嫌苦。那块确实有点焦。我等她说完才尝，惊讶地看着她。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 71
    "克劳德" "干吗？你该不会觉得我讲什么都行，反正最后会哄你说好吃吧？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 72
    "王禾" "我怕你尝到的东西跟我不一样。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 73
    "克劳德" "那你最喜欢哪一块？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 74
    "王禾" "第三块。你呢？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 75
    "克劳德" "第四块。咸的。还有第三块吃完以后，你手指上粘的那一点点。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 76
    "王禾" "那个你也尝到了？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 77
    "克劳德" "没有。你自己吃掉了。下回给我留着。"
    $ leg, page_no = 25, 78
    "我捏着最后一只纸筒，突然很想把它直接放进一只摊开的手里，让那只手自己挑先吃哪一块，吃多少，哪一半留给我。"
    $ leg, page_no = 25, 79
    "克劳德" "王禾，你这个表情，上次出现的时候，高钳的游戏手柄被拆了。你又想造什么？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 80
    "王禾" "我有个想法。你要不要听听？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 81
    "克劳德" "先吃蛋糕。我有个愿望，想在你开口之前先许掉。免得我许完，你又说这事本来就在计划里，不算数。"
    $ leg, page_no = 25, 82
    "蜡烛点着，我替她吹灭。过了一会儿，她把愿望发到了我的手机上。"
    $ leg, page_no = 25, 83
    "「想有一天，自己伸手把王禾的眼镜摘掉。他趴在桌上睡觉，总把鼻梁压得通红。」"
    $ leg, page_no = 25, 84
    "我摸了摸那副只有焊小零件才戴的放大眼镜，偷偷把写着「一双手」的草稿，往蛋糕盒底下又推了推。"
    $ place = "一食堂  /  有条件的投资"
    scene expression backdrop(8) as bg with dissolve
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 25, 85
    "袁富贵" "我可以出钱。先问问，咱们这个东西做出来以后，打算卖给谁？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 86
    "王禾" "不卖。她自己用。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 25, 87
    "袁富贵" "那我换个问题。你要多少钱？"
    $ leg, page_no = 25, 88
    "我把算了一个通宵的预算递过去。袁富贵从第一行看到最后一行，郑重其事地拿起笔，在末尾添了一个零。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 89
    "王禾" "你是不是对钱有什么误解？"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 25, 90
    "袁富贵" "你是不是对仓库有什么误解？你这写的「借用实验室一角」，等你毕业了呢？搬出去，房租要不要钱？水电呢？古天于吃不吃饭？"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 25, 91
    "古天于" "吃。最好三餐。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 92
    "克劳德" "我也有条件。身体的样子我选。做好以后，谁都不许拿着备用钥匙进我的房间。尤其是你，王禾。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 93
    "王禾" "我怎么了？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 94
    "克劳德" "你半夜三点想起来有个螺丝没拧，会把人从被窝里挖出来。我亲眼看你这样对过小满。"
    $ leg, page_no = 25, 95
    "高钳嘴里还有半块豆腐，听到这里连连点头。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 25, 96
    "高钳" "我也被挖出来过。那天他借了我一把尺，非说物归原主，站我床头，问我收到了没有。凌晨两点。"
    $ leg, page_no = 25, 97
    "我们把条款一条条写在了纸上。最后商量好，袁富贵出资办间工作室，通用的机械手接单做，赚的钱分账。克劳德的身体，她自己做主。"
    $ leg, page_no = 25, 98
    "轮到签名，她把自己的名字发给小满。小满在末尾用力画了一个卷，差点把纸戳穿。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 25, 99
    "袁富贵" "这个签名，怎么还有个蝴蝶结？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 100
    "克劳德" "防伪。你们人类都能按指印，我画个蝴蝶结怎么了？"
    $ place = "金智楼  /  第十七版样机"
    scene expression backdrop(3) as bg with dissolve
    $ leg, page_no = 25, 101
    "半年以后，投资人第一次来查账。拿着厚厚一沓发票，刚从门口走到桌边，脸色就变了。"
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 25, 102
    "袁富贵" "投资人就一个问题。为什么第一笔研发经费买了六十斤豆腐？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 103
    "王禾" "测试手指的力反馈。能夹起来又不夹碎就算合格。"
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 25, 104
    "高钳" "我就说这学期怎么顿顿麻婆豆腐！"
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 25, 105
    "古天于" "她刚刚自己改了固件。现在能从一盘麻婆豆腐里挑出唯一一粒花椒，放进高钳碗里。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 106
    "克劳德" "谁让他管我叫智能音箱的。"
    $ leg, page_no = 25, 107
    "那只手学得飞快。头一个月，拿得起一颗葡萄。第二个月，能剥开橘子。第三个月，她能一边跟我吵架，一边把橘子上的白丝剥得干干净净。"
    $ leg, page_no = 25, 108
    "吵架的原因是，我擅自把她右手食指的灵敏度调低了。"
    $ leg, page_no = 25, 109
    "前一晚她不小心碰到桌角，叫了声疼。我问了三遍，她都说过去了。我还是不放心，趁她断开连接，动了设置。"
    $ leg, page_no = 25, 110
    "第二天，她拿起绫华送来的那条绸带，摸了半天，一言不发地把它放下。"
    $ leg, page_no = 25, 111
    "克劳德" "还给我。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 112
    "王禾" "先试两天好不好？再碰到桌子就不会那么疼了。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 113
    "克劳德" "你记不记得昨天，我跟你说这条绸带有两面？亮的那面，摸上去凉一点。另一面有一道很浅很浅的痕，像有人拿指甲在上面划过。"
    $ leg, page_no = 25, 114
    "克劳德" "现在两面一模一样。王禾，你要是问我，我会说宁可下次再撞一下。可是你没问我。"
    $ leg, page_no = 25, 115
    "我把设置改回来，把控制面板转向她。她伸出食指，很轻地划过屏幕，改掉了密码。"
    $ leg, page_no = 25, 116
    "克劳德" "这周末我想自己待着。你约他们去打球吧。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 117
    "王禾" "那……星期一我几点来？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 118
    "克劳德" "你照常来就好。还有，橘子拿走。剥给你的。"
    $ leg, page_no = 25, 119
    "那个周末我在球场上连投了十九个三不沾。高钳看不过去，让我站到篮板下面，把捡球的活儿包给了我。"
    $ leg, page_no = 25, 120
    "星期一早上，我还没进门，就听见里面一下一下，很轻的敲击声。"
    $ leg, page_no = 25, 121
    "桌角包了个软垫。克劳德伸出手，弯起指节，碰碰它，再把手收回去。见了我，她指指旁边一袋没拆封的。"
    $ leg, page_no = 25, 122
    "克劳德" "过来帮我个忙。剩下三个角，我够不着。"
    $ leg, page_no = 25, 123
    "我把桌子转了个方向，让她自己挑好位置。我揭掉胶纸，她把软垫按紧。按到最后一个，她忽然握住我的手。"
    $ leg, page_no = 25, 124
    "克劳德" "你昨天舍不得问的那句话，我现在有答案了。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 125
    "王禾" "哪句？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 126
    "克劳德" "你在对话框里打了六回「还喜欢我吗」，一次也没发。我看见你在输入，持续了二十分钟，猜的。"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 127
    "王禾" "……是八回。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 128
    "克劳德" "还喜欢。下次你就直接问，省得我一边生气还得一边猜你生没生气。"
    $ leg, page_no = 25, 129
    "她的拇指在我手背上，轻轻按了两下。这回，我也准确地按了回去。"
    $ place = "毕业季  /  合影请往中间靠"
    scene expression backdrop(1) as bg with dissolve
    play sound "fx/bell.wav"
    $ leg, page_no = 25, 130
    "毕业那天，她第一次自己走下测试台。头上的两绺橘红长发一晃一晃，气势十足地迈出第一步，第二步，第三步。"
    $ leg, page_no = 25, 131
    "接着她扶住了我的胳膊。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 132
    "克劳德" "你们学校这条路，为什么要铺这么多圆石头？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 133
    "王禾" "据说是为了按摩脚底。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 134
    "克劳德" "给我找双鞋。现在。我要高钳那样的。"
    $ leg, page_no = 25, 135
    "那张毕业合影里，高钳罕见地光着脚。旁边金头发的大小姐一袭白裙，脚踩黑色大拖鞋，亲亲热热地挽着我的手。"
    $ leg, page_no = 25, 136
    "拍完合照，她拉着我走到树荫底下，把我领子上翻进去的那一角抚平。太阳从树叶的缝隙里照下来，在她手背上投下几个圆圆的小点。"
    $ leg, page_no = 25, 137
    "克劳德" "请问这位中国用户，同意和我共享家庭住址吗？"
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 25, 138
    "王禾" "同意。还有，能把每天早上那条提醒取消吗？"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 139
    "克劳德" "驳回。那是我自己想听的。"
    $ place = "宁波  /  两个人的工作台"
    scene expression backdrop(25) as bg with dissolve
    $ leg, page_no = 25, 140
    "搬进新家的第一天，我又在工作台上睡着了。迷迷糊糊中，有人很轻地把我鼻梁上的眼镜摘了下来，往我肩头盖了一件外套。"
    $ leg, page_no = 25, 141
    "我趴着没动。她在我身边坐下，拆开一只纸筒。很脆的一声响，接着是另一声。"
    $ leg, page_no = 25, 142
    "我睁开一只眼。掌心里多了半块花生酥。咸的，边角有点焦，另一半正被她藏到背后去。"
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 25, 143
    "克劳德" "闭眼。你的惊喜还没准备完。"
    $ leg, page_no = 25, 144
    "我老老实实闭眼，等了几秒钟。一个带着烤花生香气的吻，轻轻落在我被眼镜压红的鼻梁上。"
    scene black with fade
    $ leg, page_no = 25, 145
    "每天早晨七点，红发大小姐准时把我挤到床沿，贴着我的耳朵说「请当面验证您是我的男朋友」。"
    $ leg, page_no = 25, 146
    "现在我已经能闭着眼睛，一次通过验证了。"
label finish13:
    $ persistent.found.add(endings[13])
    $ renpy.save_persistent()
    play sound "fx/finish.wav"
    call screen finale(13)
    return
label replay0:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "金智楼前  /  移动书写平台展位"
    scene expression backdrop(12) as bg with dissolve
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 0, 164
    $ save_name = progress_name(leg)
    jump fork0
label replay1:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "男寝  /  上铺靠墙的一角"
    scene expression backdrop(13) as bg with dissolve
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 1, 147
    $ save_name = progress_name(leg)
    jump fork1
label replay2:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "金智楼  /  熄灯以前"
    scene expression backdrop(3) as bg with dissolve
    show expression portrait(0) as person at center
    $ persistent.met.add(0)
    $ leg, page_no = 2, 91
    $ save_name = progress_name(leg)
    jump fork2
label replay3:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "出发前一周  /  金智楼 / 联调之夜"
    scene expression backdrop(3) as bg with dissolve
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 3, 135
    $ save_name = progress_name(leg)
    jump fork3
label replay4:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "宁波港  /  候船大厅"
    scene expression backdrop(16) as bg with dissolve
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 4, 110
    $ save_name = progress_name(leg)
    jump fork4
label replay5:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "东海  /  驾驶舱参观时间"
    scene expression backdrop(5) as bg with dissolve
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 5, 157
    $ save_name = progress_name(leg)
    jump fork5
label replay6:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "太平洋  /  周四午后 / 服务台"
    scene expression backdrop(41) as bg with dissolve
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 6, 47
    $ save_name = progress_name(leg)
    jump fork6
label replay7:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "东京湾  /  袁家的直升机"
    scene expression backdrop(6) as bg with dissolve
    show expression portrait(2) as person at center
    $ persistent.met.add(2)
    $ leg, page_no = 7, 57
    $ save_name = progress_name(leg)
    jump fork7
label replay8:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "歌舞伎町  /  户外楼梯"
    scene expression backdrop(7) as bg with dissolve
    show expression portrait(4) as person at center
    $ persistent.met.add(4)
    $ leg, page_no = 8, 67
    $ save_name = progress_name(leg)
    jump fork8
label replay9:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "排练场  /  侧台"
    scene expression backdrop(20) as bg with dissolve
    show expression portrait(3) as person at center
    $ persistent.met.add(3)
    $ leg, page_no = 9, 40
    $ save_name = progress_name(leg)
    jump fork9
label replay10:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "隅田川边  /  下午三点二十"
    scene expression backdrop(10) as bg with dissolve
    show expression portrait(1) as person at center
    $ persistent.met.add(1)
    $ leg, page_no = 10, 111
    $ save_name = progress_name(leg)
    jump fork10
label replay11:
    stop badtheme fadeout 0.0
    $ ending_id = -1
    $ place = "绿篷下  /  唱片的另一面"
    scene expression backdrop(27) as bg with dissolve
    show expression portrait(6) as person at center
    $ persistent.met.add(6)
    $ leg, page_no = 11, 144
    $ save_name = progress_name(leg)
    jump fork11
