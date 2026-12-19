# -*- coding: utf-8 -*-
# 结局收集与分支图。

init python:
    ENDINGS = [
        (1, "夏天没有结束"),
        (2, "未寄出的信"),
        (3, "水泥封心"),
        (4, "罚站"),
        (5, "次元壁"),
        (6, "全剧终"),
        (7, "过客"),
        (8, "相思断肠红"),
        (9, "渲染中止"),
    ]

    def ending_unlocked(n):
        if n == 1 and persistent.true_end:
            return True
        if n == 2 and persistent.false_end:
            return True
        return getattr(persistent, "e%d" % n, False)


screen branch_map():
    tag menu
    modal True

    add "gui/main_menu.png"
    add Solid("#100b09e0")

    vbox:
        xpos 82
        ypos 34
        spacing 4
        text "分支图" font "fonts/simkai.ttf" size 40 color "#f1d6c2"
        text "九种夏天" font "fonts/simkai.ttf" size 26 color "#e8b4a0"
        text "共通线在第六章之后分开。体测、饮料、异常调查、以及那朵花，会把故事带向完全不同的地方。" size 14 color "#bba891"

    grid 3 3:
        xpos 82
        ypos 156
        spacing 10
        for n, title in ENDINGS:
            frame:
                xsize 350
                ysize 140
                background Solid("#251a16ee" if ending_unlocked(n) else "#17110fee")
                padding (16, 10)
                vbox:
                    spacing 4
                    text "结局 [n]" size 14 color "#d99a8a"
                    if ending_unlocked(n):
                        text title size 20 color "#f7ecdd"
                        text "已解锁" size 12 color "#9fe0b8"
                    else:
                        text "？？？" size 20 color "#6f5d52"
                        text "未解锁" size 12 color "#7a6255"

    text "提示：结局 3 体测选“加快速度离开”；结局 6 选“西梅汁和大刀肉”；结局 4/5/8/9 调查世界异常。" size 13 color "#b8a596" xpos 84 ypos 620

    textbutton "返回主菜单":
        action ShowMenu("main_menu")
        xalign 0.5
        ypos 655
        xsize 260
        ysize 46
        text_size 18
        text_color "#f1d6c2"
        background Solid("#3a2620")
        hover_background Solid("#51342b")

    key "game_menu" action ShowMenu("main_menu")
