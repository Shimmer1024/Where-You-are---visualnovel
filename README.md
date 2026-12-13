# Where You Are有你的地方

这个是我自己鬼脑发动，写的人设和结局，让gpt6.3astra基于renpy生成的galgame

里面的角色部分是依照我的同学搞出来的

包含大量恶搞成分

请勿严肃对待

后面打算基于cosyvoice生成批量生成配音。

## 关于游戏启动

直接点击 启动游戏.bat 即可启动

或者下载release版本，解压缩后运行exe

# 更改源代码

游戏使用 [Ren’Py](https://github.com/renpy/renpy) 8.3.7。项目根目录是 [Here](Here/)，引擎读取 [Here/game](Here/game/) 中的脚本和素材。下面的命令都在仓库根目录的 PowerShell 中执行。

## 先看要改什么

| 想改的内容 | 从这里开始 |
| --- | --- |
| 人物设定、故事大纲 | [人设集和剧本.md](人设集和剧本.md)，修改文档不会自动改动游戏 |
| 对白、旁白、场景顺序、选项文案 | [Here/story.txt](Here/story.txt)，改完运行 `python Here/build.py` |
| 角色简称、分支跳转、自动配音效的规则 | [Here/build.py](Here/build.py)，改完也要重新生成剧本 |
| 菜单、对话框、进度条、剧情树、存读档、结局页 | [Here/game/ui.rpy](Here/game/ui.rpy) |
| 角色立绘、场景和结局插画 | [Here/game/art/](Here/game/art/)，切图参数在 `ui.rpy` |
| 提示音、环境音、结局音乐 | [Here/game/fx/](Here/game/fx/)，合成音效的脚本是 [Here/sounds.py](Here/sounds.py) |
| 游戏名称、版本、分辨率和字体 | `ui.rpy` 顶部，当前使用 `1280 × 720` 和 `SourceHanSansLite.ttf` |
| Windows 发行包名称、EXE 名称、打包排除规则 | [Here/game/distribution.rpy](Here/game/distribution.rpy) |

## 从改一句对白到看见效果

1. 打开 `Here/story.txt`，搜索游戏里的原句，修改后以 UTF-8 保存。每个非空正文行对应一次阅读推进。
2. 用 Python 3 运行生成器。`build.py` 只依赖标准库。它会读取整份正文，统计各段长度，生成 Ren’Py 对白、场景、音效和跳转指令。
3. 运行脚本检查，确认没有报错后启动游戏。测试新对白时建议从「开始旅程」进入，避免旧存档跳过改动。

```powershell
python Here/build.py
$sdk = Join-Path $PWD 'renpy-8.3.7-sdk'
& "$sdk\lib\py3-windows-x86_64\python.exe" "$sdk\renpy.py" Here lint
& '.\启动游戏.bat'
```

**生成器会覆盖 [Here/game/script.rpy](Here/game/script.rpy)。** 要长期保留的修改请写进 `story.txt` 或 `build.py`。`original.txt`、`school.txt`、`pier.txt`、`travel.txt` 和 `love.txt` 是原稿和分段稿，生成器不会自动合并它们。

只改界面、替换同名图片或音频时，可以直接重启游戏。`启动游戏.bat` 只负责启动 SDK 和 `Here` 项目，不会调用生成器。`renpy-master/` 是引擎源码，日常改游戏用不到它。

## 剧本格式与分支

下面是可以插在普通剧情中的写法。第一行切换背景，第二行是王禾的旁白，后两行显示说话人的名字和立绘。

```text
@8 一食堂  /  靠窗第三桌
我把手机扣在桌上，拉开身边的椅子。
禾 今天还要我帮你翻译吗？
绫 今天只要你陪我吃饭。
```

| 行首写法 | 生成后的行为 |
| --- | --- |
| `@编号 地点标题` | 调用 `backdrop(编号)`，清除上一场的立绘，更新左上角地点。`scene()` 按标题关键词选择淡入淡出或交叉溶解。 |
| `角色简称 正文` | 简称后留一个半角空格。`dialogue()` 按 `keys` 和 `names` 对应的位置取角色名、切换立绘。 |
| 普通文字 | 显示王禾的独白。空行会被忽略。当前生成器要求去掉角色前缀后每行最多 102 个字符。 |
| `?继续主线的选项\|进入坏结局的选项` | 生成二选一。紧跟其后的是坏结局段，主线从该段结束后继续。 |
| `!结局名称` | 开始结局段。坏结局从这里进入专属场景，好结局在各自感情线的尾声使用这个标记。 |
| 单独一行 `~` | 结束当前结局，记录收集状态，显示结局页。 |
| `+早苗选项\|绫华选项\|克劳德选项` | 最终三选一，按顺序跳转到下方三个感情线入口。 |
| `%0`、`%1`、`%2` | 分别开始早苗、绫华和克劳德的个人线。 |

下面展示一个已有二选一的结构。只想换文案时，直接在原位置修改，保留标记和选项顺序。

```text
?把操船交回船长|让高钳展示游戏里的极限转弯
!海难
这里写进入海难分支以后的正文。
~
这里接交回船长以后的主线。
```

**当前结构固定为 12 个选择点、11 个坏结局、3 个好结局。** 在 `story.txt` 中插入普通对白会自动更新进度。新增选择点、交换选项顺序或移动结局时，还要同步检查以下位置。

- `build.py` 开头校验选项和结局数量。`forkN` 是选择点，`goodN` 继续主线，`badN` 进入坏结局，`routeN` 进入个人线，`finishN` 处理结局收集，`replayN` 恢复选择时的场景和立绘。编号从 0 开始。
- `build.py` 对第 0、2、3、4、10 号坏结局在末句切换到金智楼背景，收尾旁白写在 story.txt 中。「海难」和「坠机」按结局名称选择音乐，改名时要一并修改匹配条件。
- `ui.rpy` 的 `nodes`、`flow_short`、`routes` 控制节点名称、短标题和路线名。`RouteLines.render()` 绘制连线，`screen branches` 放置节点、展示去向和重玩入口。`screen choice` 的坏结局提示依赖前 11 个选择点的第二项通向坏结局这一约定。
- `leg` 表示当前剧情段，0 至 11 是主线，12 至 22 是坏结局，23 至 25 是个人线。`page_no` 和生成的 `leg_sizes` 决定阅读进度。`screen say` 的快进、`screen finale` 的重新选择也依赖这些编号。

## 图片放在哪里，怎样换图

### 人物立绘

[portraits/](Here/game/art/portraits/) 里每个造型各用一张透明 PNG，赖清德的长裙用简称「裙」调用 lai_dress.png。替换立绘时直接覆盖同名文件，保留头顶空白和透明边缘。`ui.rpy` 的 `portrait(i)` 根据图片高度等比缩放到游戏画面高度，人物居中显示。

| 索引 | 角色 | 简称 | 立绘 |
| --- | --- | --- | --- |
| 0 | 王禾 | 禾 | [wang.png](Here/game/art/portraits/wang.png) |
| 1 | 古天于 | 古 | [gu.png](Here/game/art/portraits/gu.png) |
| 2 | 高钳 | 钳 | [gao.png](Here/game/art/portraits/gao.png) |
| 3 | 袁富贵 | 贵 | [yuan.png](Here/game/art/portraits/yuan.png) |
| 4 | 高市早苗 | 苗 | [sanae.png](Here/game/art/portraits/sanae.png) |
| 5 | 绫华 | 绫 | [ayaka.png](Here/game/art/portraits/ayaka.png) |
| 6 | 克劳德 | 克 | [claude.png](Here/game/art/portraits/claude.png) |
| 7 | 赖清德 | 赖 | [lai.png](Here/game/art/portraits/lai.png) |
| 8 | 施默 | 默 | [shimo.png](Here/game/art/portraits/shimo.png) |
| 9 | 特朗普 | 普 | [trump.png](Here/game/art/portraits/trump.png) |

新增角色时同步扩展 `Here/build.py` 的 `names`、`keys` 和 `portraits`，按同一顺序分别填写姓名、单字简称和不带扩展名的文件名。运行 `python Here/build.py` 重新生成脚本，正常对白和分支重玩都会使用新立绘。

### 背景与结局插画

`backdrop(i)` 读取的文件编号为 `2 + i // 4`，再用 `i % 4` 选择左上、右上、左下或右下。每格裁取 824 × 460 的区域，再缩放到游戏画面。比如 `@8` 对应 `4.png` 左上角的一食堂。

| 图集 | 左上 | 右上 | 左下 | 右下 |
| --- | --- | --- | --- | --- |
| [2.png](Here/game/art/2.png) | 0 下北泽街道 | 1 校园 | 2 白天寝室 | 3 机器人实验室 |
| [3.png](Here/game/art/3.png) | 4 宁波港 | 5 驾驶舱 | 6 东京上空 | 7 歌舞伎町 |
| [4.png](Here/game/art/4.png) | 8 一食堂 | 9 唱片行 | 10 咖啡馆 | 11 花园婚礼 |
| [5.png](Here/game/art/5.png) | 12 校园成果展 | 13 夜间寝室 | 14 金智楼走廊 | 15 广播站 |
| [6.png](Here/game/art/6.png) | 16 候船大厅 | 17 客舱 | 18 甲板 | 19 多功能厅 |
| [7.png](Here/game/art/7.png) | 20 排练场 | 21 机器人展厅 | 22 电车站台 | 23 拉面铺 |
| [8.png](Here/game/art/8.png) | 24 家中餐桌 | 25 维修工作台 | 26 河边步道 | 27 夜间唱片行外 |
| [9.png](Here/game/art/9.png) | 28 关系破裂 | 29 原神 | 30 思念过度 | 31 封号 |
| [10.png](Here/game/art/10.png) | 32 劝返 | 33 海难 | 34 遣返 | 35 坠机 |
| [11.png](Here/game/art/11.png) | 36 梅逝 | 37 入狱 | 38 败犬上位 | 39 部分坏结局共用的走廊收尾图 |

普通场景允许 0 至 27 和 40、41。28 至 39 用于结局。船景优先使用 ui.rpy 的 ferry_views 映射。art/ferry.png 对应 4 早餐摊、16 候船厅、5 驾驶舱、40 夜间甲板。art/ferry_inside.png 对应 17 四人舱、18 白天甲板、19 多功能厅、41 服务台。主菜单、剧情树和结局页另有直接调用 `backdrop()` 的地方，替换共用图集时也要检查这些界面。

## 音效和结局音乐

音频统一放在 [Here/game/fx/](Here/game/fx/)。游戏里引用时从 `game/` 下开始写，例如 `fx/tap.wav`。目前没有角色配音。音效与坏结局音乐都受「游戏设置」里的音效音量、静音开关控制。

| 文件 | 用途和触发位置 |
| --- | --- |
| `tap.wav` | `ui.rpy` 的 `style button` 控制按钮点击音。 |
| `rain.wav`、`bell.wav`、`port.wav`、`surf.wav`、`rotor.wav`、`vinyl.wav` | 雨声、铃声、港口、海浪、直升机和唱片声。`build.py` 处理 `@` 的分支按背景编号选音效。 |
| `notify.wav`、`buzz.wav`、`keys.wav`、`paper.wav` | 消息、手机震动、键盘和纸张声。`dialogue()` 根据正文关键词匹配。 |
| `cat.wav`、`steps.wav`、`coins.wav`、`drums.wav` | 招财猫、脚步、硬币和鼓声。与对白匹配规则一起维护，唱片声也可由对白触发。 |
| `finish.wav` | 进入好结局结算页前播放。 |
| `badend_loop.ogg` | 9 个普通坏结局在最后一句开始循环，快进到结局页也会补播。原始素材为 `badend.wav` 和 `badend.mp3`。 |
| `seeyouagain.wav` | 「海难」「坠机」从第一张分支图开始循环，持续至退出结局。`seeyouagain.mp4` 不参与游戏播放。 |

普通音效用 `sound` 通道。坏结局音乐使用 `ui.rpy` 注册的 `badtheme` 独立通道，重新选择或离开结局时停止。播放时机写在 `build.py` 的 `!`、`~` 处理逻辑和 `replayN` 入口。只改音频内容可以替换同名文件。改文件名、触发词或播放时机后要重新生成脚本。

[sounds.py](Here/sounds.py) 可重新合成 16 个 WAV 音效，使用 NumPy 和 SciPy。**运行会覆盖同名合成音效**，手工替换过这些文件时先备份。这个步骤不生成两首坏结局音乐，日常改剧本也无需执行。

```powershell
python -m pip install numpy scipy
python Here/sounds.py
```

## 界面、存档与测试

- `screen main_menu`、`pause_menu`、`settings`、`confirm` 管理主菜单、暂停、设置和确认弹窗。`say`、`hud`、`choice`、`spoiler_toggle` 分别负责对白、进度、选项和坏结局提示。
- `save`、`load` 共用 `slots`。`persistent.unlocked` 记录到达的选择点，`persistent.picked` 记录选过的选项，`persistent.found` 记录结局名称，`persistent.show_bad` 记录提示开关。重命名结局或调整顺序时，旧记录可能与新剧情对不上。
- `Here/game/saves/` 和 Windows 用户目录下的 `%APPDATA%\RenPy\WhereYouAre-261213-v2` 可能包含调试存档。发行版使用独立的 `%APPDATA%\RenPy\WhereYouAre-Release`。`cache/`、`*.rpyc`、`log.txt`、`traceback.txt` 是缓存、编译产物或运行日志。`testdata/`、`cleancheck/` 用于本地测试。
- 改完分支后，建议依次检查正常阅读、快进、选项提示、坏结局重新选择、返回主菜单和读档。测试「海难」或「坠机」时，确认第一张图就有音乐，重选后立即停止。再选一个普通坏结局对照最后一句的播放时机。

## 重新打包 Windows 版

先完成上面的脚本生成和检查，再运行以下命令。`Here` 是项目目录，`Release` 是输出目录。相同版本重复打包前，可先备份已有 ZIP。

```powershell
$sdk = Join-Path $PWD 'renpy-8.3.7-sdk'
& "$sdk\lib\py3-windows-x86_64\python.exe" "$sdk\renpy.py" "$sdk\launcher" distribute "$PWD\Here" --package win --no-update --destination "$PWD\Release"
```

当前 `ui.rpy` 的 `config.version` 为 `1.1.0`。`distribution.rpy` 设置 `build.name` 为 `WhereYouAre`，`build.executable_name` 为 `有你的地方`。输出为 `Release/WhereYouAre-1.1.0-win.zip`，解压后运行 `有你的地方.exe`。分享时保留整个压缩包。

发行包将编译脚本、图片、运行用音频和字体放进 `game/archive.rpa`，排除个人存档、剧本草稿、开发脚本以及备用音视频。发布源码前用 `git status --short` 核对新增文件，尤其是 `distribution.rpy`、`art/9.png` 至 `art/11.png`、`fx/badend_loop.ogg` 和 `fx/seeyouagain.wav`，避免别人拉取后缺少结局素材。
