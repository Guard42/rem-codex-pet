<div align="center">

# Rem & Little Helper

**A Deadlock duo for Codex Desktop**

English · [简体中文](README.zh-CN.md)

<img src="assets/Rem-preview-en.gif" width="696" alt="Rem waves, tosses a starry pillow to Little Helper, then falls asleep hugging it.">

[**Download the pet**](https://github.com/Guard42/rem-codex-pet/releases/latest/download/Rem-Codex-Pet.zip) · [Install](#install) · [Offline preview](#offline-preview) · [Renderer](renderer/README.md)

</div>

Rem has one job while Codex works. Keep the starry pillow in the air. Little Helper does most of the heavy lifting.

## Run a full circle

<div align="center">
<img src="assets/turn.webp" width="320" alt="Rem and Little Helper accelerate, turn through 32 headings, then come to a stop.">
</div>

[Download the ZIP](https://github.com/Guard42/rem-codex-pet/releases/latest/download/Rem-Codex-Pet.zip), extract it and open **Motion.html**. Drag around the compass or hold the arrow keys. Release to brake. Pause and step to see the cap swing a little behind each stride.

| Movement | Codex Desktop V3 | Offline HD player |
| --- | ---: | ---: |
| Headings | 8 | 32 |
| Frames per stride cycle | 4 | 24 |
| Start / brake | Client controlled | 8 + 8 frames |
| Frame dimensions | 192 × 208 | 384 × 416 |
| Timing | 120 ms per frame | 25 ms target per frame |

**The HD player runs in your browser.** Codex Desktop 26.1212.2500.0 fixes the V3 row lengths and playback timing. The native update refines the outlines, stride and tail motion, and keeps Little Helper on the same side during turns. Only the offline player uses the extra frames. Playback depends on the device.

## A workday with Rem

| When Codex… | Watch for… |
| --- | --- |
| Starts working | Rem flicks the pillow up. Little Helper hops underneath and heads it back. |
| Waits for you | Rem hugs the pillow. Little Helper tries to stay awake a little longer. |
| Has something to review | Both lean in to inspect the same star. |
| Hits a snag | Rem's ears droop. Little Helper bounces over. |

Drag the pair around and watch the nightcap, pocket watch and patch. Each direction has its own render, so the details stay on the correct side. Move the pointer around them and both turn to follow it.

## Install

[Download the ZIP](https://github.com/Guard42/rem-codex-pet/releases/latest/download/Rem-Codex-Pet.zip) and extract it completely. The pet runs from two files. You don't need Python, Steam or Deadlock.

**Windows** · Double-click [Install-Rem.cmd](Install-Rem.cmd) to install V3. The script checks SHA-256 before and after copying, needs no administrator privileges and updates an unmodified v1.0.0 V3 installation and stops if it finds unfamiliar files in place of the originals. It leaves your current selection alone.

**Manual installation on any platform** · Copy **one entire folder** from the extracted package to the pets directory. Use V2 if your client doesn't recognize V3.

| Edition | Folder to copy | Movement | Sheet |
| --- | --- | --- | --- |
| **V3** | [rem-little-helper](rem-little-helper/) | Eight directions, four frames each | 1536 × 3536 |
| **V2** | [compatibility/rem-little-helper-v2](compatibility/rem-little-helper-v2/) | Left and right, eight frames each | 1536 × 2288 |

The default directory is `%USERPROFILE%\.codex\pets` on Windows and `~/.codex/pets` on macOS or Linux. If you set `CODEX_HOME`, use its `pets` subdirectory. Create it if needed.

```text
pets/
└── rem-little-helper/
    ├── pet.json
    └── spritesheet.webp
```

Refresh **Settings → Pets** in Codex and choose **Rem & Little Helper** (or **Rem & Little Helper (V2)**). Try `/pet` if the pet is hidden. To uninstall, switch pets and remove just the corresponding folder.

## Offline preview

For the 32-direction player, keep [Motion.html](Motion.html) beside the `motion/` folder. For the native actions, open **[Preview.html](Preview.html)** in a browser **after extraction**. Keep it beside `rem-little-helper/` so it can load the sheet. Choose **Follow pointer** and move across the stage or drag a finger. The center resets both faces. Pause and step through a toss, switch the background or check the outlines at actual size.

## How it works

- **Pose.** [animate.py](renderer/animate.py) uses weighted rotations for the limbs, ears and cap. [poses.py](renderer/poses.py) times the helper's jump to the pillow's return.
- **Render.** [render.py](renderer/render.py) rasterizes triangles on the CPU with NumPy and Numba. A depth buffer resolves overlaps. OpenCV adds a soft glow around the eyes before Pillow reduces each 576 × 624 render to a 192 × 208 cell.
- **Pack.** [v3.py](renderer/v3.py) reuses the 16 gaze angles from V2 and renders eight running directions. Both sheets store a separate straight-ahead pose and lossless WebP transparency.

You can [rebuild the GIFs](renderer/README.md) with Pillow and the included V3 sheet. Rendering from scratch requires separately prepared geometry and textures. Those inputs are excluded.

## Credits and rights

Unofficial fan project. [MIT](LICENSE) covers the original code and documentation. **The sprite sheets, animated WebP, GIFs and character artwork are excluded.** Deadlock and its game art belong to Valve or the respective rights holders. See [artwork and licensing](NOTICE.md).

Preview and packaging references · [Dooli](https://github.com/mylxsw/dooli-codex-pet) · [Hana2](https://github.com/initiatione/hana2-codex-pet) · [Codex Pets](https://github.com/senyo888/codex-pets)
