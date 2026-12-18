<div align="center">
  <img src="assets/glass-calendar-icon.png" width="112" alt="玻璃日历图标">
  <h1>玻璃日历 · Glass Calendar</h1>
  <p><strong>把计划写在一块透出壁纸的玻璃上。</strong></p>
  <p>Windows 桌面日历 · 本地相册 · 手写涂鸦</p>
</div>

玻璃日历是一款 Windows 本地桌面日历，用来记录每天的日程、待办和目标。透明玻璃、手绘日期标记和实时桌面画面让计划融入你的壁纸；无需注册账号，数据保存在本机。

![玻璃日历的顶部胶卷、左侧写真和右下角拍立得](docs/photo-calendar.webp)

*玻璃风格的相册预览，使用公开样片、示例日程和模拟壁纸。*

## 你可以用它做什么

- **把照片放进日历** — 在玻璃风格中选择照片，横照排成胶卷，竖照放在月历旁，方照做成拍立得。
- **写下每天的计划**：点击日期添加或修改内容，翻看月份，也可以一键回到今天。
- **用手绘标记重点**：为日期画圈、涂色并选择颜色；保存时随机选择笔触，重开后保持原样。
- **切换界面风格**：在透明玻璃与布鲁克林涂鸦风格之间切换，日程与设置会保留。
- **管理待办和目标**：添加、编辑、勾选完成或删除事项，可设置截止时间及托盘提醒。
- **放在桌面上**：玻璃面板透出壁纸；可移动、调整大小、固定位置，并通过菜单设置桌面置底。
- **安静地常驻**：不占用任务栏；关闭窗口后进入托盘，双击托盘图标恢复，支持开机自启。

> 截止时间提醒需要程序运行且 Windows 通知可用。程序关闭或电脑休眠期间不会弹出通知；重新运行或唤醒后，未完成且尚未提醒的过期事项会补报。月历中的文字暂不提供提醒，请为待办或目标设置截止时间。

## 开始使用

需要 **Windows 10/11** 和 **Python 3.10 或更高版本**。下载源码，在项目目录打开 PowerShell：

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\pythonw main.py
```

安装依赖后，也可以双击项目中的 `启动玻璃日历.bat` 启动。

1. **添加日程**：点击日期，写下内容；需要时选择“圈起日期”“给当天涂色”和颜色，再保存。
2. **添加待办或目标**：点击对应面板的 `＋`；笔形按钮用于编辑，`×` 用于删除。
3. **调整桌面位置**：解锁后拖动顶部空白处或右下角；点击“固定”锁定位置和大小。
4. **设置自启或置底**：点击顶部“自启”按钮，或在 `⋯` / 系统托盘菜单中设置；菜单也提供退出入口。
5. **切换风格**：点击顶部“风格”；涂鸦风格下，固定、自启等选项可在 `⋯` 菜单中找到。

## 在玻璃风格里放照片

点击顶部「照片」，可一次选入多张 JPG、PNG、WebP 或 BMP。日历会按照片转正后的宽高自动分组。三组照片可以同时显示、独立翻看。缺少某种照片时，对应区域会收起。

| 照片 | 显示位置 | 翻看方式 |
| --- | --- | --- |
| 横照 | 顶部胶卷 | 悬停时每 4 秒向左滚过一张，移开暂停。点击缩略图可将它移到中间。 |
| 竖照 | 月历左侧的写真 | 点击照片左半边看上一张，右半边看下一张。 |
| 方照 | 右下角的拍立得 | 与侧边写真相同。 |

三组都支持鼠标滚轮，点选后也可以用左右方向键切换。再次点击「照片」可添加、重新选择或清空相册。切换到涂鸦风格时，相册会隐藏。

日历只在本机保存照片路径，不会复制、上传或删除原图。移动原图后，请重新选择。

## 悬停查看完整日程

在玻璃风格中，将鼠标停在有日程的日期上，详情会按文字长度展开，正文自动换行。内容超过窗口高度时，在原日期上滚动滚轮即可继续阅读。移开鼠标收起详情，点击日期仍可编辑。

![悬停在 9 月 16 日，展开整理相册的完整计划](docs/schedule-hover.png)

## 玻璃效果与数据

玻璃面板使用 Windows 桌面窗口管理器实时采样桌面画面，在整块圆角玻璃内做轻微放大和近似高斯模糊，画面会随日历移动更新。桌面源不可用或窗口超出桌面源时，相应区域回退为普通透明背景。效果和可读性取决于壁纸与 Windows 桌面合成环境，桌面图标也可能出现在采样画面中。

日程、待办、目标和窗口设置保存在 `%USERPROFILE%\GlassCalendar\data.json`，同目录的 `data.bak` 保留上一版。写入先刷新至磁盘再替换；主文件缺失或损坏时会尝试从备份恢复。首次运行会从旧版 `%APPDATA%\GlassCalendar` 复制已有数据。**备份时请同时复制这两个文件**；突然断电、磁盘故障或文件被外部删除仍可能造成数据损失。

开机启动使用当前用户的 Windows `Run` 注册表项，并在启动文件夹中设置登录 45 秒后的补充启动；已有实例运行时不会重复打开。移动程序文件夹后，请关闭并重新开启自启，以更新路径。

## 打包与测试

在项目目录执行：

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-build.txt
.\.venv\Scripts\python -m unittest discover -s tests -v
powershell -NoProfile -ExecutionPolicy Bypass -File .\build.ps1
```

构建结果位于 `dist/GlassCalendar/`。请整体分发该文件夹，并运行其中的 `GlassCalendar.exe`。构建前请关闭正在使用该输出目录的日历实例；构建脚本会临时限制 PATH，防止混入其他软件的同名 DLL。程序未进行数字签名，首次运行时 Windows 可能显示提示；项目不包含自动更新。

桌面置底使用普通窗口置底，并非嵌入桌面图标层。项目目前只针对 Windows 测试，不支持同步、重复事项或关闭应用后的系统级定时提醒。

## 许可证与素材

- 相册效果图中的照片来自 [Unsplash](https://unsplash.com/license)，摄影师为[Seljan Salim](https://unsplash.com/photos/a-woman-standing-in-a-field-with-a-hat-on-her-head-_fYxpGgSteY)、[JoelValve](https://unsplash.com/photos/woman-holding-white-hat-while-standing-on-yellow-flower-field-c3f2LSwcztg)、[Mike Marrah](https://unsplash.com/photos/woman-standing-in-sunflower-field-throwing-his-hat-1EPgvrScmsM)、[Brooke Balentine](https://unsplash.com/photos/gentle-waves-wash-onto-a-sandy-beach-at-sunset--boxOd85nPU)、[Rodrigo Alvarez](https://unsplash.com/photos/a-sunset-on-a-beach-with-waves-coming-in-Yo8xCZhvtdA)、[Johannes Mändle](https://unsplash.com/photos/waves-on-a-beach-EzJfoAATbC8)。样片仅用于展示，应用不附带照片。
- 项目源码采用 [MIT 许可证](LICENSE)。PySide6 和 Qt 等第三方组件使用各自的许可证；分发打包程序时请遵守相应许可并提供声明。
- 内置字体 [ZCOOL KuaiLe](https://github.com/googlefonts/zcool-kuaile) 采用 SIL Open Font License 1.1，详见[字体许可](assets/ZCOOLKuaiLe-OFL.txt)。
- 涂鸦风格使用 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 字体，采用 SIL Open Font License 1.1，详见[字体许可](assets/MaShanZheng-OFL.txt)。
- `assets/doodle-sparkles.png` 使用 OpenAI 内置图像生成工具生成，提示词为“transparent hand-drawn white and pale-yellow marker sparkles on glass, no text”。
- `assets/glass-calendar-icon.png` 使用 OpenAI 内置图像生成工具生成，提示词为“translucent blue glass calendar icon, coral marker circle and small yellow sparkle, transparent background, no text”；ICO 文件由原图转换，用作 Windows 图标。
- `assets/marker-dry-1.png` 和 `assets/marker-dry-2.png` 使用 OpenAI 内置图像生成工具生成，提示词聚焦“transparent dry marker scribble, broken ink, rough edges”。日期标记会在运行时着色并保留透明度。
