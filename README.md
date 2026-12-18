# Mote Design · 0.2.0

Original Crystal cursors, Mote Display, SVG icons and 4K wallpapers. Prebuilt files, no build tools required. Versions 0.1.0 and 0.2.0 remain under [MIT](licenses/MIT-legacy.txt). Later original additions are subject to the [Mote source-available license](LICENSE) unless otherwise noted. Internal business use is allowed. Commercial sales, paid redistribution and commercial preinstallation require separate written permission for those additions.

**[下载全套 / Download all](https://github.com/MotelinuxOS/mote-design/raw/main/downloads/Mote-Design.zip)** · [校验值](downloads/SHA256SUMS)

| 内容 | 直接使用 |
|---|---|
| [Linux 光标](downloads/Mote-Crystal-Linux.tar.gz) | 解压后将 Mote-Crystal 文件夹复制到 ~/.local/share/icons/，在桌面外观设置里选择 Mote Crystal。22 个基础状态、六档尺寸，建议 24 px，缺失状态回退 Adwaita。 |
| [macOS 光标](downloads/Mote-Crystal.cape) | 导入 [Mousecape](https://github.com/alexzielenski/Mousecape/releases) 并应用。实验版包含箭头、等待、移动、文本与链接五种状态，使用 Restore Defaults 恢复。不同系统版本可能只部分生效。 |
| [Mote Display](downloads/MoteDisplay-Regular.ttf) | 双击安装，或在设计工具中载入。95 个可打印 ASCII 字符，适合标题，不含中文。 |
| [Crystal Icons](downloads/Mote-Icons.zip) | 解压后直接导入 40 个 SVG，非完整桌面图标主题。 |
| [4K 壁纸](assets/wallpapers) | 深浅各三张。将任一 PNG 设为桌面背景。 |

GitHub 文件页可点击 Download raw file 保存原件。完整包解压后直接使用对应文件，不必执行脚本。Linux 二进制已做结构检查，尚待真实桌面验证。切回原光标主题后可移除主题目录。

![Cursor](src/cursor/Crystal.png)
![Font](src/display/specimen.png)
![Icons](src/icons/Crystal-Icons.png)

## 贡献者

仅重新打包需要 Node.js、librsvg、Python 3 和 Pillow：在根目录运行 python3 pack.py，输出至 build/next，不覆盖历史包。使用安装了 fontTools 的环境运行 python3 verify.py build/next。修改设计后，先在对应目录重新生成素材：

- src/display: python3 build.py（另需 fontTools），将 TTF 复制至 downloads。
- src/cursor: node crystal.mjs，将 cape 复制至 downloads。Linux 打包时自动渲染；也可用 xcursorgen 和 node build.mjs 在空输出目录交叉检查。
- src/icons: node icons.mjs，将单个图标 SVG 复制至 assets/icons。
- src/wallpapers: mkdir -p art && node art.mjs，用 rsvg-convert 将 art 下每张 SVG 输出至 assets/wallpapers 下的同名 PNG。

## Mote Display SC · 中文标题预览

[字体包与许可](src/display/MoteDisplaySC-Preview.zip) · [字样](src/display/specimen-sc.png)

这是与 0.2.0 合集分开的标题字体预览。使用 16 × 16 网格原创绘制 72 个汉字和 4 个中文标点，拉丁部分沿用 0.2.0 的 95 个可打印 ASCII 字符。未覆盖的正文需系统中文字体回退。中文字形适用 Mote 自研内容许可，原拉丁部分保留 MIT。使用 fontTools 和 Pillow 运行 python3 src/display/chinese.py 即可重建。
