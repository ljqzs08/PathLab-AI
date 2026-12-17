# PathLab AI · N2｜10 分钟复现指南

**目标：** 分清“查过多少格”和“最短路走多少步”。用同一张地图、一次改动、两组数字核对自己的解释。

[打开作品](03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html) · [作品介绍](01-作品介绍/PathLab-AI-N2-作品介绍.pdf) · [技术文档](02-技术文档/PathLab_AI_v4_国赛版_N2_技术文档.pdf) · [演示视频](07-演示视频/PathLab-AI-N2-功能演示与AI协同.mp4)

[GitHub 作品仓库](https://github.com/ljqzs08/PathLab-AI) · [完整提交历史](https://github.com/ljqzs08/PathLab-AI/commits/main/) · [关键源码与 9 次网站提交](04-源码与演进/源码与演进.html) · [Prompt 历史快照](05-开发证据/Prompt历史快照.html)

## 1　离线体验：无需开发环境

完整解压后，双击 [材料首页](00-打开最新参赛材料.html) 中的“打开 N2 作品”，或在桌面 Edge / Chrome 直接打开 `03-离线体验` 中唯一的 HTML。请允许 JavaScript。课程运行时、图片和第 4 站教学视频均已内嵌，不需要 npm、账号、数据库或 API 密钥。若已有浏览进度，可从「8 站路线」选站。

| 时间 | 操作 | 预期结果 |
|---|---|---|
| 0–2 分钟 | 第 1 站点「下一步」，依次点 S、G，先猜最短步数。 | 两种算法最终都走 8 步。继续回放可看到 BFS 展开 29 格、A* 展开 8 格。 |
| 2–5 分钟 | 第 7 站「施工区绕行」，进入预测，先比较入队号再选格、提交。 | 第 2 次有效选择是 (1,0)，入队序号 1。[对照提交前后实景](06-实际截图/八站图解.html#s7)。 |
| 5–8 分钟 | 第 8 站「绕路挑战」，提交预测并固定本轮作对照；只擦顶行中间的墙 (4,0)，再提交。 | 路线 20→8 步，BFS 展开 56→32 格，A* 展开 35→8 格。起点、终点不变。 |
| 8–10 分钟 | 对照作品介绍第 9 页的关门图，比较普通与加权搜索。 | 估计权重 1→2，展开 21→14 格，路线 10→12 步。少查不一定少走。 |

十分钟是抽查路线，不是完整课程学时。站点访问、确认完成和首次作答分开记录。预览证书不计进度，正式签发须八站均确认。

## 2　源码和独立复算

N2 的实际交付源码就是 `03-离线体验` 中的单文件。用文本编辑器查找 `selfCheck`、`lensRun`、`readJourney` 和 `advance`。用 PowerShell 在本包根目录执行：

```powershell
Get-FileHash -Algorithm SHA256 .\03-离线体验\*.html
python -B .\04-源码与演进\独立复算.py
```

网页 SHA-256：`c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`。第二条只需 Python 3.9+ 标准库，不写入存档；预期最后一行为 `PASS: 5 choices + 1 door + 2 races + weighted example`。这项检查从网页读取地图，独立计算结果，并非重放预先保存的结论。

## 3　工程环境（仅复查代码仓库时需要）

工程要求 Node.js `>=22.13.0`、npm；本次浏览器复测使用 Node 24.19.0、桌面 Edge 159 和 Playwright。原仓库中，`PathLab-AI/package.json` 定义直接依赖，`PathLab-AI/package-lock.json` 固定依赖树。首次安装需要联网或已具备依赖缓存。工程环境准备不计入上面的十分钟。

- 运行依赖：`next 16.4.2` · `react 19.3.1` · `react-dom 19.3.1` · `ajv 8.20.0`。
- 开发依赖：`typescript 5.9.3` · `@axe-core/playwright 4.14.0` · `@playwright/test 1.64.1` · `@types/node 24.19.2` · `@types/react 19.3.0` · `@types/react-dom 19.3.0` · `eslint 9.39.5` · `eslint-config-next 16.4.2`。

在具有对应提交的**干净仓库副本根目录**执行（不是本材料包目录）。`ci` 会重装该副本的依赖。运行脚本前请按本机策略检查其来源。

```powershell
.\scripts\Invoke-ProjectNpm.ps1 ci
.\scripts\Invoke-ProjectNpm.ps1 run check
node 国赛/techdoc_20261216/src/verify_n2.cjs
```

前两条安装依赖并执行类型、静态和工程测试。第三条对实际 N2 运行离线交互检查，需要已安装 Edge；可检查八站补学和发证、内核 8/8，并在内存里将一次开门的预期由 4 改为 5，验证只出现 1 项异常，恢复后仍为 8/8。工程构建和运行当前 N2 是不同操作，`build:html` 不会生成 N2 全部交互层。

### 环境变量模板

以下为仓库 `PathLab-AI/.env.example` 的八项配置，省略注释。离线体验无需创建任何文件。仅在自行启用工程服务端复盘时，才在工程副本中另建私有配置；不要把密钥交给评审或提交 Git。

```dotenv
AI_ENABLED=false
AI_BASE_URL=https://api.deepseek.com
AI_MODEL=deepseek-flash
AI_API_KEY=
AI_ACCESS_TOKEN=
AI_ALLOWED_ORIGIN=http://127.0.0.1:3000
AI_TIMEOUT_MS=8000
AI_MAX_REQUESTS=20
```

## 4　从需求到复测

7 分钟演示：00:16 起体验课程；04:00 起看 AI 协同复现；05:56–06:56 对照跳关需求、AI 建议、提交 `9b35fd2` 的代码和实际补学复测。录像的复演片段与开发当日的[原始可见消息](05-开发证据/Prompt历史快照.html#c3)分开标明。技术文档第 12–26 页说明意图控制、架构和复现方法。
