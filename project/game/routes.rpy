# -*- coding: utf-8 -*-
# 故事线入口：王阅心线 / 王承钰线。
# 两条线的人物、变量、结局完全独立。

default story_route = "yuexin"
default cy_affection = 10
default mouse_affection = 5
default cy_lean_mouse = False
default persistent.cy_clear = False
default persistent.cy_end_xu = False
default persistent.cy_end_mouse = False
default persistent.cy_end_side = False

define cy = Character("王承钰", who_color="#cfe3ff", what_color="#f7ecdd")
define xk = Character("徐宽", who_color="#ffd8a8", what_color="#f7ecdd")
define lq = Character("林乾浩", who_color="#c8e6b8", what_color="#f7ecdd")
define pa = Character("路人甲", who_color="#cdbfae", what_color="#f7ecdd")
define pb = Character("路人乙", who_color="#b9c8d8", what_color="#f7ecdd")

image wangchengyu = "images/sprites/wangchengyu.png"
image xukuan = "images/sprites/xukuan.png"
image xukuan2 = "images/sprites/xukuan2.png"
image linqianhao = "images/sprites/linqianhao.png"
image cg_cy_xu = "images/cg/cg_cy_xu.jpg"
image cg_cy_mouse = "images/cg/cg_cy_mouse.jpg"
image cg_cy_side = "images/cg/cg_cy_side.jpg"

init python:
    def cy_gain(n):
        store.cy_affection = max(0, min(100, store.cy_affection + n))
        renpy.notify("徐宽好感 +%d" % n)
        renpy.play("audio/sfx_heart.wav", channel="sound")

    def mouse_gain(n):
        store.mouse_affection = max(0, min(100, store.mouse_affection + n))
        renpy.notify("林乾浩好感 +%d" % n)
        renpy.play("audio/sfx_heart.wav", channel="sound")


screen route_select():
    tag menu
    modal True

    add "gui/main_menu.png"
    add Solid("#120d0ad8")

    vbox:
        xpos 80
        ypos 46
        spacing 6
        text "选择故事线" font "fonts/simkai.ttf" size 44 color "#f1d6c2"
        text "两条线相互独立。人物、好感度、剧情和结局都不会混在一起。" size 17 color "#c9b4a4"

    hbox:
        xalign 0.5
        ypos 150
        spacing 30

        frame:
            xsize 520
            ysize 440
            background Solid("#241914e8")
            padding (24, 20)
            vbox:
                spacing 10
                text "王阅心线" font "fonts/simkai.ttf" size 34 color "#ffd7c2"
                text "大成中学 201 班 · 物化地" size 15 color "#bda895"
                null height 2
                text "王阅心 / 陈子涵 / 丁晓龙" size 19 color "#f7ecdd"
                text "校园暗恋 · 九个结局 · 体测/梦境/斗罗支线" size 15 color "#c9b4a4"
                text "“有些喜欢，像夏天的风，吹过整个操场。”" size 16 color "#d8bfae"
                null height 8
                textbutton "进入王阅心线":
                    action Start("start_yuexin")
                    xsize 300
                    ysize 56
                    text_size 21
                    text_color "#2a1712"
                    background Solid("#e8b4a0")
                    hover_background Solid("#f4c9b7")
                text "原有故事，人物不变。" size 13 color "#9b8576"

        frame:
            xsize 520
            ysize 440
            background Solid("#17211ce8")
            padding (24, 20)
            vbox:
                spacing 10
                text "王承钰线" font "fonts/simkai.ttf" size 34 color "#cfe3ff"
                text "大成中学 201 班 · 三角恋" size 15 color "#a8b8a8"
                null height 2
                text "王承钰 / 徐宽 / 林乾浩（老鼠）" size 19 color "#f7ecdd"
                text "男性校园三角恋 · 好感度分支 · 三个两两结局" size 15 color "#c9d8c4"
                text "“他喜欢他，他后来喜欢我，而我要选一个答案。”" size 16 color "#bdd0c4"
                null height 8
                textbutton "进入王承钰线":
                    action Start("start_chengyu")
                    xsize 300
                    ysize 56
                    text_size 21
                    text_color "#102018"
                    background Solid("#a8d8b8")
                    hover_background Solid("#c6ebd2")
                text "全新独立故事，与王阅心线无关。" size 13 color "#8fa392"
                if persistent.cy_end_xu:
                    text "✓ 徐宽结局" size 13 color "#ffd8a8"
                if persistent.cy_end_mouse:
                    text "✓ 林乾浩结局" size 13 color "#c6ebd2"
                if persistent.cy_end_side:
                    text "✓ 旁观结局" size 13 color "#b9c8d8"
                if not (persistent.cy_end_xu or persistent.cy_end_mouse or persistent.cy_end_side):
                    text "尚未通关" size 13 color "#7f9188"

    text "两条线都从各自的第一章开始；换线请回主菜单重新选择。" size 14 color "#b8a596" xalign 0.5 ypos 620
    textbutton "返回主菜单":
        action ShowMenu("main_menu")
        xalign 0.5
        ypos 660
        text_size 17
        text_color "#f1d6c2"
        background Solid("#3a2620")
        padding (18, 8)

    key "game_menu" action ShowMenu("main_menu")


label start_yuexin:
    $ story_route = "yuexin"
    jump start

label start_chengyu:
    $ story_route = "chengyu"
    jump ch_cy_1


screen cy_meter():
    zorder 90
    frame:
        xalign 0.985
        yalign 0.018
        background Frame("gui/aff_bg.png", 16, 16)
        padding (14, 9)
        vbox:
            spacing 4
            hbox:
                spacing 8
                text "徐宽" size 15 color "#6b4a3f"
                bar:
                    value AnimatedValue(cy_affection, 100, 0.6)
                    xsize 110
                    ysize 8
                    left_bar Solid("#d99a6a")
                    right_bar Solid("#e6d4c0")
                    thumb None
                text "[cy_affection]" size 14 color "#a86a3f"
            hbox:
                spacing 8
                text "林乾浩" size 15 color "#6b4a3f"
                bar:
                    value AnimatedValue(mouse_affection, 100, 0.6)
                    xsize 110
                    ysize 8
                    left_bar Solid("#8fb88a")
                    right_bar Solid("#e6d4c0")
                    thumb None
                text "[mouse_affection]" size 14 color "#5f8a5a"
            text "结局由好感与最终选择决定" size 10 color "#9b8576"
