# -*- coding: utf-8 -*-
# 界面：主菜单、选项、结局收集、关于

init -10 python:
    # 兜底定义：即使 endings.rpyc 没有被打包，主菜单也不会因为找不到函数而报错。
    def ending_unlocked(n):
        if n == 1 and getattr(persistent, "true_end", False):
            return True
        if n == 2 and getattr(persistent, "false_end", False):
            return True
        return getattr(persistent, "e%d" % n, False)

init python:
    import pygame

    # 让“结局收集”在主菜单里能实时刷新
    def ending_count():
        return sum(1 for n in range(1, 10) if ending_unlocked(n))

    def save_and_quit():
        # 在游戏内先存到独立退出档，再关闭程序；主菜单/设置里没有可存档的进度时直接退出。
        try:
            if not renpy.get_screen("main_menu"):
                renpy.save("exit_auto", "退出自动存档")
        except Exception:
            pass
        renpy.quit()

    _wheel_seq = []

    def wheel_track(direction):
        # 上、下、上、下：保存并退出；普通向下滚轮仍然翻页。
        global _wheel_seq
        _wheel_seq.append(direction)
        if len(_wheel_seq) > 4:
            _wheel_seq.pop(0)
        if _wheel_seq == ["up", "down", "up", "down"]:
            _wheel_seq = []
            save_and_quit()

    # 滚轮向下翻页；滚轮向上不再回退，安静地参与“上下上下”序列。
    if "mousedown_5" not in config.keymap["dismiss"]:
        config.keymap["dismiss"].append("mousedown_5")
    for name in ("rollback", "rollforward"):
        for key in ("mousedown_4", "mousedown_5"):
            if key in config.keymap[name]:
                config.keymap[name].remove(key)

    # 点窗口右上角关闭时直接保存并退出，不再弹保存确认。
    config.quit_action = Function(save_and_quit)

    # 放在最上层的透明记录器：只记录滚轮序列，不拦截滚轮，
    # 滚轮向下仍由 dismiss 键位正常翻页。
    class WheelTracker(renpy.Displayable):
        def __init__(self):
            renpy.Displayable.__init__(self)

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button in (4, 5):
                wheel_track("up" if ev.button == 4 else "down")
            return None

        def render(self, width, height, st, at):
            return renpy.Render(width, height)

    if "exit_corner" not in config.always_shown_screens:
        config.always_shown_screens.append("exit_corner")


screen exit_corner():
    zorder 2000

    add WheelTracker()

    frame:
        xalign 1.0
        ypos 10
        xoffset -12
        background Solid("#120d0bdd")
        padding (16, 10)

        textbutton "×":
            action Function(save_and_quit)
            text_size 48
            text_color "#f4e4d6"
            text_hover_color "#ffb3a7"
            xsize 72
            ysize 58
            tooltip "保存并退出"

screen main_menu():
    tag menu

    $ ending_total = ending_count()

    add "gui/main_menu.png"

    # 标题
    vbox:
        xpos 88
        ypos 35
        spacing 3
        text "大成中学的夏天":
            font "fonts/simkai.ttf"
            size 58
            color "#3b2620"
        text "A SUMMER AT DACHENG":
            font "fonts/simhei.ttf"
            size 13
            color "#9b7c6a"
            kerning 2
        null height 6
        text "201 班 · 物化地 · 高二":
            font "fonts/simhei.ttf"
            size 15
            color "#8a5a50"
        text "有些喜欢，像夏天的风，吹过整个操场。":
            font "fonts/simhei.ttf"
            size 14
            color "#7a5a4a"

    add Solid("#b3505f") xpos 92 ypos 175 xsize 76 ysize 3

    # 菜单
    vbox:
        xpos 86
        ypos 190
        spacing 1
        textbutton "开始游戏" action ShowMenu("route_select") style "mm_button"
        textbutton "读取存档" action ShowMenu("load") style "mm_button"
        textbutton "回忆" action ShowMenu("gallery") style "mm_button"
        textbutton "分支图" action ShowMenu("branch_map") style "mm_button"
        textbutton "设置" action ShowMenu("preferences") style "mm_button"
        textbutton "关于" action ShowMenu("about") style "mm_button"
        textbutton "退出" action Quit(confirm=False) style "mm_button"

    # 结局收集
    frame:
        xpos 500
        ypos 640
        background Solid("#f2e7d2cc")
        padding (14, 6)
        hbox:
            spacing 8
            text "结局收集" size 14 color "#6f5144"
            text "[ending_total]/9" size 14 color "#b3505f"
            text "·  201 班毕业纪念册" size 14 color "#8f7664"

    # 右下角小印章
    add "gui/stamp.png" xalign 0.965 yalign 0.90

style mm_button is button:
    background None
    hover_background Frame("gui/mm_hover.png", 18, 18)
    padding (24, 8)
    xsize 390
    ysize 60

style mm_button_text is button_text:
    font "fonts/simhei.ttf"
    size 34
    color "#4a2f28"
    hover_color "#b3505f"
    selected_color "#b3505f"
    xalign 0.0
    yalign 0.5

# —————————— 快捷菜单 ——————————
screen quick_menu():
    zorder 100
    if quick_menu:
        frame:
            xalign 0.5
            yalign 0.93
            background Solid("#120d0bcc")
            padding (18, 10)
            hbox:
                style_prefix "quick"
                spacing 10
                textbutton "回退" action Rollback()
                textbutton "记录" action ShowMenu('history')
                textbutton "快进" action Skip() alternate Skip(fast=True, confirm=True)
                textbutton "自动" action Preference("auto-forward", "toggle")
                textbutton "保存" action ShowMenu('save')
                textbutton "快存" action QuickSave()
                textbutton "快读" action QuickLoad()
                textbutton "设置" action ShowMenu('preferences')

style quick_button:
    padding (18, 10)
    xminimum 102

style quick_button_text:
    size 28
    color "#e8d6c6"
    hover_color "#ffd7c2"

# —————————— 选项 ——————————
screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.56
        spacing 12

        text "—— 你的选择 ——":
            font "fonts/simhei.ttf"
            size 15
            color "#d9b9a4"
            xalign 0.5

        for i in items:
            textbutton i.caption action i.action

style choice_button is default:
    background Frame("gui/choice_idle.png", 28, 20)
    hover_background Frame("gui/choice_hover.png", 28, 20)
    padding (30, 12)
    xsize 760

style choice_button_text is default:
    font "fonts/simhei.ttf"
    size 22
    color "#f7ecdd"
    hover_color "#fff6ea"
    xalign 0.5
    text_align 0.5

# —————————— 结局收集 ——————————
screen gallery():
    tag menu

    use game_menu("回忆", scroll="viewport"):

        vbox:
            spacing 16

            text "那些被留下的夏天":
                font "fonts/simkai.ttf"
                size 34
                color "#e8b4a0"
            text "完成对应结局后，这里会留下那张照片。" size 17 color "#bba891"

            null height 6

            hbox:
                spacing 26

                vbox:
                    spacing 8
                    if persistent.true_end:
                        add "cg_couple" xysize (470, 264)
                    else:
                        frame:
                            xysize (470, 264)
                            background Solid("#251a16")
                            text "尚未解锁" align (0.5, 0.5) size 22 color "#7a6255"
                    text "真结局 · 夏天没有结束" size 19 color "#e8d6c6"
                    text "201 班，夏天，晴。" size 15 color "#a78f7d"

                vbox:
                    spacing 8
                    if persistent.false_end:
                        add "cg_yunkai" xysize (470, 264)
                    else:
                        frame:
                            xysize (470, 264)
                            background Solid("#251a16")
                            text "尚未解锁" align (0.5, 0.5) size 22 color "#7a6255"
                    text "假结局 · 未寄出的信" size 19 color "#e8d6c6"
                    text "不是每一场暗恋都有回音。" size 15 color "#a78f7d"

            null height 10
            text "提示：好感度达到 60 以上，并在运动会结束时说出那句话，就能抵达真结局。" size 16 color "#bba891"

# —————————— 关于 ——————————
screen about():
    tag menu

    use game_menu("关于", scroll="viewport"):

        vbox:
            spacing 14
            text "大成中学的夏天" font "fonts/simkai.ttf" size 40 color "#e8b4a0"
            text "版本 1.0 · 2026 年夏" size 16 color "#bba891"
            null height 6
            text gui.about size 18 color "#e8d6c6" line_spacing 8
            null height 10
            text "Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]." size 15 color "#a78f7d"

# 触摸屏提示：点击任意位置推进；选项与按钮都可直接点按。
screen touch_notice():
    zorder 120
    frame:
        xalign 0.5
        yalign 0.93
        background Frame("gui/aff_bg.png", 16, 16)
        padding (18, 8)
        text "触摸屏：点击对话区推进 · 选项和按钮都可以直接点按" size 15 color "#6b4a3f"
    timer 6.0 action Hide("touch_notice")
