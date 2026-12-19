# WordSeeker / 《大成中学的夏天》

一款用 [Ren'Py](https://www.renpy.org/) 做的校园恋爱视觉小说，同时伪装成一个「英语单词搜索」应用：启动后是 WordSeeker 搜索界面，在搜索框输入 `wyxczh` 才会进入真正的主菜单。

- 双故事线：王阅心线 9 个结局；王承钰线 3 个两两结局，各有独立的角色、好感度与结局
- 小关卡（单词/成语）、分支图（3×3 全屏结局收集）、真结局彩蛋、CG 鉴赏
- 支持 Windows 桌面版（Ren'Py 8.5.3）与 Android 手机版（Ren'Py 8 / Ren'Py 7.8.7 / 7.8.7 Lite）

> 剧情属于作者个人创作，包含真实同学姓名与个人经历。请把它当作品阅读，不要据此识别或打扰现实中的当事人。

## 这个仓库有什么

| 路径 | 内容 |
|---|---|
| [`project/`](project/) | Ren'Py 工程本体，`game/` 下全部 `.rpy` 源码（`story.rpy`、`story_ext.rpy`、`story_chengyu.rpy`、`routes.rpy`、`endings.rpy`、`minigames.rpy`、`screens.rpy`、`gui.rpy`、`options.rpy`、`ui.rpy`、`launcher.rpy` 等） |
| [`tools/`](tools/) | 素材/界面生成脚本：程序化背景、GUI 图、音效合成、立绘裁剪、界面汉化 |
| [`docs/`](docs/) | 游戏说明、结局攻略、便携版说明、手机版 / Ren'Py 7 / 精简版说明 |

## 为什么仓库里没有图片、音乐、字体和 APK

这些二进制素材**不在本次开源范围内**，所以仓库只包含脚本与文档：

- 立绘 / CG / 头像来自 `tools/prepare_sprites.py` 处理的来源素材，源自第三方 galgame 素材，**不可再分发**；`prepare_sprites.py` 里因此用环境变量 `WORDSEEKER_SOURCE_DIR` 指向你自己的来源目录。
- `audio/bgm_*.mp3` 为外部音乐；`fonts/simhei.ttf`、`simkai.ttf` 是 Windows 自带字体，也不能再分发。
- 手机版 APK、桌面版 exe 都打包了上述全部素材，因此同样没有发布。

要自己跑起来，请把**你拥有版权或已获授权**的素材放进：

```text
project/game/images/      # 背景、立绘、CG，文件名见各 .rpy 里的 image 定义
project/game/audio/       # bgm_*.mp3、sfx_*.wav（sfx 可用 tools/make_sfx.py 生成）
project/game/gui/         # 界面图（部分可用 tools/make_ui.py 生成）
project/game/fonts/       # simhei.ttf / simkai.ttf，或在 gui.rpy 里换成自己的字体
```

程序化背景与界面图可直接用仓库里的脚本再生成（需要 Pillow、numpy，以及上面自备的字体）：

```bash
python tools/make_scenes.py   # 教室、走廊、食堂等背景 → project/game/images/bg
python tools/make_ui.py       # 界面图 → project/game/gui
python tools/make_sfx.py      # 心跳/点击/铃声/翻页 音效 → project/game/audio
python tools/translate_ui.py  # 把 screens.rpy 的英文界面文案替换为中文
```

`prepare_sprites.py` 需要一个放来源图的目录（同名文件）：

```bash
WORDSEEKER_SOURCE_DIR=/path/to/your/art python tools/prepare_sprites.py
```

## 本地运行

1. 安装 Ren'Py SDK（PC 用 8.5.x 测试；老设备/安卓用 7.8.7）。
2. 用 Ren'Py 启动器把 `project/` 作为工程打开（或直接 `renpy.exe /path/to/project`）。
3. 按上一节放入素材与字体后运行。入口在 `launcher.rpy` 的单词搜索界面（输入 `wyxczh`）。

## 手机版

原机使用 Ren'Py 自带的 RAPT 生成 Android 工程并签名打包；针对低配设备做了 Ren'Py 7.8.7 兼容版和 Lite 版（30 FPS 上限、图片缓存 128 MB、默认关闭转场、预测语句数降到 16、BGM 80 kbps、字体子集化、只保留 arm64-v8a / armeabi-v7a）。细节与包名见 [`docs/手机版说明.txt`](docs/手机版说明.txt)、[`docs/RenPy7版说明.txt`](docs/RenPy7版说明.txt)、[`docs/RenPy7精简版说明.txt`](docs/RenPy7精简版说明.txt)。

## 许可

本仓库中的**脚本、配置文件与文档**以 MIT 许可发布，见 [`LICENSE`](LICENSE)。未包含的素材不在此许可范围内；Ren'Py 引擎与模板遵循 Ren'Py 自己的许可证。
