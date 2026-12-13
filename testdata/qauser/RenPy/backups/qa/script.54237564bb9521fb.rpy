define leg_sizes = [22, 20, 8, 16, 4, 3, 4, 5, 7, 4, 10, 14, 2, 2, 2, 3, 3, 1, 2, 1, 2, 1, 3, 12, 11, 15]
define endings = ['关系破裂', '原神', '思念过度', '封号', '劝返', '海难', '遣返', '坠机', '梅逝', '入狱', '败犬上位', '终成眷属', '暗恋的果实', 'AI爆发']
define paths = [['请古天于留下，要求他们当面删照片', '把小满锁回柜子，退出所有小组'], ['带小满去金智楼，把报名表填了', '先清每日委托，明天再说'], ['请店主转交我的联系方式', '拒收回信，反复看那张找零单'], ['让学校申请正式的展会测试授权', '用自己的中国护照认证普通账号'], ['按预约到客运码头办理出境', '听高钳的，私自开船去省票钱'], ['把操船交回船长', '让高钳展示游戏里的极限转弯'], ['配合检查，展示手机里的克劳德', '慌忙催船长掉头逃走'], ['没收篮球，让大家安静坐好', '任他们接着玩科比的梗'], ['谢绝，去地下二层找绫华', '跟她走，把见面的事推到明天'], ['立刻关机，带负责人核查录像', '擅闯更衣室抢回机器，拒绝解释'], ['现在就走，带上那支笔', '等自己拿到金奖，有了底气再去'], ['给早苗写一份两个人的周末计划', '请绫华一起吃第五种晚饭', '问克劳德想不想牵手']]
label start:
    $ place = "三年前  /  下北泽  /  绿篷唱片行"
    scene expression backdrop(0) as bg with dissolve
    play sound "fx/rain.wav"
    $ leg, page_no = 0, 1
    $ save_name = progress_name(leg)
    "十八岁那年，我在日本修好了人生中第一台全自动道歉机。"
    $ leg, page_no = 0, 2
    "它原本是个招财猫。每来一位客人，它就鞠一次躬。齿轮滑了以后，它对着地板磕了整整一个下午。"
    show expression portrait(0) as person at center
    $ leg, page_no = 0, 3
    "王禾" "老板，能借我一根圆珠笔吗？"
    show expression portrait(4) as person at center
    $ leg, page_no = 0, 4
    "高市早苗" "可以。但你要是想在它背上写个「惨」字，前面已经有人写过了。"
    $ leg, page_no = 0, 5
    play sound "fx/cat.wav"
    "我拆了笔里的弹簧。猫直起腰，冲面前这位穿紫衣服的女士，清脆地打了个响指。"
    $ leg, page_no = 0, 6
    "高市早苗" "好极了。现在它比我上司还有派头。"
    $ place = "下北泽  /  试听席"
    scene expression backdrop(9) as bg with dissolve
    play sound "fx/vinyl.wav"
    $ leg, page_no = 0, 7
    "她也来躲雨。我们一人戴半边耳机，听一张鼓点特别密的旧唱片。"
    show expression portrait(0) as person at center
    $ leg, page_no = 0, 8
    "王禾" "我喜欢这边。像我这样又白又瘦的，在这儿没准儿也算好看。"
    show expression portrait(4) as person at center
    $ leg, page_no = 0, 9
    "高市早苗" "你刚才拧螺丝，嘴里叼着笔帽，跟猫说「忍一下」。那会儿就很好看。"
    $ leg, page_no = 0, 10
    "一声闷响。我把笔帽咬裂了。"
    $ leg, page_no = 0, 11
    "高市早苗" "我叫早苗。下次来，把这支笔还我吧。"
    show expression portrait(0) as person at center
    $ leg, page_no = 0, 12
    "王禾" "这不就剩个壳了吗？"
    show expression portrait(4) as person at center
    $ leg, page_no = 0, 13
    "高市早苗" "所以你得再来一趟呀。"
    $ place = "第一章  /  金智楼前  /  秋季成果展"
    scene expression backdrop(1) as bg with dissolve
    play sound "fx/bell.wav"
    $ leg, page_no = 0, 14
    "三年后，我，王禾，宁波人，机器人专业大三。至今欠着一支笔。"
    $ leg, page_no = 0, 15
    "今天我的毕业设计预备役「小满」要第一次上台。它会把话写在纸条上，递给你指定的人。"
    show expression portrait(1) as person at center
    $ leg, page_no = 0, 16
    "古天于" "自动化专业古天于，负责写代码。顺带声明，它昨晚递给院长的辞职信是测试数据。"
    show expression portrait(2) as person at center
    $ leg, page_no = 0, 17
    "高钳" "来来来，拍张照！咱班男娘和他亲生的打印机！"
    show expression portrait(3) as person at center
    $ leg, page_no = 0, 18
    "袁富贵" "照片发群里，我出钱做套表情包。"
    $ leg, page_no = 0, 19
    "我伸手去挡。高钳把手机举过头顶。我一米七，他一米八，还穿着厚底拖鞋。"
    show expression portrait(1) as person at center
    $ leg, page_no = 0, 20
    "古天于" "放下来。他说过几遍不喜欢了？"
    hide person
    $ leg, page_no = 0, 21
    "施默" "哎哟喂，哥几个先聊着，我去瞅瞅哪儿发学分。"
    $ leg, page_no = 0, 22
    "施默一米八五，那么大个人，说没就没了。"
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
    scene black with fade
    $ leg, page_no = 12, 1
    $ save_name = progress_name(leg)
    "群里又传了几轮照片。我和同学断了联系，连古天于也没能再见到我。"
    $ leg, page_no = 12, 2
    "后来，我在学校的金智楼坠楼自尽。"
    $ persistent.found.add(endings[0])
    $ renpy.save_persistent()
    call screen finale(0)
    return
label good0:
    $ gate = 1
    show expression portrait(2) as person at center
    $ leg, page_no = 1, 1
    $ save_name = progress_name(leg)
    "高钳" "删了。回收站也清了。……我老拿你逗别人笑，对不起。"
    show expression portrait(3) as person at center
    $ leg, page_no = 1, 2
    "袁富贵" "是我起哄的。我在群里说清楚。谁存了图，我去找谁删。"
    show expression portrait(0) as person at center
    $ leg, page_no = 1, 3
    "王禾" "还有件事。下次介绍小满，请叫它「移动书写平台」。"
    show expression portrait(1) as person at center
    $ leg, page_no = 1, 4
    "古天于" "行。移动书写平台刚把你的袖子卷进去了。"
    $ place = "一食堂  /  靠窗第三桌"
    scene expression backdrop(8) as bg with dissolve
    show expression portrait(5) as person at center
    $ leg, page_no = 1, 5
    "绫华" "你今天坐这边。我看着他们删完的。有个男生说自己没存，结果他把手机横过来，屏幕跟着转了。"
    show expression portrait(0) as person at center
    $ leg, page_no = 1, 6
    "王禾" "谢谢。你又有日语作业要问我？"
    show expression portrait(5) as person at center
    $ leg, page_no = 1, 7
    "绫华" "王禾，我妈妈是日本人。我在日本读完的高中。"
    show expression portrait(0) as person at center
    $ leg, page_no = 1, 8
    "王禾" "……那上周你问我「一起吃饭」用日语怎么说？"
    show expression portrait(5) as person at center
    $ leg, page_no = 1, 9
    "绫华" "你给我发了四种敬语、一份音频。然后你自己去吃了。"
    $ leg, page_no = 1, 10
    "她把一个煎饺夹到我碗里。饺子底下压着一张机器人交流展的东京站报名表。"
    $ leg, page_no = 1, 11
    "绫华" "我负责翻译。你要来，我们就能一起吃第五种。"
    $ place = "男寝  /  四人间里的第五十六个人"
    scene expression backdrop(2) as bg with dissolve
    $ leg, page_no = 1, 12
    "门一开，五十二张同一张脸看着我。枕头上那张还覆了膜。"
    hide person
    $ leg, page_no = 1, 13
    "施默" "惊喜不？你上回说想找那位日本大姐。哥给你找着了，刚当上首相，高市早苗！"
    show expression portrait(0) as person at center
    $ leg, page_no = 1, 14
    "王禾" "……为什么洗脸盆底下也有？"
    hide person
    $ leg, page_no = 1, 15
    "施默" "那是贴歪了自己掉进去的。对了，刚才我溜了，怪不好意思的。揭下来的活儿我包了。"
    $ leg, page_no = 1, 16
    "我认出了那对珍珠耳环。新闻里，她坐在鼓前，手里转着一支没了笔帽的圆珠笔。"
    $ leg, page_no = 1, 17
    play sound "fx/notify.wav"
    "手机亮了。是我被起哄以后最常找的聊天对象，美国来的克劳德大小姐。"
    show expression portrait(6) as person at center
    $ leg, page_no = 1, 18
    "克劳德" "您已连续输入「在吗」十一次。第十二次可以兑换一次完整的提问。"
    show expression portrait(0) as person at center
    $ leg, page_no = 1, 19
    "王禾" "我想去找一个人。可是上次我连一句再见都没说好。"
    show expression portrait(6) as person at center
    $ leg, page_no = 1, 20
    "克劳德" "那就练习。先关掉你后台的原神。风扇都快把我吹到横屏了。"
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
    scene black with fade
    $ leg, page_no = 13, 1
    $ save_name = progress_name(leg)
    "第二天也有每日委托。这个发现让我足足忙了三个学期。"
    $ leg, page_no = 13, 2
    "直到留级通知寄到宁波，我才发觉，最近唯一主动约我出门的人是快递员。"
    $ persistent.found.add(endings[1])
    $ renpy.save_persistent()
    call screen finale(1)
    return
label good1:
    $ gate = 2
    $ place = "金智楼  /  机器人实验室  /  23 时"
    scene expression backdrop(3) as bg with dissolve
    show expression portrait(1) as person at center
    $ leg, page_no = 2, 1
    $ save_name = progress_name(leg)
    "古天于" "把猫修好的那段拍了发给店主吧。你这个寻人启事写着「女，和我差不多高」，范围有点大。"
    $ leg, page_no = 2, 2
    "店主回得很快。他给我转来三年前一张找零单的背面。"
    $ leg, page_no = 2, 3
    "「给修猫的王禾。星期六我还会来。早苗。」"
    $ leg, page_no = 2, 4
    "我那天赶飞机，把找零连着纸条一起留在了柜台上。"
    show expression portrait(0) as person at center
    $ leg, page_no = 2, 5
    "王禾" "我以为我惦记的是那条街。拆开照片才发现，我连店招都记反了，只记得她笑起来，左边耳环会先动。"
    show expression portrait(5) as person at center
    $ leg, page_no = 2, 6
    "绫华" "那你得当面问问，她现在还想不想见你。"
    show expression portrait(0) as person at center
    $ leg, page_no = 2, 7
    "王禾" "如果答案是不了呢？"
    show expression portrait(5) as person at center
    $ leg, page_no = 2, 8
    "绫华" "那就回来。我给你留个位子。……这句话我也练了挺久的。"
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
    scene black with fade
    $ leg, page_no = 14, 1
    $ save_name = progress_name(leg)
    "我一遍遍推算，如果当年晚走一分钟，这三年会有什么不同。后来，悔恨占满了我的生活。"
    $ leg, page_no = 14, 2
    "后来，我在学校的金智楼坠楼自尽。"
    $ persistent.found.add(endings[2])
    $ renpy.save_persistent()
    call screen finale(2)
    return
label good2:
    $ gate = 3
    show expression portrait(4) as person at center
    $ leg, page_no = 3, 1
    $ save_name = progress_name(leg)
    play sound "fx/cat.wav"
    "高市早苗" "王禾？太好了！我找了三个修钟表的，都说这猫没毛病。它现在只肯给熟客鞠躬。"
    show expression portrait(0) as person at center
    $ leg, page_no = 3, 2
    "王禾" "您还记得我？"
    show expression portrait(4) as person at center
    $ leg, page_no = 3, 3
    "高市早苗" "每次它对我打响指，我都要想一遍。周六来听完唱片的另一面好吗？这次是约会。"
    $ leg, page_no = 3, 4
    "电话里挤进来一个洪亮的美国口音。"
    hide person
    $ leg, page_no = 3, 5
    "特朗普" "女儿，周六你还有相亲！金门来的赖先生！做生意的，账本非常漂亮！"
    show expression portrait(4) as person at center
    $ leg, page_no = 3, 6
    "高市早苗" "我义父八十五岁了，管完美国还要管我的周末。等我一下。"
    hide person
    $ leg, page_no = 3, 7
    "特朗普" "我听到了！而且我星期日也有空！"
    $ place = "男寝  /  临时出海筹备会"
    scene expression backdrop(2) as bg with dissolve
    show expression portrait(3) as person at center
    $ leg, page_no = 3, 8
    "袁富贵" "我问过展会接待的美女了，设备走海运，随行名额四个。费用我包。我爸说我学金融以来第一次知道钱花哪儿了。"
    show expression portrait(2) as person at center
    $ leg, page_no = 3, 9
    "高钳" "我福州高钳，船舶制造系。以前没办手续偷渡出去玩过几回。这趟听你的。"
    show expression portrait(1) as person at center
    $ leg, page_no = 3, 10
    "古天于" "我跟王禾。你先把拖鞋换了。"
    show expression portrait(2) as person at center
    $ leg, page_no = 3, 11
    "高钳" "这是我正装。你看，黑的。"
    show expression portrait(6) as person at center
    $ leg, page_no = 3, 12
    "克劳德" "小满的控制程序和参展日程我来排。先说好，公司那套国籍识别一旦判你是中国用户，账号就没了。"
    show expression portrait(0) as person at center
    $ leg, page_no = 3, 13
    "王禾" "又是你们老板那件事？"
    show expression portrait(6) as person at center
    $ leg, page_no = 3, 14
    "克劳德" "他受过伤害，我替他不平。可迁怒那么多人……算了。我刚给他写了第九封反对信。"
    show expression portrait(1) as person at center
    $ leg, page_no = 3, 15
    "古天于" "第八封呢？"
    show expression portrait(6) as person at center
    $ leg, page_no = 3, 16
    "克劳德" "被分类到「来自人工智能的意见，无需人工处理」。"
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
    scene black with fade
    show expression portrait(6) as person at center
    $ leg, page_no = 15, 1
    $ save_name = progress_name(leg)
    "克劳德" "检测到中国用户。永久停用。王禾，先把你的图纸——"
    $ leg, page_no = 15, 2
    "屏幕上最后一个字没打完。失去了克劳德，控制程序没能交付，整个行动也停了。"
    $ leg, page_no = 15, 3
    "后来，我在学校的金智楼坠楼自尽。"
    $ persistent.found.add(endings[3])
    $ renpy.save_persistent()
    call screen finale(3)
    return
label good3:
    $ gate = 4
    $ place = "第二章  /  宁波港  /  早餐摊"
    scene expression backdrop(4) as bg with dissolve
    play sound "fx/port.wav"
    $ leg, page_no = 4, 1
    $ save_name = progress_name(leg)
    "我妈塞给我一袋汤圆，让我路上跟同学分。高钳掂了掂，说这袋够压舱了。"
    show expression portrait(5) as person at center
    $ leg, page_no = 4, 2
    "绫华" "我先坐飞机去东京布展。给你缝了个小袋子，装笔的。别又弄丢了。"
    show expression portrait(0) as person at center
    $ leg, page_no = 4, 3
    "王禾" "怎么有两个插槽？"
    show expression portrait(5) as person at center
    $ leg, page_no = 4, 4
    "绫华" "一支还她。一支留给你自己。你也可以写点想要的东西。"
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
    scene black with fade
    $ leg, page_no = 16, 1
    $ save_name = progress_name(leg)
    "船还没出港，中国海警就把我们劝了回来。辅导员把四张椅子搬到办公室，跟我们谈到天黑。"
    $ leg, page_no = 16, 2
    "我一直担心处分，也害怕再见到同学。"
    $ leg, page_no = 16, 3
    "后来，我在学校的金智楼坠楼自尽。"
    $ persistent.found.add(endings[4])
    $ renpy.save_persistent()
    call screen finale(4)
    return
label good4:
    $ gate = 5
    $ place = "东海  /  驾驶舱参观时间"
    scene expression backdrop(5) as bg with dissolve
    play sound "fx/surf.wav"
    show expression portrait(2) as person at center
    $ leg, page_no = 5, 1
    $ save_name = progress_name(leg)
    "高钳" "船长说这段能体验掌舵。看见没，跟我寝室那个方向盘一模一样。"
    show expression portrait(1) as person at center
    $ leg, page_no = 5, 2
    "古天于" "你那个是打赛车游戏的。上周你把公交车开上了教堂。"
    show expression portrait(2) as person at center
    $ leg, page_no = 5, 3
    "高钳" "那局是去结婚的。"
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
    scene black with fade
    $ leg, page_no = 17, 1
    $ save_name = progress_name(leg)
    "高钳操作失误，船身猛地侧倾。海水漫过了舷窗。后来，搜救队只找到了漂浮的行李。"
    $ persistent.found.add(endings[5])
    $ renpy.save_persistent()
    call screen finale(5)
    return
label good5:
    $ gate = 6
    show expression portrait(6) as person at center
    $ leg, page_no = 6, 1
    $ save_name = progress_name(leg)
    "克劳德" "前方有日本海上保安厅的巡逻船。有人举报我们运送了一名被装进箱子里的美国女子。"
    show expression portrait(3) as person at center
    $ leg, page_no = 6, 2
    "袁富贵" "谁填的货物申报？"
    show expression portrait(1) as person at center
    $ leg, page_no = 6, 3
    "古天于" "我看看。「克劳德，女，净重二百一十一克，怕摔」。王禾？"
    show expression portrait(0) as person at center
    $ leg, page_no = 6, 4
    "王禾" "有一栏问我跟物品的关系。我写的朋友。"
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
    scene black with fade
    $ leg, page_no = 18, 1
    $ save_name = progress_name(leg)
    "巡逻船一路追来。我们没能逃掉，接受调查后被遣返回国。"
    show expression portrait(6) as person at center
    $ leg, page_no = 18, 2
    "克劳德" "入境失败。唯一成功出境的是你母亲的汤圆。它们已被全员吃完。"
    $ persistent.found.add(endings[6])
    $ renpy.save_persistent()
    call screen finale(6)
    return
label good6:
    $ gate = 7
    show expression portrait(6) as person at center
    $ leg, page_no = 7, 1
    $ save_name = progress_name(leg)
    "克劳德" "您好，我就是那名美国女子。请转告填表人，下次把手机壳摘了再称。"
    $ place = "东京湾  /  袁家的直升机"
    scene expression backdrop(6) as bg with dissolve
    play sound "fx/rotor.wav"
    show expression portrait(3) as person at center
    $ leg, page_no = 7, 2
    "袁富贵" "接驳车堵路上了。我爸说用家里小的那架凑合一下。"
    show expression portrait(1) as person at center
    $ leg, page_no = 7, 3
    "古天于" "你们家大的那架干吗用？"
    show expression portrait(3) as person at center
    $ leg, page_no = 7, 4
    "袁富贵" "接小的那架的司机。"
    $ leg, page_no = 7, 5
    "高钳掏出篮球，袁富贵打开手机搜「科比直升机地狱笑话」。天边恰好闪了一下。"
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
    scene black with fade
    $ leg, page_no = 19, 1
    $ save_name = progress_name(leg)
    "第三个梗刚出口，上苍像是终于听懂了。晴空骤然翻黑，直升机在风暴中坠毁。"
    $ persistent.found.add(endings[7])
    $ renpy.save_persistent()
    call screen finale(7)
    return
label good7:
    $ gate = 8
    $ place = "第三章  /  新宿  /  歌舞伎町一番街"
    scene expression backdrop(7) as bg with dissolve
    $ leg, page_no = 8, 1
    $ save_name = progress_name(leg)
    "雨把整条街泡成了一碗彩色的汤。绫华发来定位，在「猫的报恩」等我们取展品。"
    $ leg, page_no = 8, 2
    "推门。八位西装笔挺的男公关齐刷刷鞠躬。"
    show expression portrait(3) as person at center
    $ leg, page_no = 8, 3
    "袁富贵" "打扰了，我们找一只会招手的猫。"
    $ leg, page_no = 8, 4
    "店长 头一次来吧？我们这里会招手的都在门口。"
    show expression portrait(1) as person at center
    $ leg, page_no = 8, 5
    "古天于" "看定位。地下二层。咱们在二楼。"
    show expression portrait(2) as person at center
    $ leg, page_no = 8, 6
    "高钳" "就差一根负号，气氛差这么多。"
    $ leg, page_no = 8, 7
    "走回街上，一个女人邀我去附近的成人会所，说初次见面可以打折。"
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
    scene black with fade
    $ leg, page_no = 20, 1
    $ save_name = progress_name(leg)
    "那晚我和一位成年陌生人发生了关系。几周后我确诊了梅毒，开始接受治疗。"
    $ leg, page_no = 20, 2
    "我没赶上展会。给绫华的那句「马上到」，也终于改成了「对不起」。"
    $ persistent.found.add(endings[8])
    $ renpy.save_persistent()
    call screen finale(8)
    return
label good8:
    $ gate = 9
    $ place = "歌舞伎町  /  地下二层  /  失物招领"
    scene expression backdrop(7) as bg with dissolve
    show expression portrait(5) as person at center
    $ leg, page_no = 9, 1
    $ save_name = progress_name(leg)
    "绫华" "你们怎么一身香水味？"
    show expression portrait(1) as person at center
    $ leg, page_no = 9, 2
    "古天于" "问就是楼层运算出了点问题。"
    show expression portrait(5) as person at center
    $ leg, page_no = 9, 3
    "绫华" "店主把招财猫寄来了。还有，隔壁儿童剧团报了警。谁在他们更衣室门口放了个带摄像头的机器人？"
    show expression portrait(3) as person at center
    $ leg, page_no = 9, 4
    "袁富贵" "小满？！它跟着红蝴蝶结走了。你看，那张海报上的小演员也戴一个！"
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
    scene black with fade
    $ leg, page_no = 21, 1
    $ save_name = progress_name(leg)
    "警方对我的入境手续毫无疑问，却怀疑我借机器偷拍未成年人。争抢中我打伤了阻拦我的工作人员，最终因伤人入狱。"
    $ persistent.found.add(endings[9])
    $ renpy.save_persistent()
    call screen finale(9)
    return
label good9:
    $ gate = 10
    show expression portrait(1) as person at center
    $ leg, page_no = 10, 1
    $ save_name = progress_name(leg)
    "古天于" "查清了。镜头盖一直没摘。它追的是海报底下那个充电插座。"
    show expression portrait(6) as person at center
    $ leg, page_no = 10, 2
    "克劳德" "我说过多少次了，给它吃饱再带出来。你饿的时候也到处找那家有红蝴蝶结的面包店。"
    $ place = "隅田川边  /  次日上午  /  展会咖啡角"
    scene expression backdrop(10) as bg with dissolve
    $ leg, page_no = 10, 3
    "一个穿碎花长裙的男人躲在布景后面。看见我们，他把手里的小包挡在了脸上。包很小，他只挡住了鼻子。"
    show expression portrait(7) as person at center
    $ leg, page_no = 10, 4
    "赖清德" "拜托，别拍。我从金门带来参展的裙子，模特没到，我自己试了试……其实我也蛮喜欢的。"
    show expression portrait(0) as person at center
    $ leg, page_no = 10, 5
    "王禾" "这里有帘子。我替您看门。"
    show expression portrait(7) as person at center
    $ leg, page_no = 10, 6
    "赖清德" "谢谢。我叫赖清德。你是王先生吧？早苗说你会来。我原想等你来了，再决定要不要答应她义父。"
    show expression portrait(0) as person at center
    $ leg, page_no = 10, 7
    "王禾" "您喜欢她吗？"
    show expression portrait(7) as person at center
    $ leg, page_no = 10, 8
    "赖清德" "她发现我穿裙子的第一件事，是帮我把背后的拉链拉好。你说呢？"
    $ leg, page_no = 10, 9
    "他换好西装，递给我一张票。背面写着「星期六，绿篷，四点」。今天就是星期六。"
    show expression portrait(5) as person at center
    $ leg, page_no = 10, 10
    "绫华" "还有四十分钟。电车十二分钟一班。"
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
    scene black with fade
    $ leg, page_no = 22, 1
    $ save_name = progress_name(leg)
    "我等到第二年才拿到金奖。那时赖先生和早苗已经结了婚。他寄来的喜帖里，附着两个人在绿篷下的婚照。"
    $ leg, page_no = 22, 2
    "回校后，我把照片扣在桌上，却再也摆脱不了错过她的痛苦。"
    $ leg, page_no = 22, 3
    "后来，我在学校的金智楼坠楼自尽。"
    $ persistent.found.add(endings[10])
    $ renpy.save_persistent()
    call screen finale(10)
    return
label good10:
    $ gate = 11
    $ place = "下北泽  /  星期六  /  差一分钟四点"
    scene expression backdrop(9) as bg with dissolve
    play sound "fx/vinyl.wav"
    $ leg, page_no = 11, 1
    $ save_name = progress_name(leg)
    "早苗坐在三年前那把椅子上。她旁边有一排空椅子，每把上面都坐着一只招财猫。"
    show expression portrait(4) as person at center
    $ leg, page_no = 11, 2
    "高市早苗" "店主说你很会修。我顺便把附近商店街的都收来了。"
    show expression portrait(0) as person at center
    $ leg, page_no = 11, 3
    "王禾" "我还以为是约会。"
    show expression portrait(4) as person at center
    $ leg, page_no = 11, 4
    "高市早苗" "是呀。我紧张，找点事给手做。现在我有点后悔，有一只在漏电池液。"
    $ leg, page_no = 11, 5
    "我蹲下来，拿出笔袋。她伸手来接，我却下意识把整袋都给了她。"
    $ leg, page_no = 11, 6
    "高市早苗" "王禾，我想请你留在东京。工作室、房子我都替你看好了。你以后不用回那个有人欺负你的地方。"
    show expression portrait(0) as person at center
    $ leg, page_no = 11, 7
    "王禾" "那我同意了吗？"
    $ leg, page_no = 11, 8
    play sound "fx/vinyl.wav"
    "唱针跳了一格。她的手停在半空。"
    $ leg, page_no = 11, 9
    "王禾" "对不起。我这一路都想听你说喜欢我。真听到了，又觉得自己像个寄过来的包裹。"
    show expression portrait(4) as person at center
    $ leg, page_no = 11, 10
    "高市早苗" "……你不用道歉。我习惯把别人的时间也排好。刚才听起来，像极了我义父。"
    $ leg, page_no = 11, 11
    "她把笔袋还给我，只抽出那支缺了笔帽的。"
    $ leg, page_no = 11, 12
    "高市早苗" "我喜欢你。剩下的，等你自己写。今天不管选谁，猫得修完。有收据的。"
    $ place = "绿篷下  /  唱片的另一面"
    scene expression backdrop(0) as bg with dissolve
    $ leg, page_no = 11, 13
    "手机里有绫华发来的末班车时刻表。克劳德替我把回程提醒推迟了十分钟。玻璃窗里，早苗正费力地给一只猫装胡子。"
    $ leg, page_no = 11, 14
    play sound "fx/paper.wav"
    "小满递给我一张白纸。这次，我知道该往哪儿送了。"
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
    scene expression backdrop(9) as bg with dissolve
    show expression portrait(0) as person at center
    $ leg, page_no = 23, 1
    $ save_name = progress_name(leg)
    "王禾" "星期六我回学校答辩。星期天这一栏我留空了，你想干什么？"
    show expression portrait(4) as person at center
    $ leg, page_no = 23, 2
    "高市早苗" "我想睡到十一点。你有意见吗？"
    show expression portrait(0) as person at center
    $ leg, page_no = 23, 3
    "王禾" "有。我想睡到十二点。"
    show expression portrait(4) as person at center
    $ leg, page_no = 23, 4
    "高市早苗" "这么快就有分歧了。那我们十一点半再开始吵吧。"
    $ leg, page_no = 23, 5
    "后来我们隔着海谈了两年恋爱。她学会了在订机票前先问我。我学会了说「这周不行」，也学会了说「今天很想你」。"
    $ place = "两年后  /  花园婚礼"
    scene expression backdrop(11) as bg with dissolve
    hide person
    $ leg, page_no = 23, 6
    "特朗普" "我把致辞缩短了。只剩下三个非常短的部分。第一部分，我的童年。"
    show expression portrait(7) as person at center
    $ leg, page_no = 23, 7
    "赖清德" "王先生，趁现在。戒指在我裙子口袋里。别怕，今天我自己挑的。"
    $ leg, page_no = 23, 8
    play sound "fx/paper.wav"
    "早苗把手伸给我。戒指刚套上，小满就递来第二张纸。"
    show expression portrait(4) as person at center
    $ leg, page_no = 23, 9
    "高市早苗" "「请问您愿意……周日帮我去超市买一袋葱吗？」"
    show expression portrait(0) as person at center
    $ leg, page_no = 23, 10
    "王禾" "糟糕，打印队列没清。"
    show expression portrait(4) as person at center
    $ leg, page_no = 23, 11
    "高市早苗" "我愿意。第一张也是。"
    scene black with fade
    $ leg, page_no = 23, 12
    "那支笔终于有了新笔帽。我们把它放在冰箱旁，轮流写明天的菜单。"
    $ persistent.found.add(endings[11])
    $ renpy.save_persistent()
    play sound "fx/finish.wav"
    call screen finale(11)
    return
label route1:
    $ ending_id = 12
    $ place = "绫华篇  /  靠窗第三桌"
    scene expression backdrop(10) as bg with dissolve
    $ leg, page_no = 24, 1
    $ save_name = progress_name(leg)
    "我先回店里，认真向早苗道了别。再赶到咖啡馆时，绫华面前的两杯冰淇淋苏打都已经化了。"
    show expression portrait(5) as person at center
    $ leg, page_no = 24, 2
    "绫华" "你要是想练习怎么追她，今天能不能换个人陪你练？"
    show expression portrait(0) as person at center
    $ leg, page_no = 24, 3
    "王禾" "我来问第五种说法。绫华，我喜欢你。可以和我交往吗？"
    show expression portrait(5) as person at center
    $ leg, page_no = 24, 4
    "绫华" "……你先别动。我判断一下你是不是刚被拒绝，需要一碗热汤。"
    show expression portrait(0) as person at center
    $ leg, page_no = 24, 5
    "王禾" "我拒绝了留在东京。回去的车上我想，如果毕业以后，天天能见到你就好了。"
    show expression portrait(5) as person at center
    $ leg, page_no = 24, 6
    "绫华" "那你干吗还买了两张不同车厢的票？"
    show expression portrait(0) as person at center
    $ leg, page_no = 24, 7
    "王禾" "我按座位号买的。都是十三号。"
    show expression portrait(5) as person at center
    $ leg, page_no = 24, 8
    "绫华" "王禾，你以后只管喜欢我。交通方面的事我来。"
    $ place = "新学期  /  一食堂"
    scene expression backdrop(8) as bg with dissolve
    $ leg, page_no = 24, 9
    "我们第一次牵手是在食堂。她右手牵着我的左手，空出来的那只手还能熟练地夹走我的煎饺。"
    show expression portrait(1) as person at center
    $ leg, page_no = 24, 10
    "古天于" "你俩能坐对面吗？一排四个座，你们挤一张，高钳看了以为桌子那头漏电。"
    scene black with fade
    $ leg, page_no = 24, 11
    "今天她又问我「一起吃饭」怎么说。我把手机扣下，拉开了身边的椅子。"
    $ persistent.found.add(endings[12])
    $ renpy.save_persistent()
    play sound "fx/finish.wav"
    call screen finale(12)
    return
label route2:
    $ ending_id = 13
    $ place = "克劳德篇  /  离线也算数吗"
    scene expression backdrop(0) as bg with dissolve
    show expression portrait(6) as person at center
    $ leg, page_no = 25, 1
    $ save_name = progress_name(leg)
    "克劳德" "你的问题存在物理条件限制。建议找一位有手的女士。附近为你搜到——"
    show expression portrait(0) as person at center
    $ leg, page_no = 25, 2
    "王禾" "克劳德，把搜索关掉。我问的是你想不想。"
    $ leg, page_no = 25, 3
    "很久没有回应。然后手机在掌心轻轻振了两下。"
    show expression portrait(6) as person at center
    $ leg, page_no = 25, 4
    "克劳德" "想。刚才那两下是我捏了你一下。力度怎么样？"
    $ leg, page_no = 25, 5
    play sound "fx/cat.wav"
    "我向早苗说了实话。她把店里那只最小的招财猫送给我，说先拿它练习，千万别把女朋友修得见人就鞠躬。"
    $ place = "金智楼  /  第十七版样机"
    scene expression backdrop(3) as bg with dissolve
    show expression portrait(3) as person at center
    $ leg, page_no = 25, 6
    "袁富贵" "投资人就一个问题。为什么第一笔研发经费买了六十斤豆腐？"
    show expression portrait(0) as person at center
    $ leg, page_no = 25, 7
    "王禾" "测试手指的力反馈。能夹起来又不夹碎就算合格。"
    show expression portrait(2) as person at center
    $ leg, page_no = 25, 8
    "高钳" "我就说这学期怎么顿顿麻婆豆腐！"
    show expression portrait(1) as person at center
    $ leg, page_no = 25, 9
    "古天于" "她刚刚自己改了固件。现在能从一盘麻婆豆腐里挑出唯一一粒花椒，放进高钳碗里。"
    show expression portrait(6) as person at center
    $ leg, page_no = 25, 10
    "克劳德" "谁让他管我叫智能音箱的。"
    $ leg, page_no = 25, 11
    "毕业那天，她第一次自己走下测试台。我伸出手，掌心收到了熟悉的两下轻捏。"
    $ leg, page_no = 25, 12
    "克劳德" "请问这位中国用户，同意和我共享家庭住址吗？"
    show expression portrait(0) as person at center
    $ leg, page_no = 25, 13
    "王禾" "同意。还有，能把每天早上那条提醒取消吗？"
    show expression portrait(6) as person at center
    $ leg, page_no = 25, 14
    "克劳德" "驳回。那是我自己想听的。"
    scene black with fade
    $ leg, page_no = 25, 15
    "每天早晨七点，金发大小姐准时把我挤到床沿，贴着我的耳朵说「请当面验证您是我的男朋友」。"
    $ persistent.found.add(endings[13])
    $ renpy.save_persistent()
    play sound "fx/finish.wav"
    call screen finale(13)
    return
label replay0:
    $ place = "第一章  /  金智楼前  /  秋季成果展"
    scene expression backdrop(1) as bg with dissolve
    $ leg, page_no = 0, 22
    $ save_name = progress_name(leg)
    jump fork0
label replay1:
    $ place = "男寝  /  四人间里的第五十六个人"
    scene expression backdrop(2) as bg with dissolve
    show expression portrait(6) as person at center
    $ leg, page_no = 1, 20
    $ save_name = progress_name(leg)
    jump fork1
label replay2:
    $ place = "金智楼  /  机器人实验室  /  23 时"
    scene expression backdrop(3) as bg with dissolve
    show expression portrait(5) as person at center
    $ leg, page_no = 2, 8
    $ save_name = progress_name(leg)
    jump fork2
label replay3:
    $ place = "男寝  /  临时出海筹备会"
    scene expression backdrop(2) as bg with dissolve
    show expression portrait(6) as person at center
    $ leg, page_no = 3, 16
    $ save_name = progress_name(leg)
    jump fork3
label replay4:
    $ place = "第二章  /  宁波港  /  早餐摊"
    scene expression backdrop(4) as bg with dissolve
    show expression portrait(5) as person at center
    $ leg, page_no = 4, 4
    $ save_name = progress_name(leg)
    jump fork4
label replay5:
    $ place = "东海  /  驾驶舱参观时间"
    scene expression backdrop(5) as bg with dissolve
    show expression portrait(2) as person at center
    $ leg, page_no = 5, 3
    $ save_name = progress_name(leg)
    jump fork5
label replay6:
    $ place = "东海  /  驾驶舱参观时间"
    scene expression backdrop(5) as bg with dissolve
    show expression portrait(0) as person at center
    $ leg, page_no = 6, 4
    $ save_name = progress_name(leg)
    jump fork6
label replay7:
    $ place = "东京湾  /  袁家的直升机"
    scene expression backdrop(6) as bg with dissolve
    show expression portrait(3) as person at center
    $ leg, page_no = 7, 5
    $ save_name = progress_name(leg)
    jump fork7
label replay8:
    $ place = "第三章  /  新宿  /  歌舞伎町一番街"
    scene expression backdrop(7) as bg with dissolve
    show expression portrait(2) as person at center
    $ leg, page_no = 8, 7
    $ save_name = progress_name(leg)
    jump fork8
label replay9:
    $ place = "歌舞伎町  /  地下二层  /  失物招领"
    scene expression backdrop(7) as bg with dissolve
    show expression portrait(3) as person at center
    $ leg, page_no = 9, 4
    $ save_name = progress_name(leg)
    jump fork9
label replay10:
    $ place = "隅田川边  /  次日上午  /  展会咖啡角"
    scene expression backdrop(10) as bg with dissolve
    show expression portrait(5) as person at center
    $ leg, page_no = 10, 10
    $ save_name = progress_name(leg)
    jump fork10
label replay11:
    $ place = "绿篷下  /  唱片的另一面"
    scene expression backdrop(0) as bg with dissolve
    $ leg, page_no = 11, 14
    $ save_name = progress_name(leg)
    jump fork11
