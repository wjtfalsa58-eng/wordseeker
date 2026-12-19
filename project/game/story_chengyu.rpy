# -*- coding: utf-8 -*-
# 王承钰线：独立男性校园三角恋故事。
# 本文件只使用王承钰、徐宽、林乾浩与路人甲/乙，不出现王阅心线人物。

label ch_cy_1:
    $ quick_menu = True
    $ cy_affection = 10
    $ mouse_affection = 5
    $ cy_lean_mouse = False
    $ chapter = 1
    stop music fadeout 1.0
    show screen touch_notice
    show screen cy_meter
    scene bg classroom
    with fade
    play music "audio/bgm_cy_main.mp3" fadein 1.2 loop
    "我叫王承钰，大成中学 201 班。"
    "成绩中等，话不多，存在感大概和教室后排的扫把差不多。"
    "如果非要说我有什么特别的地方，那就是——"
    "我喜欢徐宽。"
    "徐宽坐我斜前方，靠窗。"
    "他打篮球，笑起来很亮，校服外套永远搭在椅背上，像一面懒洋洋的旗。"
    "而他的同桌，是林乾浩。"
    show linqianhao at pos_left
    show xukuan2 at pos_right
    with dissolve
    "林乾浩，外号老鼠。"
    "个子不高，戴眼镜，嘴很毒，和徐宽形影不离。"
    "他们有自己的小圈子：一起吃饭，一起打球，一起在晚自习传纸条。"
    "我坐在圈外，像一个多余的标点符号。"
    pa "王承钰又在看徐宽了。"
    pb "他哪天不看？"
    pa "你说他到底是喜欢徐宽，还是喜欢看徐宽和老鼠坐一起？"
    pb "……你别说了，我有点心疼他。"
    "我把头埋进臂弯里，假装在睡觉。"
    "徐宽忽然回头。"
    xk "王承钰。"
    "我猛地抬头。"
    cy "……啊？"
    xk "你橡皮借我一下。"
    "我手忙脚乱地翻笔袋，把整盒橡皮都递了过去。"
    xk "……我只要一块。"
    cy "都、都给你。"
    "他愣了一下，笑了。"
    xk "谢了。"
    "他把橡皮在手里抛了一下，转回去。"
    "老鼠趴在桌上，侧着脸看我。"
    lq "王承钰。"
    cy "嗯？"
    lq "你脸红了。"
    cy "……没有。"
    lq "有。"
    "他笑得很欠揍。"
    "我低下头，耳朵烧得厉害。"
    "那时候我还不知道，这个小圈子，会把我卷进去。"
    "也不知道，坐在徐宽旁边的老鼠，后来会喜欢上我。"

    menu:
        "第二天主动找徐宽搭话。":
            $ cy_gain(6)
            "第二天早读前，我故意绕到徐宽桌边。"
            cy "昨天的橡皮……还你。"
            xk "你不是说都给我了吗？"
            cy "……那、那这块是新的。"
            "徐宽接过橡皮，翻来覆去看了两遍。"
            xk "阿钰，你有没有发现，你跟我说话的时候，总是不敢看我。"
            cy "……有吗？"
            xk "有。"
            "他撑着下巴，笑得很坏。"
            xk "以后多看看我，就习惯了。"
            "我差点把书包带拽断。"
            jump ch_cy_1_end
        "放学去篮球场看他们打球。":
            $ cy_gain(4)
            $ mouse_gain(2)
            "放学后，我抱着书包去了篮球场。"
            "徐宽在场上跑，老鼠坐在场边记分。"
            "看见我，老鼠抬手挥了挥。"
            lq "阿钰，过来坐。"
            "我坐在他旁边，看徐宽投进一个三分。"
            "徐宽回头，朝我们这边笑了一下。"
            "我不知道他是在看老鼠，还是在看我。"
            jump ch_cy_1_end
        "继续远远看着，不打扰。":
            $ mouse_gain(2)
            "我什么都没做。"
            "第二天，第三天，我还是坐在原位，看他们一起吃饭、一起打球。"
            "老鼠偶尔会回头看我一眼，像是想说什么，又没说。"
            "我以为这样就不会被卷进去。"
            "但我错了。"
            jump ch_cy_1_end

label ch_cy_1_end:
    scene bg corridor
    with fade
    show wangchengyu at pos_center
    with dissolve
    "路过走廊的仪容镜，我停下来。"
    "镜子里的人，还是那副没什么存在感的样子。"
    "但今天，我想试着往前站一步。"
    hide wangchengyu
    with dissolve
    scene bg classroom
    with fade
    show screen chapter_card("王承钰线", "第二章 · 破冰", "小组作业")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    jump ch_cy_2

label ch_cy_2:
    scene bg classroom
    with fade
    play music "audio/bgm_cy_main.mp3" fadein 0.8 loop
    show linqianhao at pos_left
    show xukuan2 at pos_right
    with dissolve
    "班主任重新分组，我、徐宽、老鼠被分到一起做物理实验。"
    "我抱着器材站在桌边，不知道该把手放哪。"
    xk "王承钰，你站那么远干嘛？"
    cy "……我怕碰坏。"
    xk "碰坏了我赔。"
    lq "你拿什么赔？你上周还把实验室的电流表烧了。"
    xk "那是电流表先动的手。"
    "我忍不住笑出声。"
    "徐宽看了我一眼。"
    xk "你笑起来挺好看的。"
    "我手里的导线差点掉地上。"
    lq "徐宽，你别调戏人家。"
    xk "我这是陈述事实。"
    "老鼠翻了个白眼。"
    "那天实验做得一塌糊涂，但我们三个第一次像真正的同桌一样，吵吵闹闹地待了一下午。"
    show xukuan at pos_right
    with dissolve
    xk "走，看我们打球。"
    cy "我不会。"
    xk "不用会，站着看就行。"
    "我抱着篮球，跟在他们后面。"
    "夕阳把操场照成橘红色。"
    "徐宽在球场上跑起来的时候，像换了一个人。"
    "老鼠坐在场边，一边喝水一边吐槽。"
    lq "徐宽，你这个球打得跟物理卷子一样，全选 B。"
    xk "你懂什么，这叫概率流打法。"
    "我坐在老鼠旁边，笑得停不下来。"
    "那是我第一次觉得，自己离他们很近。"

    menu:
        "留下来帮徐宽补物理。":
            $ cy_gain(8)
            "那天之后，我每天放学都留下来，给徐宽讲物理。"
            "他其实不笨，只是懒得把步骤写完整。"
            "我拿笔敲他的卷子。"
            cy "这里，先受力分析。"
            xk "王老师，你好严格。"
            cy "……别叫我王老师。"
            xk "那叫什么？"
            cy "……随便。"
            "他撑着下巴看我，笑得很慢。"
            xk "阿钰。"
            "我手一抖，在卷子上画了一道长长的线。"
            jump ch_cy_2_end
        "陪老鼠去小卖部。":
            $ mouse_gain(8)
            $ cy_gain(2)
            "老鼠把篮球丢给徐宽，拉着我往小卖部走。"
            lq "别理他，他打球能打到天黑。"
            cy "你不用陪他？"
            lq "他有人陪。"
            "老鼠买了两根冰棍，递给我一根。"
            "我们坐在小卖部台阶上，看操场上的徐宽投篮。"
            lq "王承钰。"
            cy "嗯？"
            lq "你是不是喜欢徐宽？"
            "我差点被冰棍噎住。"
            cy "……很明显吗？"
            lq "明显得我都替你着急。"
            "他说完，低头咬了一口冰棍。"
            "我总觉得，他那天的笑有点勉强。"
            jump ch_cy_2_end
        "请他们两个喝汽水。":
            $ cy_gain(5)
            $ mouse_gain(5)
            "我跑去小卖部，买了三瓶汽水。"
            "徐宽和老鼠一人一瓶，我留一瓶。"
            xk "阿钰请客？"
            cy "……嗯。"
            lq "那我以后天天跟你混。"
            xk "你想得美。"
            "我们坐在看台上，碰了一下瓶子。"
            "玻璃瓶发出很轻的一声响。"
            "像某种开始的信号。"
            jump ch_cy_2_end

label ch_cy_2_end:
    "从那天起，我不再只是旁观者。"
    "我们一起吃饭，一起值日，一起在晚自习传纸条。"
    "徐宽会在打球的时候回头找我，老鼠会在小卖部给我留一根冰棍。"
    "我以为，日子会一直这样下去。"
    "直到我发现自己越来越贪心。"
    "我不只想站在他们旁边。"
    "我想站在徐宽身边。"
    show screen chapter_card("王承钰线", "第三章 · 第一次告白", "校门口")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    jump ch_cy_3

label ch_cy_3:
    scene bg gate
    with fade
    play music "audio/bgm_cy_main.mp3" fadein 0.8 loop
    show xukuan2 at pos_right
    with dissolve
    "周五放学，我在校门口叫住徐宽。"
    "老鼠去车棚推车了，只有我们两个。"
    xk "阿钰？你怎么还没走？"
    cy "……我有话跟你说。"
    "他停下来，看着我。"
    "夕阳把他的影子拉得很长。"
    menu:
        "今天就说出口。":
            $ cy_gain(10)
            cy "徐宽，我喜欢你。"
            "他愣住了。"
            "我听见自己的心跳，像有人在教室后排敲桌子。"
            jump ch_cy_3_after
        "先写一张纸条给他。":
            $ cy_gain(4)
            "我把写好的一封信塞进他书包侧袋。"
            "他掏出来，展开，看了很久。"
            "然后抬起头。"
            jump ch_cy_3_after

label ch_cy_3_after:
    show xukuan2 at pos_right
    xk "……阿钰。"
    "他的声音很轻。"
    xk "对不起。"
    cy "……为什么？"
    xk "我喜欢老鼠。"
    "我早就知道。"
    "可真的听见的时候，还是像被人从楼梯上推了下去。"
    xk "我不是故意要让你难堪。"
    xk "我只是……不想骗你。"
    "我低下头，看着自己的鞋尖。"
    "过了很久，我听见自己说："
    cy "我知道了。"
    cy "但我不会收回。"
    xk "……什么？"
    cy "我说，我不会收回。"
    "我抬起头，看着他。"
    cy "你可以喜欢老鼠。"
    cy "我也可以继续喜欢你。"
    "徐宽张了张嘴，没说出话。"
    "身后传来自行车链条的声音。"
    show linqianhao at pos_left
    with dissolve
    "老鼠推着车，停在几步外。"
    "他大概都听见了。"
    lq "……走了。"
    "他看了我一眼，那眼神很复杂。"
    "那天之后，我们三个还是照常一起吃饭、一起打球。"
    "但有些东西，已经不一样了。"
    show screen chapter_card("王承钰线", "第四章 · 三角", "天台")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    jump ch_cy_4

label ch_cy_4:
    scene bg balcony
    with fade
    play music "audio/bgm_cy_sad.mp3" fadein 1.2 loop
    show linqianhao at pos_left
    with dissolve
    "月考后的傍晚，老鼠把我叫到教学楼天台。"
    "他很少这么认真。"
    cy "怎么了？"
    lq "王承钰。"
    "他深吸了一口气。"
    lq "我喜欢你。"
    "风从栏杆外面吹过来，把他的刘海吹乱了。"
    "我看着他，一时间说不出话。"
    lq "你别这么看我。"
    lq "我知道你喜欢徐宽。"
    lq "我也知道，我这样很混蛋。"
    lq "他是我同桌，是我最好的朋友。"
    lq "可我就是……喜欢你。"
    "他低下头，笑了一下。"
    lq "你说，我是不是很可笑？"

    menu:
        "温柔地拒绝他。":
            $ mouse_gain(8)
            cy "老鼠。"
            cy "谢谢你告诉我。"
            cy "但我喜欢徐宽。"
            cy "从很久以前就喜欢。"
            "他点了点头，像是早就知道答案。"
            lq "嗯。"
            lq "我就问问。"
            jump ch_cy_4_after
        "明确地告诉他，不要再等。":
            $ mouse_gain(3)
            $ cy_gain(2)
            cy "老鼠，别在我身上浪费时间。"
            cy "我不会喜欢你。"
            "他愣了一下，然后笑了。"
            lq "你还真直接。"
            lq "行，我知道了。"
            jump ch_cy_4_after
        "沉默很久，说“让我想想”。":
            $ mouse_gain(5)
            "我没有立刻回答。"
            "老鼠看着我，眼神一点一点暗下去。"
            lq "……算了。"
            lq "你不用想。"
            lq "你的答案，都写在脸上了。"
            jump ch_cy_4_after
        "没有推开他，承认自己也动摇了。":
            $ mouse_gain(15)
            $ cy_lean_mouse = True
            "老鼠说完，没有再看我。"
            "他转身要走。"
            "我伸手，拉住了他的袖子。"
            "他停住了。"
            lq "……王承钰？"
            cy "我不知道。"
            cy "我现在真的不知道。"
            "他回过头，眼睛很红。"
            lq "那你别拉我。"
            lq "你一拉，我就走不了了。"
            "我松开了手。"
            "他没有再说话，下楼去了。"
            jump ch_cy_4_after

label ch_cy_4_after:
    "老鼠转身往楼梯口走。"
    "走了两步，又停下来。"
    lq "王承钰。"
    cy "嗯。"
    lq "徐宽最近，一直在看你。"
    "我愣住了。"
    lq "他以前不是这样的。"
    lq "他以前只看我。"
    "他说完，没有回头，下楼去了。"
    "我站在天台上，风很大。"
    "楼下，徐宽站在操场边，仰头看着我。"
    show xukuan at pos_right
    with dissolve
    "他朝我挥了挥手。"
    "那一刻，我忽然不知道该对谁心软。"
    show screen chapter_card("王承钰线", "第五章 · 选择", "操场 / 天台")
    with dissolve
    pause 1.6
    hide screen chapter_card
    with dissolve
    jump ch_cy_5

label ch_cy_5:
    scene bg track
    with fade
    play music "audio/bgm_cy_end.mp3" fadein 1.5 loop
    "第二天傍晚，徐宽在操场边，老鼠在天台。"
    "两个人的名字，在我心里各占一半。"
    "我站在教学楼和操场之间，忽然不知道该往哪边走。"
    "徐宽好感：[cy_affection]    林乾浩好感：[mouse_affection]"
    "（徐宽线需要徐宽好感 ≥ 25；林乾浩线需要林乾浩好感 ≥ 20）"

    menu:
        "去操场，找徐宽。":
            if cy_affection >= 25:
                jump cy_end_xu
            "我走到操场边，看见徐宽和老鼠坐在看台上。"
            "老鼠不知道说了什么，徐宽笑了一下。"
            "那个笑，和以前一样。"
            "我停下了脚步。"
            jump cy_end_side
        "去天台，找林乾浩。":
            if mouse_affection >= 20:
                jump cy_end_mouse
            "我爬上三楼，天台的门锁着。"
            "风从门缝里灌出来，里面没有人。"
            "我站在门口，站了很久。"
            jump cy_end_side
        "谁也不找，把这份喜欢收起来。":
            jump cy_end_side

label cy_end_xu:
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ preferences.afm_enable = False
    scene bg track
    with fade
    play music "audio/bgm_cy_end.mp3" fadein 1.5 loop
    show xukuan at pos_right
    with dissolve
    "第二天傍晚，徐宽在操场边等我。"
    "他手里拿着两瓶汽水，像我们第一次一起看球那天。"
    xk "阿钰。"
    cy "嗯。"
    xk "老鼠跟我说了。"
    "我低下头。"
    cy "……对不起。"
    xk "你道什么歉？"
    cy "我拒绝了老鼠。"
    xk "我知道。"
    "他把汽水递给我。"
    xk "我以前喜欢老鼠。"
    xk "觉得他聪明，嘴毒，跟别人都不一样。"
    xk "后来你来了。"
    xk "你每天留下来给我讲物理，给我带汽水，陪我输球。"
    xk "我一开始以为，你只是人好。"
    xk "后来我发现，我打球的时候会先找你。"
    xk "你不在，我就觉得没意思。"
    "他停了一下。"
    xk "阿钰，我好像也喜欢你。"
    "我抬起头，看见他耳朵红了。"
    "和我们第一次说话那天一样。"
    cy "……你说什么？"
    xk "我说，我喜欢你。"
    xk "这一次，不是对老鼠的那种喜欢。"
    "我握着汽水瓶，半天没说话。"
    "风从操场那头吹过来，带着塑胶跑道和青草的味道。"
    cy "徐宽。"
    xk "嗯。"
    cy "我等这句话，等了很久。"
    "他笑了。"
    "然后伸手，把我抱进怀里。"
    "汽水洒了一点，落在我们鞋面上。"
    "远处，路人甲和路人乙在看台上探出头。"
    pa "在一起了！"
    pb "我就说吧！"
    pa "那老鼠呢？"
    pb "……别问了。"
    "我偏过头，看见教学楼三楼的走廊上，站着一个熟悉的身影。"
    "老鼠靠着栏杆，看着我们。"
    "他没有笑，也没有走。"
    "过了很久，他抬起手，朝我们挥了挥。"
    "然后转身，走进了走廊的阴影里。"
    "那天之后，老鼠申请换了座位。"
    "他还是会和我们一起打球，一起吃饭，但总会在某个时刻先走。"
    "有一次，我在小卖部遇见他。"
    "他买了两根冰棍，递给我一根。"
    lq "恭喜啊。"
    cy "……谢谢。"
    lq "对我好点。"
    cy "什么？"
    lq "对徐宽好点。"
    "他咬了一口冰棍，笑了笑。"
    lq "他这个人，看着大大咧咧，其实很容易认真。"
    cy "我知道。"
    lq "那就好。"
    "他摆摆手，走了。"
    "我站在原地，看着他的背影。"
    "忽然觉得，这个夏天，有人得到了，有人失去了。"
    "而我，会好好接住我得到的那一份。"
    scene cg_cy_xu
    with fade
    "很多年以后，我和徐宽站在花架下。"
    "他还是笑得很亮，像那年操场上投进三分球的样子。"
    "我握紧他的手。"
    "这一次，不用再隔着人群看了。"
    hide screen cy_meter
    show screen ending_card("王承钰线", "徐宽 · 修成正果")
    with dissolve
    pause 4.0
    hide screen ending_card
    $ persistent.cy_end_xu = True
    $ persistent.cy_clear = True
    $ renpy.save_persistent()
    jump ending_exit


label cy_end_mouse:
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ preferences.afm_enable = False
    scene bg balcony
    with fade
    play music "audio/bgm_cy_end.mp3" fadein 1.5 loop
    show linqianhao at pos_left
    with dissolve
    "我推开天台的门。"
    "老鼠站在栏杆边，背对着我。"
    "听见脚步声，他回过头。"
    lq "……你怎么来了？"
    cy "来找你。"
    lq "徐宽呢？"
    cy "在操场。"
    "他看着我，眼神很警惕。"
    lq "你不是喜欢他吗？"
    "我没有马上回答。"
    "风从我们之间穿过去。"
    cy "我以为，我只喜欢他。"
    cy "可是我被拒绝的时候，是你坐在楼梯口陪我。"
    cy "我打球输了，是你把冰棍塞给我。"
    cy "我每次回头，你都在。"
    "老鼠的嘴唇动了动。"
    lq "你别说了。"
    cy "我要说。"
    cy "我分不清是感动还是喜欢。"
    cy "但我知道，如果我今天不来，我会后悔。"
    "他低下头，很久没有说话。"
    "再抬起头的时候，眼睛红了。"
    lq "王承钰。"
    cy "嗯。"
    lq "我讨厌你。"
    lq "你让我等了这么久。"
    "我走过去，抱住他。"
    "他僵了一下，然后慢慢抬起手，回抱住我。"
    "楼下，徐宽站在操场边，仰头看着天台。"
    show xukuan at pos_right
    with dissolve
    "他看了我们很久。"
    "然后笑了一下，朝我们挥了挥手。"
    "转身走了。"
    "那天之后，老鼠没有再申请换座位。"
    "他坐回徐宽旁边，但下课之后，会来找我。"
    "我们一起吃饭，一起走夜路，一起在小卖部买两根冰棍。"
    "徐宽还是我们的朋友。"
    "只是有时候，他会看着我们，笑着摇头。"
    lq "他是不是后悔了？"
    cy "后悔什么？"
    lq "后悔没早点发现你有多好。"
    "我踢了他一脚。"
    "他笑着躲开。"
    scene cg_cy_mouse
    with fade
    "很多年以后，我和林乾浩站在花架下。"
    "他穿着白西装，还是那副欠揍的表情。"
    "我握紧他的手。"
    "这个夏天，我选了一个会一直回头看我的人。"
    hide screen cy_meter
    show screen ending_card("王承钰线", "林乾浩 · 另一种夏天")
    with dissolve
    pause 4.0
    hide screen ending_card
    $ persistent.cy_end_mouse = True
    $ persistent.cy_clear = True
    $ renpy.save_persistent()
    jump ending_exit


label cy_end_side:
    $ renpy.config.skipping = None
    $ preferences.skip_unseen = False
    $ preferences.afm_enable = False
    scene bg track
    with fade
    play music "audio/bgm_cy_sad.mp3" fadein 1.5 loop
    "我谁也没有找。"
    "我在看台最后一排坐下，看着操场。"
    "徐宽和老鼠坐在球场边，一人一瓶汽水。"
    "老鼠不知道说了什么，徐宽低头笑了一下。"
    "那个笑，我以前见过很多次。"
    "只是这一次，不是对我。"
    "我站起来，准备走。"
    "身后传来老鼠的声音。"
    lq "徐宽。"
    "我停住了。"
    lq "你是不是傻？"
    lq "我喜欢你这么久，你一点都看不出来？"
    "徐宽没有说话。"
    "过了很久，我听见他说："
    xk "……我以为你喜欢王承钰。"
    lq "我是喜欢他。"
    lq "可我也喜欢你。"
    lq "你们两个，我一个都放不下。"
    "球场边安静了很久。"
    "然后，徐宽笑了。"
    xk "那现在呢？"
    lq "现在……"
    "老鼠的声音低下去。"
    "我没有回头。"
    "我沿着看台的台阶，一级一级往下走。"
    "风把他们的声音吹散了。"
    "后来，我听说他们在一起了。"
    "再后来，我收到一张请柬。"
    scene cg_cy_side
    with fade
    "婚礼那天，我坐在最后一排。"
    "徐宽穿着黑西装，老鼠站在他旁边。"
    "他们看起来都很快乐。"
    "我没有上前。"
    "只在心里说了一句："
    "祝你们，夏天快乐。"
    "然后我起身，走进外面的阳光里。"
    "有些喜欢，不一定非要得到。"
    "有些人，远远看着幸福，也算一种结局。"
    hide screen cy_meter
    show screen ending_card("王承钰线", "徐宽 × 林乾浩 · 旁观")
    with dissolve
    pause 4.0
    hide screen ending_card
    $ persistent.cy_end_side = True
    $ persistent.cy_clear = True
    $ renpy.save_persistent()
    jump ending_exit
