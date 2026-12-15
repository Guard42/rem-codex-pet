# Rendering notes · 渲染说明

## Rebuild the GIFs · 重建动图

From the repository root, use Python 3.12 and Pillow. Supply a local TrueType or OpenType font that supports the chosen language. Only the shipped V3 sheet is needed.

在仓库根目录运行。请将示例字体路径替换为本机的对应语言字体。生成动图只需要 Pillow 和仓库中的 V3 成品。

```sh
python -m pip install Pillow==12.2.0
python renderer/preview.py en "path/to/bold.ttf"
python renderer/preview.py zh "path/to/chinese-bold.ttc"
```

[preview.py](preview.py) samples the wave, toss and nap on a shared timeline. It writes `build/Rem-preview-en.gif` or `build/Rem-preview.gif`. The font affects the captions.

## Render from geometry · 从三维网格渲染

**Private inputs required.** The original workflow used prepared data from Deadlock's `familiar`, `familiar_wip`, `familiar_helper_npc` and `familiar_pillow` assets. No models, textures, intermediate arrays or game archive readers ship here. The rig depends on the original topology, material order and coordinates. A generic mesh will not match it.

**需要自行准备且有权使用的输入。** 渲染器依赖特定的网格拓扑、材质顺序与坐标。这里列出数据接口，方便阅读和移植代码。仅克隆仓库无法从三维模型重建宠物，安装和预览不受影响。

| Input in `REM_INPUTS` | Layout |
| --- | --- |
| `<part>.npz` | `p` = N × 3 float positions, `f` = M × 3 integer triangle indices, `attrib` = byte rows with signed little-endian UVs in bytes 12–15, divided by 32767 |
| `<part>_ix.npy` | One connected-component ID per vertex, in the same order as `p` |
| RGB or RGBA PNG | `3fa70cfb.png` (outfit), `cab783ee.png` (pillow), `795e520b.png` (body), `885e204.png` (head), `35da16bb.png` (helper) |

Parts / 部件名 · `body`, `full`, `rem`, `eyes`, `helper`, `heyes`, `pillow`.

Keep inputs outside the checkout. Set `REM_INPUTS` to that directory, then run the following commands with Python 3.12. 将输入放在仓库外，将环境变量 `REM_INPUTS` 指向该目录，再运行以下命令。

```sh
python -m pip install -r renderer/requirements.txt
python renderer/v3.py
```

[poses.py](poses.py) builds V2 first. [v3.py](v3.py) selects keyframes, changes the idle blink, adds eight independent runs and copies the two gaze rows. The front-facing pose occupies column 6 of row 0 (zero-based). Both sheets use lossless WebP with RGB zeroed wherever alpha is zero.

输出为 `build/v2.webp` 和 `build/v3.webp`。脚本先生成 V2，再选取关键帧、调整眨眼、单独渲染八个跑动方向，并复用两行注视帧。正面静止帧位于第 0 行第 6 列（从 0 开始）。输出不会覆盖发布包。
