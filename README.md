# 月背基地 · Moonflight

**本项目由 AI 生成。** 场景建模和摄影机运动参考了 [Bilibili 视频 BV1m4Tz6kEg7](https://www.bilibili.com/video/BV1m4Tz6kEg7/) 的 **00:02–02:44** 片段。

使用 Blender 重建从环港到光门断阶的飞行路线。全程 162 秒，60 fps，共 9,720 帧。可以直接编辑三维场景，也可以在离线图录里沿摄影机轨迹检查建筑和机械构件。

[下载工程与视频](https://github.com/MasqRd0/Moonflight/releases/tag/v1.0.0) · [使用说明](output/使用说明.txt) · [机位索引](output/机位索引.csv) · [参考原片](https://www.bilibili.com/video/BV1m4Tz6kEg7/)

![环港、长廊与终门等场景的 Blender 渲染预览](output/场景预览.jpg)

## 下载

**首次使用建议下载 [离线工程包](https://github.com/MasqRd0/Moonflight/releases/download/v1.0.0/Moonflight_Offline.zip)**（1.44 GB）。解压后打开 `Moonflight/index.html` 即可查看模型和播放成片。包内含可编辑的 Blender 工程、离线图录、机位数据和两条无声影片。对比视频单独下载。

| 文件 | 内容 | 大小 |
| --- | --- | ---: |
| [Moonflight.blend](https://github.com/MasqRd0/Moonflight/releases/download/v1.0.0/Moonflight.blend) | 可独立打开的 Blender 工程，含模型、材质、灯光、摄影机及动画 | 164 MB |
| [4K 渲染成片](https://github.com/MasqRd0/Moonflight/releases/download/v1.0.0/Moonflight_4K60.mp4) | 3840 × 2160，60 fps，无声 | 847 MB |
| [1080p 渲染成片](https://github.com/MasqRd0/Moonflight/releases/download/v1.0.0/Moonflight_1080p60.mp4) | 1920 × 1080，60 fps，无声，供图录默认播放 | 195 MB |
| [4K 左右对比](https://github.com/MasqRd0/Moonflight/releases/download/v1.0.0/Moonflight_Comparison_4K60.mp4) | 3840 × 2160，60 fps，含原片声音 | 1.08 GB |

对比视频左侧画面和音频来自[原片](https://www.bilibili.com/video/BV1m4Tz6kEg7/)，右侧是 AI 生成的 Blender 场景渲染。两侧均居中裁切至 1920 × 2160，等宽拼接。

离线包、工程和视频保存在 [Releases](https://github.com/MasqRd0/Moonflight/releases/tag/v1.0.0) 中。下载后可用 [SHA-256 校验值](SHA256SUMS.txt) 核对文件。

## 打开工程

1. 用 Blender 5.3.1 打开 `Moonflight.blend`。网格、材质和动画已保存在文件内，无需原视频或额外插件。
2. 在场景 **01 飞行镜头** 中按 `Shift + ←` 回到开头，按空格播放。时间轴标记对应 13 段路线，按 `F12` 可用 Cycles 渲染当前帧。
3. 切换至 **02 建筑详览**，用左右方向键查看 400 个静态机位。第 385–400 帧涵盖五组可拆装机件。选中对应控制物体，在自定义属性中调整「展开度」。

## 离线浏览

如果只需要图录和代码，可下载 [仓库 ZIP](https://github.com/MasqRd0/Moonflight/archive/refs/tags/v1.0.0.zip) 并解压，用支持 WebGL 2 的浏览器打开 `output/index.html`。请保留同级的 `assets/` 目录。

- 在「建筑详览」中按 `/` 搜索，按 `I` 点选构件，按 `3` 查看三维模型。
- 在「飞行镜头」中选择「摄影机视图」，输入帧号查看模型。例如，第 3901 帧可看巡灯，第 4258 帧可看交会的货匣。
- 如需在图录里播放视频或打开工程，把下载的 `Moonflight_1080p60.mp4`、`Moonflight_4K60.mp4` 和 `Moonflight.blend` 放到 `output/`。对比视频可单独播放。

## 摄影机与机位数据

| 文件 | 用途 |
| --- | --- |
| [Camera_60fps.csv](output/Camera_60fps.csv) | 每帧的时间、世界坐标、四元数、焦距和水平视场角 |
| [机位索引.csv](output/机位索引.csv) | 建筑详览帧号、区域、机位名及对应飞行时间 |
| [ViewIndex.json](output/ViewIndex.json) | 供程序读取的 400 个详览机位数据 |

成片从第 1 帧开始。原片时间等于成片时间加 2 秒。摄影机四元数顺序为 W、X、Y、Z，局部负 Z 轴朝前，正 Y 轴朝上。

## 源码

仓库包含 [基础场景建模脚本](src/build.py)、[相机导出脚本](src/camera_report.py) 和 [离线图录源码](viewer/)。如果要修改完整的双场景工程，请直接打开发布版 [Moonflight.blend](https://github.com/MasqRd0/Moonflight/releases/download/v1.0.0/Moonflight.blend)。

以下命令在仓库根目录运行。前两条使用 Blender 5.3.1，第三条仅依赖 Python 3 标准库。

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python src/build.py
blender --background --factory-startup --disable-autoexec output/Moonflight.blend --python-exit-code 1 --python src/camera_report.py -- work/Camera_check.csv
python viewer/build.py
```

- 第一条命令生成 `work/Moonflight_base.blend`，可查看飞行场景的程序化建模过程。后期几何修整、光照调整和 400 个详览机位保存在发布版工程中。
- 第二条命令需要先把发布版 `Moonflight.blend` 放到 `output/`。它会校验并导出 9,720 帧摄影机数据。前两条命令均会保留已有文件，重复运行前请移走上次的输出。
- 第三条命令检查网页与机位表。编辑模板或脚本后，可运行 `python viewer/build.py --write` 重新生成 `output/index.html` 和 `output/机位索引.csv`。

已登录 [GitHub CLI](https://cli.github.com/manual/gh_release_download) 的用户，也可以在仓库根目录执行下面的命令，把独立工程和三条视频下载至图录旁。

```sh
gh release download v1.0.0 --repo MasqRd0/Moonflight --dir output --pattern "*.blend" --pattern "*.mp4" --skip-existing
```

## 参考来源与重建范围

本项目为非官方 AI 场景重建，参考了 [Bilibili 视频 BV1m4Tz6kEg7](https://www.bilibili.com/video/BV1m4Tz6kEg7/)。机位和尺度依据可见地标及透视关系估算，背面和遮挡处按相邻结构补建。飞行人物、游戏界面与水印未在 Blender 中建模。少量隐蔽接头于分段渲染后补齐。

原片、音频及相关游戏素材的权利归各自权利人所有。引用来源仅用于说明参考关系，不代表获得了第三方素材的再分发许可。
