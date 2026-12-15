<div align="center">

# Rem & Little Helper

**来自《Deadlock》的 Codex 桌面搭档**

[English](README.md) · 简体中文

<img src="assets/Rem-preview.gif" width="696" alt="Rem 挥手打招呼，把星纹枕头抛给小帮手，最后抱着枕头打盹。">

[**下载宠物安装包**](https://github.com/Guard42/rem-codex-pet/releases/latest/download/Rem-Codex-Pet.zip) · [安装方法](#安装方法) · [离线预览](#离线预览) · [渲染源码](renderer/README.md)

</div>

Codex 写代码的时候，Rem 也有一件正事要忙。它得让星纹枕头一直留在空中。好在每次快要落地时，小帮手都能赶上。

## 带 Rem 跑一圈

<div align="center">
<img src="assets/turn.webp" width="320" alt="Rem 带着小帮手起步，连续转过 32 个方向，再减速停下。">
</div>

[下载并完整解压安装包](https://github.com/Guard42/rem-codex-pet/releases/latest/download/Rem-Codex-Pet.zip)，用浏览器打开 **Motion.html**。按住画面绕圈拖动，或按方向键转向，松开后减速停下。暂停后逐帧查看，能看到睡帽比脚步慢半拍。

| 移动效果 | Codex 原生 V3 | 离线高清播放器 |
| --- | ---: | ---: |
| 跑动方向 | 8 | 32 |
| 每个跑步周期 | 4 帧 | 24 帧 |
| 起步 / 刹停 | 客户端控制 | 各 8 帧 |
| 单帧尺寸 | 192 × 208 | 384 × 416 |
| 帧间隔 | 120 毫秒 | 目标 25 毫秒 |

**高清版在浏览器中独立运行。** Codex 桌面端 26.1212.2500.0 固定了原生 V3 每行的帧数和播放速度。新版原生宠物优化了轮廓、步幅和尾巴摆动，小帮手转向时也不再突然换边。额外的跑动和过渡帧仅在离线播放器中使用，实际帧率取决于设备。

## 两只小家伙的工作日

| Codex 的状态 | 桌面上的小动作 |
| --- | --- |
| 正在工作 | Rem 抛起枕头，小帮手蹦起来，用脑袋把它顶回去。 |
| 等你回复 | Rem 抱着枕头打盹。小帮手努力睁着眼，过一会儿也困了。 |
| 等你检查 | 两只凑到一起，低头研究枕头上的星星。 |
| 遇到错误 | Rem 耷拉下耳朵，小帮手一蹦一跳地凑过来。 |

拖动它们时，留意睡帽、怀表和补丁。八个方向各自渲染，转身时这些细节依然留在身体的同一侧。把指针绕着它们转一圈，两双眼睛也会跟着转。

## 安装方法

[下载 ZIP 安装包](https://github.com/Guard42/rem-codex-pet/releases/latest/download/Rem-Codex-Pet.zip) 并完整解压。运行宠物只需要两个文件，无需安装 Python、Steam 或《Deadlock》。

**Windows 快速安装** · 双击 [Install-Rem.cmd](Install-Rem.cmd) 安装 V3。脚本会在复制前后校验 SHA-256，无需管理员权限。可直接升级未修改过的 v1.0.0 原生 V3。发现无法识别的旧文件时，脚本会停止并保留原文件。当前宠物选择不变。

**各平台手动安装** · 从下表选一个版本，将对应文件夹整个复制到宠物目录。优先使用 V3，旧版客户端无法识别时再选 V2。

| 版本 | 要复制的文件夹 | 跑动 | 精灵图尺寸 |
| --- | --- | --- | --- |
| **V3** | [rem-little-helper](rem-little-helper/) | 八个方向，每方向 4 帧 | 1536 × 3536 |
| **V2** | [compatibility/rem-little-helper-v2](compatibility/rem-little-helper-v2/) | 左右两个方向，每方向 8 帧 | 1536 × 2288 |

Windows 默认目录为 `%USERPROFILE%\.codex\pets`，macOS 和 Linux 为 `~/.codex/pets`。若设置了 `CODEX_HOME`，请使用它下面的 `pets` 目录。目录不存在时可自行创建。

```text
pets/
└── rem-little-helper/
    ├── pet.json
    └── spritesheet.webp
```

在 Codex 的 **设置 → 宠物** 中刷新列表，选择 **Rem & Little Helper** 或带 **(V2)** 后缀的版本。如果宠物仍未出现，可在对话里输入 `/pet`。卸载时先切换到其他宠物，再移走对应文件夹。

## 离线预览

高清转向预览需要保留 [Motion.html](Motion.html) 同级的 `motion/` 文件夹。要查看原生动作，**解压后**用浏览器打开 [Preview.html](Preview.html)，保留同级的 `rem-little-helper/` 文件夹。选择 **跟随指针**，在画面里移动鼠标或拖动手指。回到画面中央时，两只都会看向正前方。想看清小帮手接住枕头的瞬间，可以暂停后逐帧查看，也可以切换深浅底色或原始尺寸。

## 技术实现

- **动作编排** · [animate.py](renderer/animate.py) 用带权重的旋转控制四肢、耳朵和睡帽。[poses.py](renderer/poses.py) 将小帮手起跳的时机与枕头的回弹对齐。
- **逐帧渲染** · [render.py](renderer/render.py) 使用 NumPy 和 Numba 在 CPU 上绘制三角形，用深度缓冲处理遮挡。OpenCV 为眼睛添加柔光，Pillow 将每帧从 576 × 624 缩小至 192 × 208 像素。
- **图集打包** · [v3.py](renderer/v3.py) 复用 V2 的 16 个注视方向，再单独渲染八向跑动。两个版本都保留正面静止帧，使用带透明通道的无损 WebP。

使用仓库自带的 V3 精灵图和 Pillow 即可[重新生成 GIF](renderer/README.md)。从三维模型重新渲染还需另行准备网格及贴图，仓库不含这些输入。

## 致谢与授权

本项目为非官方同人作品。[MIT 许可证](LICENSE) 适用于原创代码和文档。**精灵图、WebP 动图、GIF 与角色美术不在 MIT 授权范围内。**《Deadlock》及相关游戏美术归 Valve 或相应权利人所有，详见[美术与授权说明](NOTICE.md)。

预览与安装设计参考了 [Dooli](https://github.com/mylxsw/dooli-codex-pet)、[Hana2](https://github.com/initiatione/hana2-codex-pet) 和 [Codex Pets](https://github.com/senyo888/codex-pets)。
