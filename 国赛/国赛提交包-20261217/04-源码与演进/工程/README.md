# PathLab AI · N2 ｜ 10 分钟复现指南

本文件节选自仓库根 README，导航和复跑路径已适配整理包。只看作品不必安装工程依赖。独立演示见 `07-演示视频/` 的交付说明。

<a id="quick"></a>

## 10 分钟极速复现指南

**10 分钟用来核对作品，不是学完八站。** 以下是建议安排，不含下载、安装工具或完整观看演示的时间。

### 路线 A · 约 60 秒，做出第一次预测

1. **完整解压**，进入 `03-离线体验/`。确认有 `PathLab_AI_v4_国赛版_N2_20261215.html`、同名 `.html.sha256` 和 `30秒上手.txt`。不要在 ZIP 预览窗口里运行。
2. **核对文件**。在解压目录打开 PowerShell，运行 `Get-FileHash .\*.html -Algorithm SHA256`。结果应与 `.sha256` 首列相同，开头为 `c92ef5b6738c`。
3. **双击 HTML**，或用桌面 Edge / Chrome 打开。看到「让每一步，都有理由。」和「开始第 1 站」即已启动。
4. **点「开始第 1 站」→「下一步」**。在地图上依次点起点 S、终点 G，确认两格都已标出。
5. **再点「下一步」**。先猜从 S 到 G 最少要走几步，在 6、8、10 步中选一个。出现路线和绕墙解释，说明交互正常。

全程可以断网。不需要 Node.js、Python、数据库、Docker、服务器、模型账号或 API Key。
若首页显示「继续」，可从「8 站路线」进入「认识 A*」，不必重置进度。

<img src="../../06-实际截图/home.png" alt="N2 首页：左侧是开始第 1 站，右侧是从 S 到 G 的立体格子地图，底部列出八站" width="100%">

> **首页怎么看：** 黄色按钮进入课程。下方的路线图图标可直接选站；上方的证书预告只展示样张。

### 路线 B · 约 10 分钟，复核一次实验

先打开包根的 [00-打开最新参赛材料.html](../../00-打开最新参赛材料.html)，作品在 `03-离线体验/`。
也可以直接打开 [N2 单文件](../../03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html)。代码托管平台的文件预览页不会运行课程。

| 时间 | 操作 | 核对结果 | 遇到问题 |
| --- | --- | --- | --- |
| 0–1 分 | 解压，在包根目录执行[自检第 1 步](#checks) | HTML 指纹与本页相同 | [文件校验](#checks) |
| 1–3 分 | 打开作品，完成路线 A 的第 3–5 步；对照 PDF 第 4 页 | 能先猜步数，再看到路线 | [打开页面](#checks) |
| 3–6 分 | 进第 8 站，按下方步骤只擦一格墙 | 两次结果并排显示，路线少走 12 步 | [实验复位](#checks) |
| 6–8 分 | 对照 PDF 第 11、24 页；已备好依赖可跑[自检第 2、3 步](#checks) | 区分路线步数与展开格数，检查错误参考值是否被识别 | [复核工具](#checks) |
| 8–10 分 | 对照第 7 站提交前后两张截图，查看独立演示说明 | 能指出哪条记录解释了这次选格 | [媒体播放](#checks) |

### 现在试试：只擦掉一格墙

从首页「8 站路线」选「自由实验」，或在课内打开「八站目录」选第 8 站。
使用「绕路挑战」的 **9 列 × 7 行** 地图，不移动 S 和 G。

1. 点「下一步」，预测哪种算法展开更少，点「提交预测并对比」。这里的**展开**指取出一格，检查从它还能走到哪里。
2. 点「固定本轮作对照」。在「编辑画笔」选择「擦除障碍」，点最上面一行正中的墙 `(4,0)`。坐标从 0 开始。
3. 再次预测并提交。先找「只改了 1 格墙」，再读三组数字。

| 观察量 | 原图 | 擦墙后 | 怎么解释 |
| --- | ---: | ---: | --- |
| 两种算法找到的最短路线 | 20 步 | 8 步 | 原来要向下绕 6 步，再向上走 6 步。现在可以直走。 |
| BFS 展开 | 56 格 | 32 格 | BFS 逐层向外查，仍会检查路线两侧的格子。 |
| A* 展开 | 35 格 | 8 格 | 在这张图上，指向终点的估计恰好引导搜索沿直线前进。 |

[看实验截图](../../06-实际截图/stations/08-playground.png) · [核对采集结果](../../06-实际截图/station-shots.json) · [技术文档第 11 页](../../02-技术文档/PathLab_AI_v4_国赛版_N2_技术文档.pdf#page=11)

<a id="setup"></a>

## 环境配置

**只看作品可跳到[八站图解](../../06-实际截图/八站图解.html)。** 下列工程环境用于跑测试或启动开发服务。

| 项目 | 直接体验 N2 | 复核工程与算法（可选） |
| --- | --- | --- |
| 入口 | 本机打开 `.html`，允许 JavaScript | 在本 README 同级（`04-源码与演进/工程/`）执行工程命令 |
| 浏览器 | 建议桌面 Edge 或 Chrome | 离线浏览器脚本使用本机 Microsoft Edge |
| 依赖 | HTML 自带运行时、课程图像和教学视频 | 工程要求 Node.js `>=22.13.0` 和 npm；独立复算用 Python 3.9+ 标准库 |
| 网络 | 获得文件后，八站课程可离线使用 | 首次装包通常要联网；复算和已装好依赖的浏览器检查不需要模型服务 |
| 数据 | 当前浏览器的本机存储 | 使用空白配置运行自动化，不读取个人学习进度 |


**PowerShell** · 请在干净的工程副本目录（本文件同级）执行。`ci` 会重建该副本的 `node_modules`。

```powershell
node --version
.\scripts\Invoke-ProjectNpm.ps1 ci
.\scripts\Invoke-ProjectNpm.ps1 run check
```

[项目脚本](scripts/Invoke-ProjectNpm.ps1) 会进入应用目录，把 npm 缓存和临时文件放在项目的 `.cache/`。
它禁用安装生命周期脚本、浏览器自动下载和 Next.js 遥测。无需全局安装依赖。

工程版与 N2 单文件用途不同。`build:html` 不能重建 N2 全部交互层。首次装依赖请在单独的干净副本中进行；校验清单请先在未安装依赖的原包复核。

## 依赖清单

### 单文件里有什么

| 内嵌内容 | 用途 |
| --- | --- |
| React、React DOM `19.3.1` | 在本机渲染课程界面，配合内联 JavaScript 和 CSS 工作。 |
| 4 张 JPG、1 张 WebP | 公式、流程、应用示意和向导形象。 |
| 1 段教学 MP4 | 第 4 站按需从 Base64 解码为本机 Blob 播放，与独立的 6 分钟演示分开。 |

打开作品不用安装上述依赖，也不需要从 CDN 拉取脚本或字体。

### 源码依赖

直接版本来自 [package.json](PathLab-AI/package.json)，传递依赖见 [package-lock.json](PathLab-AI/package-lock.json)。

| 用途 | 包与锁定版本 |
| --- | --- |
| 工程框架 | `next 16.4.2` · `react 19.3.1` · `react-dom 19.3.1` |
| 数据结构校验 | `ajv 8.20.0` |
| 类型检查 | `typescript 5.9.3` · `@types/node 24.19.2` · `@types/react 19.3.0` · `@types/react-dom 19.3.0` |
| 静态检查 | `eslint 9.39.5` · `eslint-config-next 16.4.2` |
| 浏览器与可访问性测试 | `@playwright/test 1.64.1` · `@axe-core/playwright 4.14.0` |

<a id="env"></a>

## 环境变量模板

**默认 `AI_ENABLED=false`。不创建 `.env.local` 也能完成八站。** 离线 HTML 不读取该文件，也不带模型密钥。

### 仅在工程版中可选：8 个变量及安全边界

下面是 [.env.example](PathLab-AI/.env.example) 原文。模板中的模型名是配置示例，不代表账号已开通服务。

```dotenv
# Disabled until the owner configures credentials, budget and explicit data consent.
AI_ENABLED=false
AI_BASE_URL=https://api.deepseek.com
AI_MODEL=deepseek-flash
AI_API_KEY=
# Independent random access token, at least 32 characters; NEVER use the provider API key here.
AI_ACCESS_TOKEN=
# Exact browser origin; adjust the port if starting on another port.
AI_ALLOWED_ORIGIN=http://127.0.0.1:3000
AI_TIMEOUT_MS=8000
# Process lifetime attempt cap (including provider failures); restart resets this, NOT a money cap.
AI_MAX_REQUESTS=20
```

模板只供工程版选择性接入服务时参考。不要将密钥放入本包；无须开启模型或调用远程接口。

<a id="checks"></a>

## 三步自检 · 在解压包根目录（非工程子目录）执行

```powershell
python -B .\09-核验与边界\verify.py
python -B .\04-源码与演进\复现脚本\check_n2.py
node .\04-源码与演进\复现脚本\verify_n2.cjs
```

第 1 步核对哈希、内链和选编负对照；第 2 步不依赖浏览器，复算五选格、一次开门、两次竞速和加权反例。第 3 步需要已安装的工程依赖和本机 Edge，以独立临时档案运行，不是学习效果评价。请勿对含原始文件的工作目录直接运行依赖重装。之前提到的“包根”指能看到 `00-打开最新参赛材料.html` 的目录。

[回到作品介绍](../../01-作品介绍/作品介绍.html) · [演示信息](../../07-演示视频/演示说明.html) · [核验边界](../../09-核验与边界/缺项清单.md)
