# -*- coding: utf-8 -*-
# 互动小关卡：体测、异常搜索、记忆回路、炸环。
# 所有关卡都同时支持键盘和屏幕按钮/触控。

# ————— 体测跑动 —————
default run_taps = 0
default run_time_left = 8.0
default run_done = False
default run_result = ""

init python:
    def run_reset():
        store.run_taps = 0
        store.run_time_left = 8.0
        store.run_done = False
        store.run_result = ""

    def run_tap():
        if store.run_done:
            return
        store.run_taps += 1
        if store.run_taps >= 8:
            store.run_done = True
            store.run_result = "fast"

    def run_giveup():
        if not store.run_done:
            store.run_done = True
            store.run_result = "slow"

    def run_tick():
        if store.run_done:
            return
        store.run_time_left = max(0.0, store.run_time_left - 1.0)
        if store.run_time_left <= 0:
            store.run_done = True
            store.run_result = "slow"


screen run_minigame():
    modal True
    zorder 300

    add Solid("#0b0a0acc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 860
        background Frame("gui/minigame_panel.png", 30, 30)
        padding (34, 28)
        vbox:
            spacing 14
            text "体测 · 800 米 / 1000 米" size 30 color "#ffd9c2"
            text "连续点击「加速跑」按钮，或按空格键。8 秒内完成 8 次摆臂。" size 17 color "#e8d6c6"
            bar:
                value run_taps
                range 8
                xsize 760
                ysize 16
                left_bar Solid("#d96b7a")
                right_bar Solid("#3b2b25")
            text "摆臂 [run_taps] / 8     剩余 [run_time_left] 秒" size 19 color "#f7ecdd"
            hbox:
                spacing 14
                textbutton "加速跑！":
                    action Function(run_tap)
                    xsize 420
                    ysize 64
                    text_size 24
                    text_color "#ffffff"
                    background Solid("#c56a72")
                    hover_background Solid("#df7f88")
                textbutton "放弃":
                    action Function(run_giveup)
                    xsize 200
                    ysize 64
                    text_size 20
                    background Solid("#3b2b25")
                    text_color "#e8d6c6"

    key "K_SPACE" action Function(run_tap)

    timer 1.0 repeat True action Function(run_tick)

    if run_done:
        timer 0.05 action Return(run_result)


# ————— 异常搜索 —————
default anomaly_found = []
default anomaly_found_count = 0
default anomaly_mistakes = 0
default anomaly_time = 45
default anomaly_cursor = 0
default anomaly_result = ""
default anomaly_flash = ""

init python:
    ANOMALY_CARDS = [
        ("时钟", "它走的方向不太对"),
        ("黑板", "今天的板书和昨天一样"),
        ("篮球", "篮球馆里没有风"),
        ("值日表", "日期连续写了三次"),
        ("窗", "窗外的树影没有动"),
        ("广播", "广播里在念你的名字"),
        ("花坛", "有一朵花不是这个季节的"),
        ("镜子", "镜子里的你慢了半拍"),
        ("走廊", "走廊尽头多了一扇门"),
    ]
    ANOMALY_ANSWERS = {0, 3, 7}

    def anomaly_reset():
        store.anomaly_found = []
        store.anomaly_found_count = 0
        store.anomaly_mistakes = 0
        store.anomaly_time = 45
        store.anomaly_cursor = 0
        store.anomaly_result = ""
        store.anomaly_flash = ""

    def anomaly_pick(idx):
        if store.anomaly_result:
            return
        if idx in store.anomaly_found:
            return
        if idx in ANOMALY_ANSWERS:
            store.anomaly_found.append(idx)
            store.anomaly_found_count = len(store.anomaly_found)
            store.anomaly_flash = "found"
            if len(store.anomaly_found) >= 3:
                store.anomaly_result = "success"
        else:
            store.anomaly_mistakes += 1
            store.anomaly_flash = "wrong"
            if store.anomaly_mistakes >= 3:
                store.anomaly_result = "fail"

    def anomaly_move(dx, dy):
        x = store.anomaly_cursor % 3
        y = store.anomaly_cursor // 3
        x = max(0, min(2, x + dx))
        y = max(0, min(2, y + dy))
        store.anomaly_cursor = y * 3 + x

    def anomaly_pick_cursor():
        anomaly_pick(store.anomaly_cursor)

    def anomaly_tick():
        if store.anomaly_result:
            return
        store.anomaly_time = max(0, store.anomaly_time - 1)
        if store.anomaly_time <= 0:
            store.anomaly_result = "fail"


screen anomaly_puzzle():
    modal True
    zorder 300

    add Solid("#0b0a12dd")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1080
        background Frame("gui/minigame_panel.png", 30, 30)
        padding (28, 22)
        vbox:
            spacing 10
            hbox:
                xfill True
                text "异常检测" size 30 color "#ffd9c2"
                text "找出 3 个违和点" xalign 1.0 size 18 color "#e8d6c6"
            text "点击卡片，或用方向键移动光标后按回车。错误 3 次 / 时间耗尽会失败。" size 16 color "#bba891"
            hbox:
                text "已发现 [anomaly_found_count]/3" size 18 color "#9fe0b8"
                text "    错误 [anomaly_mistakes]/3" xpos 0.45 size 18 color "#f0a0a0"
                text "    剩余 [anomaly_time] 秒" xpos 0.75 size 18 color "#ffd9c2"

            grid 3 3:
                spacing 8
                for idx in range(9):
                    button:
                        xsize 320
                        ysize 110
                        background Solid("#2b6f9ecc" if idx == anomaly_cursor else "#18202acc")
                        hover_background Solid("#357faecc")
                        action Function(anomaly_pick, idx)
                        vbox:
                            spacing 4
                            text ANOMALY_CARDS[idx][0] size 20 color "#f7ecdd" xalign 0.5
                            if idx in anomaly_found:
                                text "✓ 已记录" size 14 color "#9fe0b8" xalign 0.5
                            else:
                                text "点击排查" size 13 color "#9aabb8" xalign 0.5

            hbox:
                spacing 10
                textbutton "↑" action Function(anomaly_move, 0, -1) text_size 22 xsize 70
                textbutton "↓" action Function(anomaly_move, 0, 1) text_size 22 xsize 70
                textbutton "←" action Function(anomaly_move, -1, 0) text_size 22 xsize 70
                textbutton "→" action Function(anomaly_move, 1, 0) text_size 22 xsize 70
                textbutton "确认" action Function(anomaly_pick_cursor) text_size 20 xsize 120
                textbutton "放弃" action SetVariable("anomaly_result", "fail") text_size 18 xsize 100

    key "K_LEFT" action Function(anomaly_move, -1, 0)
    key "K_RIGHT" action Function(anomaly_move, 1, 0)
    key "K_UP" action Function(anomaly_move, 0, -1)
    key "K_DOWN" action Function(anomaly_move, 0, 1)
    key "K_RETURN" action Function(anomaly_pick_cursor)
    key "K_SPACE" action Function(anomaly_pick_cursor)

    timer 1.0 repeat True action Function(anomaly_tick)

    if anomaly_result:
        timer 0.05 action Return(anomaly_result)


# ————— 记忆回路 —————
default mem_sequence = [1, 3, 0, 2, 1, 2]
default mem_step = 0
default mem_phase = "show"
default mem_time = 5
default mem_result = ""
default mem_display = "1 3 0 2 1 2"
default mem_total = 6

init python:
    MEM_SEQUENCE = [1, 3, 0, 2, 1, 2]

    def mem_reset():
        store.mem_sequence = list(MEM_SEQUENCE)
        store.mem_step = 0
        store.mem_phase = "show"
        store.mem_time = 5
        store.mem_result = ""
        store.mem_display = "1  3  0  2  1  2"

    def mem_pick(n):
        if store.mem_phase != "input" or store.mem_result:
            return
        if n == store.mem_sequence[store.mem_step]:
            store.mem_step += 1
            if store.mem_step >= len(store.mem_sequence):
                store.mem_result = "success"
        else:
            store.mem_result = "fail"

    def mem_tick():
        if store.mem_result:
            return
        store.mem_time = max(0, store.mem_time - 1)
        if store.mem_phase == "show" and store.mem_time <= 0:
            store.mem_phase = "input"
            store.mem_time = 8
        elif store.mem_phase == "input" and store.mem_time <= 0:
            store.mem_result = "fail"


screen memory_puzzle():
    modal True
    zorder 300

    add Solid("#071016ee")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 920
        background Frame("gui/minigame_panel.png", 30, 30)
        padding (34, 30)
        vbox:
            spacing 16
            text "记忆回路" size 32 color "#a8e0ff"
            if mem_phase == "show":
                text "记住这串符号。5 秒后它会消失。" size 18 color "#d8e8f0"
                text "[mem_display]" size 46 color "#ffffff" xalign 0.5
                text "剩余 [mem_time] 秒" size 17 color "#8fb6c9" xalign 0.5
            else:
                text "按顺序输入。键盘 1/2/3/4，或点击下面的按钮。" size 18 color "#d8e8f0"
                text "已输入 [mem_step] / [mem_total]" size 17 color "#8fb6c9"
                hbox:
                    spacing 14
                    for n in range(4):
                        textbutton "[n]":
                            action Function(mem_pick, n)
                            xsize 170
                            ysize 90
                            text_size 34
                            text_color "#071016"
                            background Solid("#a8e0ff")
                            hover_background Solid("#d2f0ff")
                text "剩余 [mem_time] 秒" size 17 color "#8fb6c9"

    key "K_1" action Function(mem_pick, 0)
    key "K_2" action Function(mem_pick, 1)
    key "K_3" action Function(mem_pick, 2)
    key "K_4" action Function(mem_pick, 3)
    key "K_KP1" action Function(mem_pick, 0)
    key "K_KP2" action Function(mem_pick, 1)
    key "K_KP3" action Function(mem_pick, 2)
    key "K_KP4" action Function(mem_pick, 3)
    key "K_RETURN" action Function(mem_pick, 0)

    timer 1.0 repeat True action Function(mem_tick)

    if mem_result:
        timer 0.05 action Return(mem_result)


# ————— 炸环 —————
default rings_burst = 0

init python:
    def ring_reset():
        store.rings_burst = 0

    def ring_tap():
        if store.rings_burst < 8:
            store.rings_burst += 1


screen ring_burst():
    modal True
    zorder 300

    add Solid("#12050acc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 860
        background Frame("gui/minigame_panel.png", 30, 30)
        padding (34, 30)
        vbox:
            spacing 18
            text "昊天绝学 · 炸环" size 36 color "#ffb0b0" xalign 0.5
            text "连续点击「炸环」，或按空格。连炸八环。" size 17 color "#e8d6c6" xalign 0.5
            text "第 [rings_burst] / 8 环" size 26 color "#ffd9c2" xalign 0.5
            hbox:
                xalign 0.5
                spacing 8
                for i in range(1, 9):
                    frame:
                        xsize 56
                        ysize 56
                        background Solid("#c56a72" if i <= rings_burst else "#3b2b25")
                        text "[i]" xalign 0.5 yalign 0.5 size 20 color "#ffffff"
            textbutton "炸环！":
                action Function(ring_tap)
                xsize 520
                ysize 76
                xalign 0.5
                text_size 30
                text_color "#ffffff"
                background Solid("#a83246")
                hover_background Solid("#c94a5e")

    key "K_SPACE" action Function(ring_tap)

    if rings_burst >= 8:
        timer 0.05 action Return("done")
