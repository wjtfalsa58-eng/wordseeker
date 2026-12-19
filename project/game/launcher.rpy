# -*- coding: utf-8 -*-
# 伪装成英语单词搜索软件的启动入口。
# 只有输入 wyxczh 才会进入真正的主菜单。

default word_query = ""
default word_error = ""
default _skip_word_app_once = False
default word_unlocked = False
default _app_passed = False

init python:
    def app_add(ch):
        store.word_query = (store.word_query + ch)[:32]
        store.word_error = ""

    def app_backspace():
        store.word_query = store.word_query[:-1]
        store.word_error = ""

    def app_clear():
        store.word_query = ""
        store.word_error = ""

    def app_submit():
        q = store.word_query.strip().lower()
        if q == "wyxczh":
            store.word_error = ""
            store.word_unlocked = True
            renpy.return_statement()
        else:
            store.word_error = "Word not found. 请检查拼写，或试试其他单词。"
            store.word_unlocked = False


screen word_app():
    modal True
    zorder 500

    add Solid("#eef3f8")

    # 左侧导航栏
    frame:
        xsize 260
        yfill True
        background Solid("#1d2b3a")
        padding (26, 28)
        vbox:
            spacing 8
            text "W" font "fonts/simhei.ttf" size 54 color "#eaf4ff"
            text "WordSeeker" font "fonts/simhei.ttf" size 27 color "#ffffff"
            text "英语单词搜索" font "fonts/simhei.ttf" size 16 color "#9fb6c9"
            null height 20
            text "DICTIONARY" font "fonts/simhei.ttf" size 14 color "#7f98aa"
            text "▸  Word search" font "fonts/simhei.ttf" size 18 color "#eaf4ff"
            text "   My lists" font "fonts/simhei.ttf" size 18 color "#9fb6c9"
            text "   History" font "fonts/simhei.ttf" size 18 color "#9fb6c9"
            text "   Settings" font "fonts/simhei.ttf" size 18 color "#9fb6c9"
            null height 20
            text "Word of the day" font "fonts/simhei.ttf" size 14 color "#7f98aa"
            text "serendipity" font "fonts/simhei.ttf" size 22 color "#ffd9a8"
            text "n. 意外发现美好事物的运气" font "fonts/simhei.ttf" size 13 color "#9fb6c9"

    # 主区域
    vbox:
        xpos 318
        ypos 50
        xsize 900
        spacing 14

        text "Search a word" font "fonts/simhei.ttf" size 34 color "#1d2b3a"
        text "输入英文单词，查找释义、例句和同义词。" font "fonts/simhei.ttf" size 16 color "#61788a"

        frame:
            xfill True
            background Frame("gui/word_search_box.png", 14, 14)
            padding (18, 12)
            hbox:
                spacing 10
                if word_query:
                    text "[word_query]" xmaximum 620 size 28 color "#1d2b3a" yalign 0.5
                else:
                    text "点击下方键盘，或直接用键盘输入…" xmaximum 620 size 22 color "#9aabb8" yalign 0.5
                text "▏" size 28 color "#2b6f9e" yalign 0.5
                textbutton "搜索":
                    action Function(app_submit)
                    text_size 20
                    text_color "#ffffff"
                    background Solid("#2b6f9e")
                    hover_background Solid("#357fae")
                    padding (22, 8)

        if word_error:
            text "[word_error]" size 17 color "#b44545"
        else:
            text "试试 campus / physics / basketball" size 15 color "#8aa0b2"

        # 屏幕键盘
        vbox:
            spacing 6
            for row in ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]:
                hbox:
                    spacing 6
                    for ch in row:
                        textbutton ch:
                            action Function(app_add, ch.lower())
                            xsize 72
                            ysize 46
                            text_size 20
                            text_color "#1d2b3a"
                            background Solid("#ffffff")
                            hover_background Solid("#dceaf5")
                            padding (0, 0)
            hbox:
                spacing 10
                textbutton "退格":
                    action Function(app_backspace)
                    text_size 18
                    background Solid("#d9e5ee")
                    padding (18, 8)
                textbutton "清空":
                    action Function(app_clear)
                    text_size 18
                    background Solid("#d9e5ee")
                    padding (18, 8)
                textbutton "搜索":
                    action Function(app_submit)
                    text_size 18
                    text_color "#ffffff"
                    background Solid("#2b6f9e")
                    padding (22, 8)

        null height 4
        frame:
            xfill True
            background Solid("#e3eef6")
            padding (18, 12)
            vbox:
                spacing 4
                text "Recent searches" size 14 color "#61788a"
                text "apple     campus     physics     basketball" size 16 color "#33566f"
                text "提示：这是一款离线词典，不会连接网络。" size 13 color "#8aa0b2"

    key "K_RETURN" action Function(app_submit)
    key "K_BACKSPACE" action Function(app_backspace)
    key "K_a" action Function(app_add, "a")
    key "K_b" action Function(app_add, "b")
    key "K_c" action Function(app_add, "c")
    key "K_d" action Function(app_add, "d")
    key "K_e" action Function(app_add, "e")
    key "K_f" action Function(app_add, "f")
    key "K_g" action Function(app_add, "g")
    key "K_h" action Function(app_add, "h")
    key "K_i" action Function(app_add, "i")
    key "K_j" action Function(app_add, "j")
    key "K_k" action Function(app_add, "k")
    key "K_l" action Function(app_add, "l")
    key "K_m" action Function(app_add, "m")
    key "K_n" action Function(app_add, "n")
    key "K_o" action Function(app_add, "o")
    key "K_p" action Function(app_add, "p")
    key "K_q" action Function(app_add, "q")
    key "K_r" action Function(app_add, "r")
    key "K_s" action Function(app_add, "s")
    key "K_t" action Function(app_add, "t")
    key "K_u" action Function(app_add, "u")
    key "K_v" action Function(app_add, "v")
    key "K_w" action Function(app_add, "w")
    key "K_x" action Function(app_add, "x")
    key "K_y" action Function(app_add, "y")
    key "K_z" action Function(app_add, "z")

    if word_unlocked:
        timer 0.05 action Return()


label before_main_menu:
    if _skip_word_app_once:
        $ _skip_word_app_once = False
        return
    if not _app_passed:
        call screen word_app
        $ _app_passed = True
    return
