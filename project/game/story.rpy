# -*- coding: utf-8 -*-
# 《大成中学的夏天》 剧本
# 多结局扩展版：体测、梦境/虚拟、斗罗三条特殊支线与结局 3–9。

define w = Character("王阅心", who_color="#ffd7c2", what_color="#f7ecdd")
define z = Character("陈子涵", who_color="#bcdcf7", what_color="#f7ecdd")
define j = Character("王嘉程", who_color="#f2cf8a", what_color="#f7ecdd")
define q = Character("陈文琦", who_color="#bfe0c8", what_color="#f7ecdd")
define y = Character("陈昱恺", who_color="#d4c3ef", what_color="#f7ecdd")
define d = Character("丁晓龙", who_color="#d8b6a0", what_color="#f7ecdd")
define p = Character("体育老师", who_color="#c9d9a8", what_color="#f7ecdd")
define t = Character("班主任", who_color="#d8c8b8", what_color="#f7ecdd")

default affection = 10
default chapter = 0
default suspicion = 0
default persistent.true_end = False
default persistent.false_end = False
default persistent.e1 = False
default persistent.e2 = False
default persistent.e3 = False
default persistent.e4 = False
default persistent.e5 = False
default persistent.e6 = False
default persistent.e7 = False
default persistent.e8 = False
default persistent.e9 = False

init python:
    def gain(n):
        store.affection = max(0, min(100, store.affection + n))
        if n > 0:
            renpy.notify("好感度 +%d" % n)
        else:
            renpy.notify("好感度 %d" % n)
        renpy.play("audio/sfx_heart.wav", channel="sound")

    def heart():
        renpy.play("audio/sfx_heart.wav", channel="sound")


image bg classroom = "images/bg/bg_classroom.jpg"
image bg classroom_night = "images/bg/bg_classroom_night.jpg"
image bg court = "images/bg/bg_court.jpg"
image bg canteen = "images/bg/bg_canteen.jpg"
image bg bakery = "images/bg/bg_bakery.jpg"
image bg shop = "images/bg/bg_shop.jpg"
image bg bridge = "images/bg/bg_bridge.jpg"
image bg dorm = "images/bg/bg_dorm.jpg"
image bg track = "images/bg/bg_track.jpg"
image bg stand = "images/bg/bg_stand.jpg"
image bg gate = "images/bg/bg_gate.jpg"
image bg gate_close = "images/bg/bg_gate_close.jpg"
image bg corridor = "images/bg/bg_corridor.jpg"
image bg field = "images/bg/bg_field.jpg"
image bg night_road = "images/bg/bg_night_road.jpg"
image bg stairs = "images/bg/bg_stairs.jpg"
image bg balcony = "images/bg/bg_balcony.jpg"
image bg landing = "images/bg/bg_landing.jpg"
image bg plaza = "images/bg/bg_plaza.jpg"
image bg long_corridor = "images/bg/bg_long_corridor.jpg"
image bg stairwell = "images/bg/bg_stairwell.jpg"
image bg alley = "images/bg/bg_alley.jpg"
image bg road = "images/bg/bg_road.jpg"
image bg douluo = "images/bg/bg_douluo.jpg"
image bg black = Solid("#100b09")

image yuexin casual = "images/sprites/yuexin_casual.png"
image yuexin dress = "images/sprites/yuexin_dress.png"
image yuexin sport = "images/sprites/yuexin_sport.png"
image yuexin smile = "images/sprites/yuexin_smile.png"
image yuexin medals = "images/sprites/yuexin_medals.png"
image yuexin milk = "images/sprites/yuexin_milk.png"
image zihan portrait = "images/sprites/zihan_portrait.png"
image zihan body = "images/sprites/zihan_body.png"
image zihan smile = "images/sprites/zihan_smile.png"
image zihan think = "images/sprites/zihan_think.png"
image zihan_pair = "images/sprites/zihan_pair.png"
image jiacheng = "images/sprites/jiacheng_hoodie.png"
image wenqi = "images/sprites/wenqi_close.png"
image wenqi point = "images/sprites/wenqi_point.png"
image wenqi goofy = "images/sprites/wenqi_goofy.png"
image yunkai = "images/sprites/yunkai.png"
image ding = "images/sprites/ding.png"
image ding aura = "images/sprites/ding_aura.png"

image cg_couple = "images/cg/cg_couple.jpg"
image cg_yunkai = "images/cg/cg_yunkai.jpg"
image cg_dog = "images/cg/cg_dog.jpg"
image cg_meme = "images/cg/cg_meme.jpg"
image cg_xiancao = "images/cg/cg_xiancao.jpg"
image cg_yuexin_asura = "images/cg/cg_yuexin_asura.jpg"
image cg_yuexin_burst = "images/cg/cg_yuexin_burst.jpg"

# ————— 舞台 —————
transform pos_left:
    xalign 0.20 yalign 1.0 yoffset 18
transform pos_right:
    xalign 0.78 yalign 1.0 yoffset 18
transform pos_center:
    xalign 0.5 yalign 1.0 yoffset 18
transform pos_far_left:
    xalign -0.02 yalign 1.0 yoffset 18
transform pos_far_right:
    xalign 1.02 yalign 1.0 yoffset 18

transform enter_left:
    xalign -0.2 yalign 1.0 yoffset 18 alpha 0.0
    ease 0.55 xalign 0.20 alpha 1.0
transform enter_right:
    xalign 1.2 yalign 1.0 yoffset 18 alpha 0.0
    ease 0.55 xalign 0.78 alpha 1.0
transform enter_center:
    xalign 0.5 yalign 1.0 yoffset 18 alpha 0.0
    ease 0.55 yalign 1.0 alpha 1.0

transform breathe:
    zoom 1.0
    ease 2.4 zoom 1.006
    ease 2.4 zoom 1.0
    repeat

transform slow_zoom:
    zoom 1.0
    linear 24.0 zoom 1.06

# 好感度面板
screen affection_meter():
    zorder 90
    frame:
        xalign 0.985
        yalign 0.018
        background Frame("gui/aff_bg.png", 16, 16)
        padding (16, 10)
        vbox:
            spacing 3
            hbox:
                spacing 10
                text "好感度" size 18 color "#6b4a3f"
                bar:
                    value AnimatedValue(affection, 100, 0.6)
                    xsize 150
                    ysize 10
                    left_bar Solid("#c56a72")
                    right_bar Solid("#e6d4c0")
                    thumb None
                text "[affection]" size 18 color "#b3505f"
            if affection >= 80:
                text "心意相通" size 13 color "#b3505f" xalign 1.0
            elif affection >= 40:
                text "若即若离" size 13 color "#9b7c6a" xalign 1.0
            else:
                text "还没开始" size 13 color "#9b7c6a" xalign 1.0

# 章节标题卡
screen chapter_card(num, title, sub=""):
    zorder 150
    add Solid("#100b09dd")
    vbox:
        xpos 100
        yalign 0.46
        spacing 10
        text num font "fonts/simkai.ttf" size 36 color "#d99a8a"
        text title font "fonts/simkai.ttf" size 58 color "#f7ecdd"
        if sub:
            text sub font "fonts/simhei.ttf" size 18 color "#bba891"
    add Solid("#c56a72") xpos 100 ypos 520 xsize 90 ysize 2

# 结局标题卡
screen ending_card(main, sub):
    zorder 200
    add Solid("#0d0908aa")
    vbox:
        align (0.5, 0.5)
        spacing 14
        text main font "fonts/simkai.ttf" size 68 color "#f3c6b0" xalign 0.5
        text sub font "fonts/simhei.ttf" size 24 color "#f0e0d0" xalign 0.5

# 手机聊天
screen phone_night():
    zorder 200
    add Solid("#0b0807aa")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 640
        background Frame("gui/phone_bg.png", 26, 26)
        padding (24, 20)
        vbox:
            spacing 14
            hbox:
                spacing 12
                add "gui/avatar_zihan.png" ysize 44 xsize 44
                vbox:
                    text "陈子涵" size 20 color "#4a2f28"
                    text "手机 · 23:47" size 14 color "#9b8878"
            frame:
                background Frame("gui/bubble_them.png", 22, 22)
                padding (16, 10)
                xalign 0.0
                xmaximum 430
                text "今天篮球赛，恭喜。你记分很认真。" size 19 color "#3b2b25"
            frame:
                background Frame("gui/bubble_me.png", 22, 22)
                padding (16, 10)
                xalign 1.0
                xmaximum 430
                text "你看到了？" size 19 color "#3b2b25"
            frame:
                background Frame("gui/bubble_them.png", 22, 22)
                padding (16, 10)
                xalign 0.0
                xmaximum 430
                text "一直有看。" size 19 color "#3b2b25"
            frame:
                background Frame("gui/bubble_them.png", 22, 22)
                padding (16, 10)
                xalign 0.0
                xmaximum 430
                text "明天运动会，你会来吗？" size 19 color "#3b2b25"
            textbutton "把手机扣在被子上" action Return() xalign 0.5 text_size 18 text_color "#8a5a50" text_hover_color "#b3505f"

label start:
    $ affection = 10
    $ quick_menu = True
    show screen touch_notice
    $ chapter = 0
    stop music fadeout 1.0
    scene bg black
    with fade
    show screen chapter_card("序", "大成中学的夏天", "高二上学期 · 九月")
    with dissolve
    pause 2.0
    hide screen chapter_card
    with dissolve

    play music "audio/bgm_prologue.mp3" fadein 2.0 loop

    "大成中学的夏天，是从一声蝉鸣开始的。"
    "高二分班后的第三周，我成了 201 班的班长。"
    "物化地。三个字念起来，像一句只有我们班才懂的暗号。"
    "也是在那间教室，我第一次记住陈子涵的名字。"
    scene bg classroom
    with fade
    show screen affection_meter
    "他坐在靠窗的第三排。篮球塞在桌肚里，校服外套搭在椅背上。"
    "上课睡觉，下课打球，作业永远拖到最后一节晚自习。"
    "而我，是那个负责催他交作业的人。"
    show yuexin casual at pos_left with dissolve
    w "……听起来真像一种孽缘。"
    "我嘴里还叼着一根从花坛边捡来的花茎。"
    "别问，问就是紧张。"
    "我把手里的物理卷子抖了抖，朝第三排走过去。"

    jump ch1_teacher

label ch1_classroom:
    $ chapter = 1
    show screen chapter_card("第一章", "第三排靠窗", "放学后 · 教室")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    scene bg classroom
    with fade
    show yuexin casual at pos_left
    with dissolve
    "放学铃响过十分钟，教室里还剩一半的人。"
    "陈子涵趴在桌上，脸埋在胳膊里，只露出一点毛茸茸的发顶。"
    "他的手边摊着一张物理卷子。选择题 1 到 8，全涂了 B。"
    w "陈子涵。"
    "没反应。"
    w "陈子涵，你的物理卷子。"
    "他动了动，从胳膊缝里闷闷地回了一句。"
    show zihan think at pos_right with dissolve
    z "……B 比较吉利。"
    pa "班长最近总往第三排跑。"
    pb "你才发现？她每次收作业，都要在陈子涵旁边站半天。"
    "我手里的卷子差点掉在地上。"
    w "……路人甲，路人乙，你们作业写完了？"
    pa "写完了写完了。"
    pb "我们什么都没看见。"
    "两个人抱着作业本，飞快地溜了。"
    j "班长，你别管他。他昨天在球场投了二十个三分，中了三个，现在还没缓过来。"
    q "是二十一个。最后一个是我帮他捡的球。"
    show zihan portrait at pos_right
    z "……你们能不能小点声。"
    "王嘉程笑得桌子都在抖。陈文琦靠在讲台边，手里转着一台旧相机。"
    "我低头看了一眼那张卷子，又看了一眼他露出来的半只耳朵。"
    "耳朵尖有点红。"
    "不知道是睡热的，还是别的。"
    menu:
        "把卷子推过去，一道一道给他讲。":
            $ gain(10)
            jump ch1_help
        "敲敲他的桌子：放学前来办公室。":
            $ gain(6)
            jump ch1_office
        "当没看见，抱着作业本走掉。":
            $ gain(-4)
            jump ch1_leave

label ch1_help:
    "我把椅子拖到他旁边，坐下。"
    w "第一题，受力分析。你先画重力。"
    show zihan portrait at pos_right with dissolve
    z "……班长，你讲题的时候，能不能别靠这么近。"
    w "为什么？"
    z "……没什么。"
    "他低下头，笔尖在草稿纸上划了两下，又停住。"
    "窗外有人在拍篮球，一下一下，像心跳。"
    "我闻到他校服上淡淡的洗衣粉味道，混着一点晒过太阳的暖意。"
    w "会了吗？"
    z "会了。"
    w "那这道呢？"
    z "……也会了。"
    "他明明连题目都还没看完。"
    "我没拆穿他。"
    q "班长，你偏心。我也有题不会。"
    w "你先把相机放下。"
    q "这是记录青春。"
    "他举起相机，对着我们按了一下快门。"
    "陈子涵抬手挡镜头，动作慢半拍。"
    z "别拍。"
    q "已经拍了。"
    "后来这张照片洗出来，我才发现，他挡镜头的那只手，离我的手只有两厘米。"
    jump ch2_shop

label ch1_office:
    "我敲了敲他的桌角。"
    w "放学前来办公室。物理卷子，一张都不能少。"
    show zihan portrait at pos_right with dissolve
    z "……班长，办公室的空调太冷了。"
    w "那你多穿点。"
    z "你借我外套？"
    "我愣了一下。"
    w "你想得美。"
    "他笑了一声，终于从桌上爬起来，头发翘起一小撮。"
    "我忍住了没有伸手去压。"
    "那天傍晚，他真的来了办公室。"
    "站在门口，手里攥着卷子，像一只被叫去谈话的大型犬。"
    z "班长，我写完了。"
    w "这么快？"
    z "……不会的都空着了。"
    "我叹了口气，把自己的草稿本推给他。"
    w "坐下。我讲。"
    jump ch2_shop

label ch1_leave:
    "我抱起作业本，转身就走。"
    "走了两步，又听见身后椅子响了一声。"
    z "班长。"
    "我没回头。"
    z "卷子……我明天交。"
    w "随你。"
    "其实我知道，他一定会交。"
    "只是我那时候还不肯承认，我生气的不是他不交作业。"
    "是他刚才抬头看我的时候，我心跳得太快。"
    jump ch2_shop

label ch2_shop:
    $ chapter = 2
    show screen chapter_card("第二章", "冰红茶的保质期", "傍晚 · 校内小卖部")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    scene bg shop
    with fade
    show yuexin casual at pos_left
    with dissolve
    play music "audio/bgm_shop.mp3" fadeout 1.0 fadein 1.0 loop
    "小卖部在校门左边，红色的招牌，冰柜总是嗡嗡响。"
    "我买了一瓶冰红茶，站在门口的台阶上，看操场那边的人影。"
    "篮球场在操场西侧，隔着一条种满香樟的小路。"
    "每天这个点，都能听见球砸在地上的声音。"
    show jiacheng at pos_right with dissolve
    j "班长！真的是你啊！"
    "王嘉程隔着十米就开始喊，手里还拎着两袋辣条。"
    j "子涵！快来！班长请客！"
    w "我什么时候说请客了？"
    j "你手里那瓶冰红茶，不是给他买的？"
    "我下意识把瓶子往身后藏。"
    "晚了。"
    hide jiacheng
    show zihan smile at pos_right
    with dissolve
    "陈子涵从王嘉程身后走过来，头发被汗打湿，额前碎发贴在皮肤上。"
    "他看了我一眼，又看了看我藏在身后的手。"
    z "班长。"
    "他的声音有点哑，像刚跑完步。"
    menu:
        "把刚买的冰红茶递给他。":
            $ gain(12)
            jump ch2_give
        "多买一瓶，放在他桌上。":
            $ gain(7)
            jump ch2_desk
        "假装没看见，自己喝了。":
            $ gain(-6)
            jump ch2_drink

label ch2_give:
    "我把冰红茶递过去。"
    w "给。"
    "他愣了一下，接过去的时候，指尖碰到我的手背。"
    "很烫。"
    z "……谢谢班长。"
    j "哦——"
    q "王嘉程，你闭嘴。"
    "陈文琦不知什么时候也来了，举着相机，对着一脸窘迫的陈子涵。"
    z "陈文琦，你敢拍。"
    q "我拍的是青春。"
    "陈子涵拧开瓶盖，仰头喝了一口。"
    "喉结动了一下。"
    "我别开眼，忽然觉得小卖部的冰柜也没那么凉快。"
    "那天晚上，我在日记里写："
    "「冰红茶的保质期是十二个月。有些心动，大概也差不多。」"
    "写完又划掉，改成："
    "「希望不止十二个月。」"
    jump ch2_canteen

label ch2_desk:
    "我趁他们不注意，又买了一瓶，绕回教学楼。"
    "201 班的门没锁。第三排靠窗的桌上，摊着一本没合上的物理练习册。"
    "我把冰红茶放在他的笔袋旁边，想了想，又撕了张便签。"
    "「作业记得交。——班长」"
    "写完觉得太凶，又在后面加了一个笑脸。"
    "画得很丑。"
    "我盯着那个笑脸看了三秒，决定还是不要署名的好。"
    "第二天早上，我的桌上多了一盒牛奶。"
    "没有便签。"
    "但吸管上有一个很小的牙印。"
    jump ch2_canteen

label ch2_drink:
    "我若无其事地拧开瓶盖，自己喝了一口。"
    w "我只是路过。"
    "陈子涵看了我两秒，点点头。"
    z "嗯。"
    "他转身走进小卖部，出来的时候，手里多了一瓶矿泉水。"
    "不是冰红茶。"
    "王嘉程在旁边小声说："
    j "班长，你刚才要是给他，他肯定高兴。"
    w "你少管。"
    "我喝完那瓶冰红茶，觉得有点苦。"
    "可能是茶叶放多了。"
    jump ch2_canteen

label ch2_canteen:
    scene bg canteen
    with fade
    play music "audio/bgm_canteen.mp3" fadeout 1.0 fadein 1.0 loop
    show yuexin milk at pos_left
    with dissolve
    "第二天中午，食堂里全是人。"
    "我端着一盒牛奶，找了半天才看见 201 班的那一桌。"
    show zihan smile at pos_right
    with dissolve
    "陈子涵坐在最里面，面前摆着两荤一素，筷子还没拆。"
    z "班长，这儿。"
    "他把旁边的椅子往外踢了踢。"
    w "你怎么知道我要坐这儿？"
    z "你每次都坐这儿。"
    "他说得很自然，像在说今天天气不错。"
    "我坐下，才发现他餐盘里的糖醋排骨，一块都没动。"
    w "你不吃？"
    z "太甜。"
    w "那你还打。"
    z "……你不是爱吃吗。"
    "我夹了一块，塞进嘴里。"
    "甜的。"
    "但好像也没有那么甜。"
    jump ch2_5_corridor

label ch3_court:
    $ chapter = 3
    show screen chapter_card("第三章", "记分牌上的名字", "黄昏 · 篮球场")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    scene bg court
    with fade
    play music "audio/bgm_court.mp3" fadeout 1.0 fadein 1.0 loop
    show yuexin casual at pos_left
    with dissolve
    "周三下午最后一节自习，班主任破天荒地放我们提前十分钟下课。"
    "理由是：运动会快到了，大家去操场上活动活动。"
    "于是篮球场迅速被 201 班和隔壁班占领。"
    "我抱着一摞记分表，被王嘉程按在记分牌旁边的塑料椅上。"
    show jiacheng at pos_right with dissolve
    j "班长，你字好看，你来记。"
    w "我什么时候成记分员了？"
    j "从你当上班长的那天起。"
    hide jiacheng
    show zihan_pair at pos_center
    with dissolve
    "陈文琦不知什么时候也来了，把陈子涵拽到记分牌前，两个人对着我比了个一模一样的姿势。"
    w "……一个拍照的，一个打球的，到底谁是来比赛的？"
    hide zihan_pair
    show zihan smile at pos_right
    with dissolve
    "陈子涵在场上，白色校服被汗浸湿，胸口别着 0424 的号码布。"
    "他运球的时候很安静，不像王嘉程，每投一个球都要喊一声。"
    "隔壁班的陈昱恺也在。"
    "校队队长，个子很高，球风很稳。"
    y "子涵，挡拆。"
    "陈子涵点了下头，跑过去，动作熟练得像排练过很多遍。"
    "两个人配合得很默契。"
    "我把目光收回来，低头在记分表上写：201 班，陈子涵，2 分。"
    "写着写着，忽然觉得这个名字，怎么写都好看。"
    menu:
        "认真记分，每次他进球都喊出来。":
            $ gain(10)
            jump ch3_cheer
        "安静坐在记分牌旁边，偶尔抬头看他。":
            $ gain(4)
            jump ch3_quiet
        "说「我只是路过」，把记分板塞给王嘉程。":
            $ gain(-6)
            jump ch3_leave

label ch3_cheer:
    "陈子涵又进了一个球。"
    "我举起记分表，喊了一声。"
    w "陈子涵，三分！"
    "声音比我想的大。"
    "场上几个人都回头看我。"
    "陈子涵也回过头。"
    "他站在三分线外，胸口起伏，汗顺着下巴往下滴。"
    "然后他笑了一下。"
    "很轻，很短。"
    "像夏天傍晚忽然吹过来的一阵风。"
    j "班长，你偏心！我进球你怎么不喊？"
    w "你那是走步。"
    j "……"
    "最后一球，陈子涵晃过陈昱恺，上篮得分。"
    "哨响。201 班赢了两分。"
    "他走过来，弯腰，双手撑在膝盖上喘气。"
    z "班长，记清楚了吗？"
    w "记清楚了。陈子涵，全场 17 分。"
    z "嗯。"
    "他直起身，看了我一眼。"
    z "那你要记住。"
    w "记住什么？"
    z "记住我今天赢了。"
    "他说完就走了，留下我举着记分表，站在原地。"
    "记分表最下面，我偷偷写了一行小字。"
    "「201 班，陈子涵，17 分。王阅心，心动 1 次。」"
    jump ch4_bridge

label ch3_quiet:
    "我坐在记分牌旁边，安安静静地记分。"
    "偶尔抬头，看见他在场上跑，校服被风鼓起来，像一面小小的帆。"
    "他不常看我。"
    "但每次进球之后，都会往记分牌这边扫一眼。"
    "我不知道他在看比分，还是在看别的。"
    "最后一球，他投进了一个压哨三分。"
    "全场都在喊。"
    "我把笔放下，也跟着鼓了两下掌。"
    "很轻。"
    "他好像听见了，朝这边抬了抬下巴。"
    "我把脸埋进记分表里。"
    "纸上有墨水味，还有一点很淡的、晒过太阳的味道。"
    jump ch4_bridge

label ch3_leave:
    "我把记分板塞给王嘉程。"
    w "你们自己记。我只是路过。"
    "说完我就往教学楼走。"
    "走了十几步，身后传来篮球砸地的声音，很重。"
    "然后是一阵脚步声。"
    z "王阅心。"
    "他很少叫我的全名。"
    "我停下来，没回头。"
    z "记分表。"
    "我低头，才发现自己手里还攥着那张表。"
    "他走过来，从我手里抽走，指尖擦过我的掌心。"
    z "你写的字，挺好看。"
    "说完他就跑回球场了。"
    "我站在原地，掌心烫了很久。"
    jump ch4_bridge

label ch4_bridge:
    $ chapter = 4
    show screen chapter_card("第四章", "雨停之前", "傍晚 · 校园石桥")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    scene bg bridge
    with fade
    play music "audio/bgm_bridge.mp3" fadeout 1.0 fadein 1.5 loop
    "周五放学，下了一场很大的雨。"
    "我在教务处交完表，出来的时候，雨已经小了。"
    "石桥边的柳树被洗得很绿，水面上一圈一圈的涟漪。"
    "我撑着伞，刚要下台阶，看见桥那头站着一个人。"
    show zihan portrait at pos_right
    with dissolve
    "陈子涵。"
    "他没打伞，校服外套顶在头上，怀里抱着一个篮球。"
    "看见我，他停下脚步。"
    z "班长。"
    w "你怎么不打伞？"
    z "……忘带了。"
    w "篮球倒是没忘。"
    z "嗯。"
    "他答得很认真。"
    "我忍不住笑了一下。"
    "他看着我，也笑了一下。"
    "雨滴从柳叶上落下来，砸在伞面上，很轻。"
    "我把伞往他那边偏了偏。"
    w "走吧。"
    "他愣了一下，走进伞下。"
    "伞不大。"
    "我们的肩膀隔着不到一拳的距离。"
    z "班长，你为什么总是这么忙？"
    w "因为我是班长啊。"
    z "除了班长呢？"
    "我没说话。"
    "雨声变大了，又慢慢变小。"
    z "王阅心。"
    w "嗯？"
    z "你有没有想过，不做班长的时候，是什么样子？"
    "我抬起头。"
    "他正看着我，眼神很安静。"
    "安静得让我有点慌。"
    menu:
        "「因为想和你多待一会儿。」":
            $ gain(12)
            jump ch4_honest
        "「班长嘛，应该的。」":
            $ gain(5)
            jump ch4_duty
        "转移话题，说今天雨真大。":
            $ gain(-5)
            jump ch4_weather

label ch4_honest:
    w "因为……想和你多待一会儿。"
    "话一出口，我就后悔了。"
    "伞下的空气好像忽然变得很热。"
    "陈子涵没说话。"
    "我听见自己的心跳，一下，一下，比雨点还响。"
    z "……哦。"
    "就一个字。"
    "我恨不得把自己塞进桥下的水里。"
    z "那你怎么不早说。"
    "我猛地抬头。"
    "他别开脸，耳朵红得很明显。"
    z "我每天在球场待到那么晚，你以为是为什么。"
    w "……为了打球。"
    z "嗯。"
    "他顿了一下。"
    z "也为了等你路过。"
    "雨停了。"
    show zihan smile at pos_right
    show yuexin smile at pos_left
    with dissolve
    "柳叶上的水珠落下来，正好砸在我的伞面上。"
    "我忽然觉得，这个夏天好像才刚刚开始。"
    jump ch4_5_rain

label ch4_duty:
    w "班长嘛，应该的。"
    "他看了我一会儿，点点头。"
    z "嗯。班长很负责。"
    "语气听不出什么。"
    "我们并肩走过石桥，谁都没再说话。"
    "到了男生寝室楼下，他把篮球换到另一只手，接过我的伞。"
    z "伞我明天还你。"
    w "不用，你拿着吧。"
    z "那不行。"
    "他把伞收起来，抖了抖水。"
    z "不然明天怎么有理由找你。"
    "说完他就上楼了。"
    "我站在楼下，愣了很久。"
    "雨后的风有点凉。"
    "但我的脸很烫。"
    jump ch4_5_rain

label ch4_weather:
    w "今天雨真大。"
    "陈子涵看了我一眼。"
    z "嗯。"
    "伞下的沉默比雨声还响。"
    "我盯着脚下的水洼，看见自己的倒影，被雨点打得支离破碎。"
    "走到寝室楼下，他把篮球夹在胳膊下，朝我点了点头。"
    z "谢谢班长。"
    w "不客气。"
    "他转身走了两步，又停下来。"
    z "王阅心。"
    w "嗯？"
    z "下次下雨，记得带伞。"
    "他指了指我手里的伞。"
    "我才发现，那把伞一直偏在他那边。"
    "我的半边肩膀，早就湿透了。"
    jump ch4_5_rain

label ch5_night:
    $ chapter = 5
    show screen chapter_card("第五章", "照片背面", "夜自习 · 教室")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    scene bg classroom_night
    with fade
    play music "audio/bgm_night.mp3" fadeout 1.0 fadein 1.5 loop
    show yuexin casual at pos_left
    with dissolve
    "周四夜自习，教室里只剩下笔尖划过纸面的声音。"
    "陈文琦坐在我前面，忽然回过头，把相机递过来。"
    show wenqi at pos_right with dissolve
    q "班长，运动会前的照片，我整理了一批。"
    "屏幕上是一张又一张照片。"
    "操场，跑道，帐篷，被风吹得鼓起来的班旗。"
    "还有陈子涵。"
    "他站在跑道上，胸前别着 0424，正低头系鞋带。"
    "下一张，他抬起头，冲着镜头笑，舌头微微吐出来。"
    "再下一张，他和陈昱恺并肩坐在看台上，两个人离得很近。"
    q "这张拍糊了。"
    "陈文琦伸手要按下一张。"
    w "等等。"
    "我把相机拿近了一点。"
    "照片里，陈昱恺正低头帮陈子涵整理号码布。"
    "陈子涵微微侧着脸，嘴角有一点笑。"
    "那种笑，我没见过。"
    j "诶，你们觉不觉得，昱恺对子涵有点太好了？"
    q "别乱说。"
    j "我就随口一说。"
    "王嘉程看见我的脸色，声音慢慢低下去。"
    j "……班长，你别多想。"
    w "我没多想。"
    "我把相机还给陈文琦。"
    "手指有点凉。"
    menu:
        "相信自己的感觉，明天直接去问他。":
            $ gain(8)
            jump ch5_ask
        "找陈文琦打听一下。":
            $ gain(3)
            jump ch5_probe
        "把照片删掉，不再想这件事。":
            $ gain(-8)
            jump ch5_delete

label ch5_ask:
    "第二天中午，我在楼梯口堵住了陈子涵。"
    w "陈子涵，我有话问你。"
    "他刚打完球，头发还是湿的。"
    z "你问。"
    w "你和陈昱恺……"
    "话到一半，我忽然不知道怎么问。"
    "问他是不是喜欢他？"
    "问他有没有一点点喜欢我？"
    "陈子涵看着我，等了几秒。"
    z "他是我从小一起长大的朋友。"
    z "也是校队里最懂我的人。"
    "他停了一下。"
    z "但有些位置，是留给别人的。"
    w "……什么位置？"
    z "你说呢。"
    "他笑了一下，越过我上楼。"
    "我站在原地，听见自己的心跳，慢慢变快。"
    jump ch5_bakery

label ch5_probe:
    "我装作不经意地问陈文琦。"
    w "陈昱恺和陈子涵，关系很好？"
    q "从小一起长大的。昱恺这个人，看着冷，其实挺照顾子涵。"
    w "那……他们有没有……"
    q "班长。"
    "陈文琦把相机收进包里，看了我一眼。"
    q "有些事，别人说一百遍，都不如你自己去问一句。"
    "我没说话。"
    q "还有。"
    q "你刚才问的时候，眼睛一直看着窗外。"
    q "子涵今天在球场，不在窗外。"
    show wenqi goofy at pos_right
    with dissolve
    "我：“……”"
    "陈文琦这个人，真的很讨厌。"
    jump ch5_bakery

label ch5_delete:
    "我按下删除键。"
    "屏幕上跳出一行字：确定删除这张照片吗？"
    "我盯着那行字，很久。"
    "最后还是没有按下去。"
    "我把相机还给陈文琦。"
    w "你留着吧。"
    q "嗯。"
    "他什么都没问。"
    "那天晚上，我梦见自己站在操场上，看着两个人影越走越远。"
    "我想喊，却发不出声音。"
    jump ch5_bakery

label ch5_bakery:
    scene bg bakery
    with fade
    play music "audio/bgm_bakery.mp3" fadeout 1.0 fadein 1.5 loop
    show yuexin smile at pos_left
    with dissolve
    "晚自习前，我去了趟面包坊。"
    "玻璃柜里只剩最后两个菠萝包。"
    "我买了一个，转身的时候，看见陈子涵站在门口。"
    show zihan smile at pos_right
    with dissolve
    z "班长。"
    w "你也来买面包？"
    z "嗯。"
    "他看了看玻璃柜，又看了看我手里的纸袋。"
    z "最后一个？"
    w "……还有一个。"
    "我把纸袋递过去。"
    w "给你。"
    z "你不吃？"
    w "我减肥。"
    "他看了我两秒，接过纸袋，从里面把菠萝包掰成两半。"
    z "一人一半。"
    "酥皮掉了他一手。"
    "我低头咬了一口，甜得有点过分。"
    z "王阅心。"
    w "嗯？"
    z "明天的运动会，你站哪边？"
    w "……什么哪边？"
    z "跑道边。"
    z "我想在人群里看见你。"
    "面包坊的灯很暖。"
    "我差点被那口菠萝包噎住。"
    jump ch5_5_bakery

label ch6_dorm:
    $ chapter = 6
    show screen chapter_card("第六章", "寝室楼下的路灯", "深夜 · 寝室")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    scene bg dorm
    with fade
    play music "audio/bgm_dorm.mp3" fadeout 1.0 fadein 1.5 loop
    "寝室楼下的路灯，把树影照得像一片海。"
    "我坐在床沿，手机屏幕亮了又暗，暗了又亮。"
    "陈子涵的头像是一只篮球，黑色的，看不出什么表情。"
    "我打了很多字，又删掉。"
    "最后只发了一句：今天篮球赛，恭喜。"
    "过了很久，他回了。"
    $ quick_menu = False
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ preferences.afm_enable = False
    hide screen affection_meter
    call screen phone_night
    with dissolve
    $ quick_menu = True
    show screen affection_meter
    "我把手机扣在被子上，翻了个身。"
    "上铺的室友翻了个身，床板吱呀响了一声。"
    "我又把手机拿起来。"
    "对话框里，光标一闪一闪。"
    "我打了一行字。"
    "「其实我……」"
    "又删掉。"
    "又打。"
    "「明天运动会，我有话想跟你说。」"
    "发送。"
    "这一次，他没有立刻回。"
    "我盯着屏幕，直到眼睛发酸。"
    "十分钟后，手机震了一下。"
    "陈子涵：「好。」"
    "就一个字。"
    "我把脸埋进枕头里，笑了很久。"
    menu:
        "「明天见。」":
            $ gain(10)
            jump ch6_yes
        "「你也早点睡。」":
            $ gain(2)
            jump ch6_soft
        "关掉手机，假装什么都没发生。":
            $ gain(-6)
            jump ch6_hide

label ch6_yes:
    "我回他：明天见。"
    "他秒回了一个「嗯」。"
    "然后又是一条。"
    "「王阅心。」"
    "「明天别迟到。」"
    "我看着那四个字，忽然觉得，寝室楼下的路灯也没那么冷了。"
    "那天晚上，我失眠到凌晨两点。"
    "脑子里反复排练明天要说的话。"
    "「陈子涵，我喜欢你。」"
    "太直白。"
    "「陈子涵，你能不能考虑一下我？」"
    "太卑微。"
    "「陈子涵，你昨天说，有些位置是留给别人的。」"
    "「那个位置，能不能是我？」"
    "我翻来覆去，最后把脸埋进被子里，小声骂了自己一句。"
    w "王阅心，你完了。"
    jump ch6_physics

label ch6_soft:
    "我回他：你也早点睡。"
    "他回了一个「晚安」。"
    "我盯着那两个字，心里那点刚刚鼓起来的勇气，又慢慢瘪下去。"
    "也许他只是把我当班长。"
    "也许那句「一直有看」，只是随口一说。"
    "我关掉手机，闭上眼睛。"
    "窗外的路灯透过窗帘，在天花板上投下一小块暖黄色的光。"
    "像一颗很远的星星。"
    jump ch6_physics

label ch6_hide:
    "我关掉手机，把它塞到枕头底下。"
    "假装自己已经睡着了。"
    "假装明天什么都不会发生。"
    "假装那一点点喜欢，只要不说出口，就可以当作没有。"
    "可是心跳不会骗人。"
    "它在黑暗里，一下一下，敲得很响。"
    jump ch6_physics

label ch7_sports:
    $ chapter = 7
    show screen chapter_card("最终章", "运动会", "十月 · 操场")
    with dissolve
    pause 1.8
    hide screen chapter_card
    with dissolve
    scene bg track
    with fade
    play music "audio/bgm_sports.mp3" fadeout 1.0 fadein 1.0 loop
    show yuexin medals at pos_left
    with dissolve
    "运动会那天，天很蓝。"
    "操场上全是人，广播里循环播放着各班交上来的加油稿。"
    "201 班的看台在最东边，红白相间的班旗被风吹得猎猎作响。"
    "王嘉程把三块奖牌全挂在我脖子上，说班长得替班级戴着。"
    show jiacheng at pos_right with dissolve
    j "班长！水！水！运动员要检录了！"
    w "来了。"
    "我抱着一箱矿泉水，从看台上跑下去。"
    "跑到一半，看见陈子涵站在跑道边。"
    "白色校服，胸前别着 0424 的号码布。"
    "他正在系鞋带，陈昱恺蹲在旁边，帮他别好号码布。"
    hide jiacheng
    show zihan body at pos_right
    with dissolve
    y "别紧张。"
    z "我没紧张。"
    y "你鞋带系反了。"
    z "……"
    "陈昱恺笑了一下，伸手替他把鞋带重新系好。"
    "动作很自然。"
    "自然得像做过很多次。"
    "我站在十米外，抱着那箱水，忽然不知道要不要过去。"
    "陈文琦不知什么时候走到我旁边，举起相机。"
    q "班长，你不过去？"
    w "……人太多了。"
    q "你以前可不是这么说的。"
    "他按下快门。"
    "我下意识挡住脸。"
    w "别拍我。"
    q "我拍的是青春。"
    "枪响了。"
    "陈子涵像一支箭一样冲出去。"
    "看台上的人全站起来，喊声铺天盖地。"
    "我抱着水，站在跑道边，看着他一圈一圈地跑。"
    "最后一圈，他排在第二。"
    "经过我面前的时候，他偏过头，看了我一眼。"
    "很短。"
    "短到我差点以为是自己看错了。"
    "然后他加速，超过了前面那个人。"
    "冲线的时候，全场都在喊。"
    "我听见自己的声音，混在人群里。"
    w "陈子涵——！"
    "他弯着腰，双手撑着膝盖，喘得说不出话。"
    "陈昱恺第一个走过去，把毛巾搭在他肩上。"
    "我站在原地，抱着那瓶早就准备好的水。"
    "瓶身被我握得发烫。"
    "陈文琦在我身后说："
    q "班长，再不去，水就凉了。"
    "我深吸了一口气。"
    "跑道上，陈子涵直起身，朝这边看过来。"
    "他看见了我。"
    "然后他笑了一下。"
    "和那天在篮球场上一样。"
    "很轻，很短。"
    "像夏天傍晚忽然吹过来的一阵风。"
    "我朝他走过去。"

    if affection >= 80:
        "心跳得很厉害。"
        "但我没有再停下。"
        menu:
            "把水递给他，说：「陈子涵，我喜欢你。」":
                jump ending_true
            "把水递给他，说：「加油。」":
                jump ending7
            "把信塞给他，转身跑掉。":
                jump ending7
    elif affection >= 40:
        "我朝他走过去，却在离他三步远的地方停下了。"
        "有些话，错过了最适合说出口的那个瞬间，就再也说不出来了。"
        jump ending7
    else:
        "走到一半，我忽然停住了。"
        "陈昱恺正低头跟他说着什么，他一边听，一边笑。"
        "那个笑，和刚才看我的那一个，好像没有什么不同。"
        "我低头看了看手里的水。"
        "最终还是没有递出去。"
        jump ending_false

label ending_true:
    $ quick_menu = False
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ preferences.afm_enable = False
    hide screen affection_meter
    "我把水递给他。"
    w "陈子涵。"
    "他接过水，拧开，喝了一大口。"
    z "嗯。"
    w "我喜欢你。"
    "操场上很吵。"
    "广播在念下一个项目的检录名单，看台上有人在敲鼓。"
    "我不知道他有没有听清。"
    "他握着水瓶，愣在原地。"
    "水从瓶口晃出来一点，打湿了他的手指。"
    z "……你再说一遍。"
    w "我说，我喜欢你。"
    "这一次，我的声音很稳。"
    z "从什么时候开始的？"
    w "不知道。"
    w "可能是你物理卷子全选 B 的那天。"
    "他低下头，笑了。"
    "肩膀一抖一抖的。"
    z "王阅心。"
    w "嗯？"
    z "你知不知道，我为什么每次都把作业拖到最后？"
    w "……因为懒。"
    z "因为你在。"
    "我愣住了。"
    z "你每次来催作业，都会在第三排站一会儿。"
    z "有时候是两分钟，有时候是五分钟。"
    z "我算过。"
    w "……你算这个干什么？"
    z "因为我在等你先开口。"
    "他抬起头，眼睛很亮。"
    z "结果你比我还慢。"
    "我张了张嘴，什么也没说出来。"
    "陈文琦的相机在旁边响了一下。"
    q "这张不错。"
    "王嘉程在看台上喊："
    j "在一起！在一起！"
    "陈子涵抬手，把毛巾盖在我头上。"
    z "别理他们。"
    "毛巾上有汗味，还有一点洗衣粉的味道。"
    "我没有把它拿下来。"
    "因为我在笑。"
    "笑得停不下来。"

    scene bg black
    with fade
    stop music fadeout 2.0
    show screen chapter_card("尾声", "夏天没有结束", "一年后 · 大成中学")
    with dissolve
    pause 2.0
    hide screen chapter_card
    with dissolve
    scene bg gate
    with fade
    play music "audio/bgm_true.mp3" fadein 2.0 loop
    "运动会结束那天，陈文琦把我和陈子涵叫到教学楼下，拍了一张合照。"
    "照片里，我穿着那条红裙子，陈子涵站在旁边，笑得像个傻子。"
    "照片背面，他写了一行字。"
    "「201 班，陈子涵，17 分。王阅心，心动 1 次。」"
    "字迹是我的。"
    "下面还有一行，是他的。"
    "「不止 1 次。」"
    "再后来，我们都考上了不错的大学。"
    "他在北方，我在南方。"
    "暑假回来的第一天，他带我去看了一场球。"
    "散场的时候，他牵着我的手，走过空荡荡的球场。"
    z "王阅心。"
    w "嗯？"
    z "明年夏天，还来吗？"
    w "来。"
    "我回答得很快。"
    "因为有些夏天，一旦开始，就不想让它结束。"

    scene cg_couple
    with fade
    "照片里，是 201 班的夏天。"
    "也是我们的。"
    $ persistent.true_end = True
    $ persistent.e1 = True
    $ renpy.save_persistent()
    show screen ending_card("真结局", "夏天没有结束")
    with dissolve
    pause 4.0
    hide screen ending_card
    with fade
    "—— 真结局 · 夏天没有结束 ——"
    call ending_egg
    jump ending_exit

label ending_false:
    $ quick_menu = False
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ preferences.afm_enable = False
    hide screen affection_meter
    "我把水递给他。"
    w "……加油。"
    "他接过水，笑了笑。"
    z "谢谢班长。"
    "就三个字。"
    "我站在跑道边，看着他转身走向陈昱恺。"
    "陈昱恺把毛巾搭在他肩上，低头说了句什么。"
    "陈子涵抬手，锤了他一下。"
    "两个人一起笑起来。"
    "那种笑，很轻松。"
    "轻松得像全世界只剩下他们两个人。"
    "我忽然觉得自己像个局外人。"
    "广播里在念下一个项目。"
    "我转身，往看台走。"
    "手机在口袋里震了一下。"

    scene bg stand
    with fade
    play music "audio/bgm_false.mp3" fadeout 2.0 fadein 2.0 loop
    "我坐在看台最上面一排，打开手机。"
    "是陈子涵发来的消息。"
    "「班长，谢谢你一直以来的照顾。」"
    "「有件事，我想第一个告诉你。」"
    "「我和昱恺在一起了。」"
    "我盯着那行字，看了很久。"
    "久到屏幕自动暗下去。"
    "我重新点亮，又看了一遍。"
    "然后我打字。"
    "「恭喜。」"
    "想了想，又加了两个字。"
    "「要幸福。」"
    "发送。"
    "过了一会儿，他回了一张照片。"
    "是陈昱恺。"
    "站在教室中间，双手比着耶，笑得眼睛都眯起来。"
    "「他说，这是今天最开心的一张。」"
    "「谢谢你，班长。」"
    "我把手机扣在膝盖上。"
    "风从操场那边吹过来，带着塑胶跑道和青草的味道。"
    "看台下，有人在喊陈子涵的名字。"
    "他跑过去，背影很快混进人群里。"
    "我忽然想起那天在石桥上，他问我："
    "「你有没有想过，不做班长的时候，是什么样子？」"
    "那时候我没回答。"
    "现在我知道了。"
    "不做班长的时候，我只是一个普通的、喜欢过一个人的女孩。"
    "会因为他多看了一眼而开心一整天。"
    "会因为他和别人走得近而胡思乱想。"
    "会把一瓶水握到发烫，还是没有递出去。"
    "我把那瓶没送出去的水，放在脚边。"
    "瓶身上凝着一层水珠。"
    "像夏天流的汗，也像没掉下来的眼泪。"

    scene cg_yunkai
    with fade
    "照片里的陈昱恺，还在笑。"
    "双手比着耶，身后是 201 班的黑板和书架。"
    "那是他们的夏天。"
    "不是我的。"
    "但我还是把这张照片保存了下来。"
    "因为青春大概就是这样："
    "不是每一场暗恋都有回音。"
    "但每一个夏天，都真的来过。"
    $ persistent.false_end = True
    $ persistent.e2 = True
    $ renpy.save_persistent()
    show screen ending_card("假结局", "未寄出的信")
    with dissolve
    pause 4.0
    hide screen ending_card
    with fade
    "—— 假结局 · 未寄出的信 ——"
    call ending_egg
    jump ending_exit

label ending_egg:
    scene bg black
    with fade
    show screen chapter_card("彩蛋", "制作者与 DSH", "通关纪念")
    with dissolve
    pause 1.8
    hide screen chapter_card
    with dissolve

    scene cg_dog
    with fade
    "对了，还有一件事。"
    "这只白色的小狗，就是本作的制作者。"
    "照片、音乐，以及所有奇怪的想法，都是它提供的。"
    "我负责把它想出来的东西写成剧本。"

    scene cg_meme
    with fade
    "至于这些回复……"
    "求你们不要再嘲笑这些回复了。"
    "这些回复，是 DSH 花了好多 token 想的。"
    "这个 galgame，从剧本到程序，也都是 DSH 一点点搭出来的。"

    "—— 彩蛋结束 ——"
    return


screen end_exit_screen():
    modal True
    zorder 600

    add Solid("#100b09")

    vbox:
        align (0.5, 0.5)
        spacing 18
        text "故事结束" font "fonts/simkai.ttf" size 50 color "#f1d6c2" xalign 0.5
        text "感谢游玩《大成中学的夏天》" size 20 color "#bba891" xalign 0.5
        null height 8
        textbutton "退出游戏":
            action Quit(confirm=False)
            xsize 260
            ysize 58
            xalign 0.5
            text_size 22
            text_color "#ffffff"
            background Solid("#b3505f")
            hover_background Solid("#c96b78")
        textbutton "返回标题":
            action Return()
            xsize 260
            ysize 50
            xalign 0.5
            text_size 19
            text_color "#e8d6c6"
            background Solid("#3a2620")
            hover_background Solid("#51342b")

    key "game_menu" action Return()


label ending_exit:
    if renpy.android or renpy.variant("android"):
        call screen end_exit_screen
    $ _skip_word_app_once = True
    return
