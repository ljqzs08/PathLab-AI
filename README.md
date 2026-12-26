# PathLab AI · A\* 路径学习实验室

<div align="center">

| 作品提交要求 | 在线查看 | 下载保存 |
| :--- | :--- | :--- |
| **[2.1 代码仓库与演进记录](#history)** | [作品源码](https://raw.githubusercontent.com/ljqzs08/PathLab-AI/main/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) · [提交历史](https://github.com/ljqzs08/PathLab-AI/commits/main/) · [Prompt 记录](prompts/records.md) · [历版网页](docs/site-history.md) | [源码 ZIP](https://github.com/ljqzs08/PathLab-AI/archive/refs/heads/main.zip) |
| **[2.2 复现性声明与重现指南（README.md）](#verify)** | **[在线运行课堂](https://ljqzs08.github.io/PathLab-AI/?v=0aadf5b)** · [10 分钟复现](#quickstart) · [依赖与环境变量](#setup) · [独立复算](#verify) | [离线 HTML](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2.html) |
| **[2.3 演示视频与技术文档](#demo)** | [播放演示](https://ljqzs08.github.io/PathLab-AI/video.html) · [阅读技术文档](https://ljqzs08.github.io/PathLab-AI/technical.html?v=d265c671) · [阅读作品介绍](https://ljqzs08.github.io/PathLab-AI/introduction.html?v=cd93a9b8) | [原片 MP4](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2-demo.mp4) · [技术 PDF](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2-technical.pdf) · [介绍 PDF](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2-introduction.pdf) |

  <p><a href="https://ljqzs08.github.io/PathLab-AI/?v=0aadf5b"><b>在线体验</b></a> · <a href="https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab_AI_v4_N2.zip"><b>下载完整参赛包</b></a> · <a href="https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261219">发布与校验</a></p>
  <a href="https://ljqzs08.github.io/PathLab-AI/?v=0aadf5b"><img src="docs/assets/n2/screens/home.png" width="100%" alt="PathLab AI 国赛 N2 首页：从起点出发，经过八站学习如何寻找最短路。点击在线运行课堂。"></a>
  <p><a href="#search-replay">同步回放</a> · <a href="#one-wall">一格之差</a> · <a href="#lessons">八站课程</a> · <a href="#trace-code">代码示例</a></p>
</div>

**同样走 8 步，为什么一种算法查了 29 格，另一种只查了 8 格？**

PathLab AI 是给初学者的寻路实验室。先猜下一格，再对照广度优先搜索（BFS）和 A\* 的真实选择，最后只改一格墙，检验自己的解释。算法负责选格和判定，AI 参与课程设计、代码迭代与复盘。离线课堂不调用远程模型。

<a id="quickstart"></a>

## 10 分钟复现

**评审整套材料**：下载 [PathLab_AI_v4_N2.zip](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab_AI_v4_N2.zip)（145.50 MB），完整解压后进入 `PathLab_AI_v4_N2`，双击 `00-打开最新参赛材料.html`。带视频版共 57 项。2026 年 12 月 26 日更新：作品介绍扩充至 14 页，新增开门实验与 AI 测试说明。包内 Git 历史保留 12 月 25 日的 165 条提交，后续文档修订见仓库。GitHub 自动生成的 `Source code` 不含独立演示视频。

**只体验作品**：[直接在线运行](https://ljqzs08.github.io/PathLab-AI/?v=0aadf5b)，或下载 [单文件 HTML](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2.html)（7.48 MB），用桌面 Edge 或 Chrome 打开，允许 JavaScript。图片与第 4 站教学片已内嵌，可断网使用，无需安装、账号、服务器或密钥。GitHub 代码预览页不会运行课程。

| 分钟 | 动手做 | 核对结果 |
| :--- | :--- | :--- |
| 0–2 | 第 1 站点「下一步」，依次选 S、G，猜最短步数，再看回放。 | 两种算法都走 **8 步**。BFS 展开 29 格，A\* 展开 8 格。 |
| 2–5 | 从八站目录进入第 7 站「施工区绕行」，选 BFS，比较入队号后提交预测。 | 第 2 次有效选择是 **(1, 0)**，入队序号为 1。[查看提交反馈](docs/assets/n2/screens/07-lab-feedback.png) |
| 5–8 | 第 8 站选「绕路挑战」，提交预测并固定本轮作对照。用「擦除障碍」只点顶行中间的墙 `(4, 0)`，重新提交。 | 路线 **20 → 8** 步；BFS 展开 **56 → 32** 格，A\* 展开 **35 → 8** 格。 |
| 8–10 | 对照[作品介绍](https://ljqzs08.github.io/PathLab-AI/introduction.html?v=cd93a9b8#p9)第 9 页的关门地图，把估计权重从 1 调到 2。 | 展开 **21 → 14** 格，路线却从 **10 → 12** 步。少查不一定少走。 |

这是抽查路线，不是完整课时。已有进度时可以从首页「8 站路线」直接选站。记录保存在当前浏览器；禁用本地存储后，刷新可能丢失进度。

<a id="search-replay"></a>

## 两条最短路，第一步一样吗？

[![第 1 站双图回放：BFS 先向上，A* 先向右。两条路线都是 8 步，展开数分别为 29 格与 8 格。](docs/assets/n2/search-replay.gif)](#trace-code)

看起点 `S` 旁的连线：BFS 找到的路先向上，A\* 找到的路先向右。**数字是展开顺序，连线才是最终路线。** 动图按选格次数同步，不能用来比较运行耗时。

<a href="#trace-code"><img src="docs/assets/n2/search-curve.png" width="100%" alt="走到各自最短路线上的第 3 步时，BFS 已展开 10 格，A* 只展开 3 格。点击查看复现代码。"></a>

两条路线的第 3 步都到达 `(2, 1)`。选中这一格前，BFS 已展开 10 格，A\* 只展开 3 格。[从搜索事件复现曲线](#trace-code)

<details>
<summary><b>先猜再看：没有岔路的走廊里，A* 还能少查吗？</b></summary>

**这次打平。** 两张地图起终点相同，最短路都是 23 步。「教学楼绕行」里，BFS 展开 299 格，A\* 展开 70 格；「单通道」里，两者都只需展开 23 格。

![两图的真实搜索范围：教学楼绕行少查 229 格，单通道的展开顺序完全相同。](docs/assets/n2/route-choice.png)

[核对这四组结果](docs/evidence/n2-20261219/independent.txt#L43-L46) · [独立复算代码](scripts/check-n2.py)

</details>

<a id="one-wall"></a>

### 一格墙，为什么能省 12 步？

[![第 8 站同一张地图，只擦掉顶行中央的一格墙，最短路从 20 步缩短为 8 步。](docs/assets/n2/one-wall.png)](docs/assets/n2/screens/08-playground.png)

原图要从墙底绕行，横向 8 步之外还得向下 6 步、向上 6 步。擦掉橙框里的一格就能直走。点击图解可查看实际界面。

<details>
<summary><b>查看实验明信片：哪些格子查过，却没有走过？</b></summary>

![原图 A* 最终走了 20 步，展开 35 格，其中 15 格不在最短路上。](docs/assets/n2/screens/postcard.png)

实线是最终路线，圆点记录路线外的展开。终章可以切换算法观察差异，并主动保存自己的明信片。

</details>

<a id="lessons"></a>

## 八站课程

| [01–02 认识寻路](docs/assets/n2/screens/01-intro.png) | [03–05 自己选格](docs/assets/n2/screens/05-primer.png) | [06–08 独立实验](docs/assets/n2/screens/07-lab.png) |
| :---: | :---: | :---: |
| ![第 1 站对照两种找法](docs/assets/n2/screens/01-intro.png) | ![第 5 站比较候选格](docs/assets/n2/screens/05-primer.png) | ![第 7 站预测前核对证据](docs/assets/n2/screens/07-lab.png) |
| 从起终点与障碍物出发，理解[生活里的导航](docs/assets/n2/screens/02-life.png)。 | 看[图解](docs/assets/n2/screens/03-pictures.png)和[视频例题](docs/assets/n2/screens/04-video.png)，用已走代价 `g` 加估计余程 `h`，算出 `f = g + h`。 | [闯关画路](docs/assets/n2/screens/06-game.png)，在工作台预测下一格，再到[自由实验](docs/assets/n2/screens/08-playground.png)改图对照。 |

预览证书不计进度，跳过的站可以回来补学。八站逐一确认后才会[正式签发](docs/assets/n2/screens/signed.png)。它记录课程完成情况，不代表掌握程度。

<a id="history"></a>

## 2.1 · 代码与演进

[在线运行](https://ljqzs08.github.io/PathLab-AI/?v=0aadf5b) · [查看 HTML 源码](https://raw.githubusercontent.com/ljqzs08/PathLab-AI/main/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) · [源码定位表](docs/README.md) · [完整 Git 历史](https://github.com/ljqzs08/PathLab-AI/commits/main/) · [29 份网页与 5 次补丁](docs/site-history.md) · [分阶段演进日志](docs/evolution-log.md)

**从作者的一句纠正，查到实际改动。** 参赛包保留制作时的 150 次提交记录和去重源码快照，截止到 [`fd31443`](https://github.com/ljqzs08/PathLab-AI/commit/fd31443bacdaf7d4627d860d1aaa8f5383f575da)。仓库继续记录后续整理，不把后来的提交倒填进原件。

| 迭代 | 作者指出的问题 | 可复查的改动 |
| --- | --- | --- |
| [完整离线课堂](prompts/records.md#offline) | 需要的是能直接运行的作品，而不是一个网址入口。 | [嵌入运行时与素材](https://github.com/ljqzs08/PathLab-AI/commit/4b117292176d36c9d6fe6b5edaea66131ec21a2b)，断网打开。 |
| [辅助复盘](prompts/records.md#assist) | 独立网页里找不到手动复盘入口。 | [增加常驻入口](https://github.com/ljqzs08/PathLab-AI/commit/8c1e6c9df3178ef42a65542d9a5efbebd9e7eed2)，修正外链触发时机。 |
| [标题交互](prompts/records.md#hover) | 作者先报图案看不见，再澄清应在鼠标移入时触发。 | [修正触发条件](https://github.com/ljqzs08/PathLab-AI/commit/9b3f5006951769394149d13016964f4f78f6ef50) → [改为悬停](https://github.com/ljqzs08/PathLab-AI/commit/210251f221c80a54eef0691af34ead12fad68f2d)，核对十个字符。 |

[57 次作者输入、161 条 AI 可见回复](prompts/records.md) · [15 张原始照片与提问附件](prompts/README.md#photos) · [C01–C03 工程记录](prompts/engineering.md#engine)。共用的连续开发轮、作者反馈和 AI 自测分开标明。

<a id="verify"></a>

## 2.2 · 复现性声明与验证

网页沿用 `20261215` 文件名，实际为 **2026-12-19 的 E085**。包内 `03-离线体验`、仓库源码与单独下载的 HTML 内容一致。网页 SHA-256：

```text
57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f
```

**在完整参赛包中**，进入 `PathLab_AI_v4_N2` 目录。独立复算只需 Python 3.9+ 标准库；还原另需 Git。无需联网，建议在非系统盘短路径操作。

```powershell
python -B .\04-源码与演进\独立复算.py
python -B .\04-源码与演进\还原源码.py
```

第一条从实际地图复算选格、开门、竞速与加权反例。第二条重放 5 次网页变更，预期末行 `PASS: E066 + 5 HTML changes = E085, byte for byte`。

**在完整 Git 仓库中**，从根目录运行下面一条命令即可复核历史、对话与算法。没有 `.git` 的源码 ZIP 请改用 `python -B scripts/check-n2.py` 单独复算。

```powershell
python -B scripts/verify-n2-history.py
```

<a id="setup"></a>

### 工程依赖与环境变量

离线作品没有必填环境变量。仅复查 [Next.js 基础工程](PathLab-AI/README.md) 时才需要 Node.js ≥ 22.13.0、npm 和 PowerShell。工程构建不会自动生成 N2 的国赛交互层。浏览器回归另需桌面 Edge。

- 运行依赖：Next.js 16.4.2、React / React DOM 19.3.1、Ajv 8.20.0。开发工具包括 TypeScript、ESLint、Playwright 和 axe。[完整清单](PathLab-AI/package.json) · [锁文件](PathLab-AI/package-lock.json)
- [八项环境变量模板](PathLab-AI/.env.example)：默认 `AI_ENABLED=false`，无需填写密钥。只有启用可选服务端复盘时才在 `PathLab-AI/.env.local` 本地配置，勿提交凭证。

<details>
<summary><b>在干净仓库副本运行工程测试和离线交互回归</b></summary>

从 Windows 仓库根目录执行。`ci` 会按锁文件重装依赖，首次安装需要网络或有效的 npm 缓存。完整包中的「复核工程」使用包内 README 给出的路径。

```powershell
.\scripts\Invoke-ProjectNpm.ps1 ci
.\scripts\Invoke-ProjectNpm.ps1 run check
node scripts/verify-n2.cjs
node scripts/verify-interfaces.cjs
```

AI 执行的工程检查覆盖类型、静态检查与 171 项测试。浏览器验证包含跳过补学、主题、存档、标题、证书和明信片。算法自检另有负对照：在内存中把开门预期由 4 改为 5，应只出现 1 项不匹配，恢复后回到 8/8。[复测记录](docs/evidence/n2-20261219/)

</details>

<a id="trace-code"></a>

### 用代码复现第 1 站

**CLI · 比较路径长度与展开数**

在仓库根目录运行，直接调用[入门课算法](PathLab-AI/src/domain/learning/astar-primer.ts)，无需安装 npm 依赖。

```bash
node --experimental-strip-types --input-type=module -e "
  import { buildPrimerTrace } from './PathLab-AI/src/domain/learning/astar-primer.ts'
  const { bfs, astar } = buildPrimerTrace()
  console.table({ BFS: bfs, 'A*': astar }, ['pathLength', 'expandedCount'])
"
```

**JavaScript · 还原每个数据点**

把下面的代码保存为仓库根目录的 `curve.mjs`，运行 `node --experimental-strip-types curve.mjs`。横轴是各自最短路线上的步数，纵轴是选中该格之前已经展开的格数。算法选中终点就停止，因此终点不计入展开数。

```javascript
import { PRIMER_INPUT } from './PathLab-AI/src/domain/learning/astar-primer.ts'
import { runBfs } from './PathLab-AI/src/domain/algorithms/bfs.ts'
import { runAstar } from './PathLab-AI/src/domain/algorithms/astar.ts'

const key = ({ x, y }) => `${x},${y}`

function curve(search) {
  const { path, events } = search(PRIMER_INPUT)
  const counts = new Map()
  let expanded = 0

  for (const { type, payload } of events) {
    if (type === 'node_selected') counts.set(key(payload.node), expanded)
    if (type === 'node_expanded') expanded++
  }
  return path.map(cell => counts.get(key(cell)))
}

console.log('BFS', curve(runBfs))   // [0, 1, 5, 10, 14, 17, 20, 24, 29]
console.log('A*', curve(runAstar))  // [0, 1, 2, 3, 4, 5, 6, 7, 8]
```

<a id="demo"></a>

## 2.3 · 演示视频与技术文档

| 材料 | 建议从哪里看 |
| --- | --- |
| [在线播放 · 07:00](https://ljqzs08.github.io/PathLab-AI/video.html) · [下载原片](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2-demo.mp4) | 1080p。04:00–06:56 为 AI 协同复现，05:56 起对照[跳过与补学](prompts/course.md#c3)的需求、代码和复测。画面已含字幕，[SRT](国赛/同步字幕.srt) 可用于检索。 |
| [技术文档 · 30 页](https://ljqzs08.github.io/PathLab-AI/technical.html?v=d265c671) · [下载 PDF](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2-technical.pdf) | 第 14–18 页：意图与上下文；19–23 页：架构与约束；24–28 页：复现与验证；第 30 页：网页指纹与文件索引。 |
| [作品介绍 · 14 页](https://ljqzs08.github.io/PathLab-AI/introduction.html?v=cd93a9b8) · [下载 PDF](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2-introduction.pdf) | 第 8、9 页看对照实验，第 11–13 页看版本改进、关键技术与 AI 测试。 |

视频中的 AI 协同片段是结合开发记录与复测画面剪辑的复现，不是连续的原始开发录屏。树木位移由 AI 自测发现。项目展示不额外授予第三方素材使用许可。

---

[参赛入口](00-正式参赛入口.md) · [附件 SHA-256](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/SHA256SUMS.txt) · [版本与验证边界](docs/progress-status.md) · [返回快速复现](#quickstart)
