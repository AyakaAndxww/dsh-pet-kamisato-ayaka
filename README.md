# 神里绫华 · 白鹭之舞

**DeepSeek Harness `dsh-pet` 桌宠角色包** —— 让白鹭公主住进你的桌面。

![神里绫华桌宠预览](神里绫华预览.webp)

> ⚠️ 非官方同人作品：角色「神里绫华」及原画版权归米哈游（miHoYo / HoYoverse）所有。
> 本仓库仅供学习与个人使用，**禁止商用**，与米哈游官方无关。

## ✨ 特性

- **24 段透明 WebM 动画**：640×360 / 24 fps / VP9 + Alpha 通道
- **完整互动状态**：待机 · 张望 · 点按 · 拖拽 · 抛出 · 睡眠（道声晚安 → 枕雪安眠 → 晨起伸展）
- **右键点播菜单**：神里屋敷 / 白鹭之舞 / 与你同游 三组、共 15 个动作
- **1280×1280 透明立绘 PNG**，另附内嵌同图的 SVG
- **双运行模式**：独立桌宠（不打开 Harness 也能跑）/ 安装进 DeepSeek Harness 的 `dsh-pet`
- **零联网**：没有自动语音、AI 请求或开机自启；聊天服务需自行配置

## 🎬 动作一览

| 分组 | 动作 |
| --- | --- |
| 待机 / 状态 | 白鹭小憩、四处张望、晕乎乎 |
| 单击 | 掩扇浅笑、挥手问候、轻盈跃起、心意相赠、手心初雪 |
| 拖拽 | 提起裙摆 |
| 行走 | 碎步前行、落樱追逐 |
| 神里屋敷 | 翻阅文书、三彩团子、品一盏茶、欠身行礼、等候回音 |
| 白鹭之舞 | 霜华扇舞、冰晶之舞、手心初雪、绯樱吹雪、哼唱小调 |
| 与你同游 | 挥手问候、掩扇浅笑、心意相赠、轻盈跃起、花火庆典 |
| 睡眠 | 道声晚安 → 枕雪安眠 → 晨起伸展 |

## 🚀 快速开始

> 不想折腾环境？直接去 [Releases](../../releases/tag/v1.0.0) 下载 `ayaka-pet.exe`（单文件独立版，双击即用）。

### 方式一：独立运行

1. 把整个仓库下载到本地（`Code → Download ZIP`，或 `git clone`）
2. 保持 `启动神里绫华.cmd` 与 `Ayaka/` 目录在同一层
3. 双击 **`启动神里绫华.cmd`**，绫华会从桌面左下角出现

前置条件（缺一不可）：

- Windows 10 / 11
- Python 3（默认找 `D:\python\pythonw.exe`，找不到会退回 PATH 里的 `pythonw.exe`）
- Node.js
- Electron：`%USERPROFILE%\.dsh\electron\electron.exe`
- DeepSeek Harness 桌面版已安装 [`dsh-pet`](https://github.com/PC2005-cloud/dsh-pet) 插件（本包适配 **0.4.11**），路径 `%USERPROFILE%\.dsh\profiles\desktop\node_modules\dsh-pet`

鼠标左键单击、拖拽移动、快速松手抛出；右键点播动作、调整大小、进入睡眠。要完全退出请用 dsh-pet 的系统托盘菜单。

### 方式二：安装进 DeepSeek Harness

1. 先退出独立版绫华（避免同时运行两份）
2. 双击 **`将绫华安装到Harness.cmd`** 并确认
3. 重启 DeepSeek Harness，启用 `dsh-pet`

安装器只在 `%USERPROFILE%\.dsh\dsh-pet\pet` 下新增 3 项（`kamisatoayaka-animation`、`kamisatoayaka-character.png`、`kamisatoayaka-config.json`），**不会覆盖同名文件**。
卸载：退出 Harness 后删掉这 3 项即可。

## 📁 目录结构

```
.
├── Ayaka/
│   ├── install.py                      # 安装到 Harness
│   ├── launch.py                       # 独立启动器
│   └── dsh-pet/
│       ├── main-config.jsonc
│       └── pet/
│           ├── kamisatoayaka-animation/      # 24 × .webm
│           ├── kamisatoayaka-character.png   # 1280×1280 透明立绘
│           └── kamisatoayaka-config.json
├── 启动神里绫华.cmd
├── 将绫华安装到Harness.cmd
├── 绫华使用说明.txt
├── 神里绫华立绘.svg
├── 神里绫华预览.webp
└── 绫华眨眼慢放.webp
```

## ⚙️ 自定义

编辑 `Ayaka/dsh-pet/pet/kamisatoayaka-config.json`：

- `pets[0].size` —— 桌面尺寸（默认 424）
- `pets[0].position` —— 角落与边距（默认 `bottom-left`，36px）
- `animations` —— 各事件对应的动作列表（`idle` / `turn` / `drag` / `clicks` / `impacts` / `moves` / `categories` / `sleep`）
- `sleepStartTexts`、`workStatusTexts` 等 —— 台词文本

独立版设置保存在 `%LOCALAPPDATA%\StarPostDSHPet\instances\KamisatoAyaka-v1`。

## 🖼 素材说明

- 透明立绘 1280×1280 PNG；SVG 内嵌同一张 PNG（为兼容原文件名），放大清晰度以 PNG 为限
- 24 段 VP9 WebM 动画，640×360，24 fps，带 Alpha 透明通道
- 动作按头部、眼睛、手臂、马尾、裙摆、腿部分层制作

## ❓ FAQ

**双击 cmd 没反应 / 一闪而过？**
用命令行运行 `python Ayaka\launch.py` 看报错；多半是缺 Python / Node.js / Electron / dsh-pet 之一。

**我的 Python 不在 `D:\python`？**
cmd 会自动退回 PATH 里的 `pythonw.exe`；也可以直接运行 `python Ayaka\launch.py`。

**装了独立版还能装到 Harness 吗？**
可以，但请先退出独立版，避免同时跑两份绫华。

**不想装 Python / Node / Electron？**
到 [Releases](../../releases/tag/v1.0.0) 下载单文件 `ayaka-pet.exe`（约 167 MB，.NET Framework 4.x，双击即用）。也可以在同一个 Release 里下载打包好的 `ayaka-dsh-pet.zip`。

## 🙏 致谢

- [dsh-pet](https://github.com/PC2005-cloud/dsh-pet) —— DeepSeek Harness 桌宠插件（MIT）
- 感谢米哈游创造的神里绫华

---

*白鹭归庭，霜华满地。*