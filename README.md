<div align="center">
  <p><a href="https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2.html">
    <img src="docs/assets/n2/pathlab.png" width="100%" alt="PathLab AI 国赛 N2 · 让每一步，都有理由。下载单文件，离线练习 BFS 与 A* 寻路。">
  </a></p>
  <p>
    <a href="https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2.html"><b>下载离线作品</b></a>　·　<a href="https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2-review.zip"><b>完整参赛包</b></a>　·　<a href="https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2-demo.mp4">7 分钟演示</a>
  </p>
  <p><a href="#quickstart">复现</a> · <a href="#lessons">课程</a> · <a href="#verify">源码</a> · <a href="国赛/作品介绍.pdf">作品介绍</a> · <a href="国赛/技术文档.pdf">技术文档</a> · <a href="prompts/README.md">对话记录</a></p>
</div>

**同样走 8 步，为什么一种算法查了 29 格，另一种只查了 8 格？**

PathLab AI 是一间给初学者的寻路实验室。你先猜下一格，再逐步回放广度优先搜索（BFS）和 A\* 的选择，最后自己改地图，看原来的解释还成不成立。第 1 站两条路一样短，差别在于**找到路之前，算法检查了多少格**。

判断来自真实搜索记录。AI 参与课程与代码迭代，不替算法选格，也不需要你提供模型密钥。

<a href="#trace-code"><img src="docs/assets/n2/search-curve.png" width="100%" alt="第 1 站搜索轨迹：两条最短路线均为 8 步，选中终点前 BFS 展开 29 格，A* 展开 8 格。点击查看复现代码。"></a>

两条路线的第 3 步都到达 `(2, 1)`。选中这一格之前，BFS 已经展开 **10 格**，A\* 只展开了 **3 格**。[用代码复现这两条曲线 ↓](#trace-code) · [看两种算法同步回放 ↓](#search-replay)

<a id="quickstart"></a>

## 10 分钟复现

**评委快速入口：** [下载一个 HTML，双击运行](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2.html) · [逐条查对话和附图](prompts/README.md) · [按提交找回 29 个网站版本](docs/site-history.md)

用桌面 Edge 或 Chrome 打开下载的 `PathLab-AI-N2.html`（7.47 MB），允许 JavaScript。图片和第 4 站教学片都在文件里，断网也能上课。**不需要安装依赖、启动服务器或注册账号。**

| 分钟 | 在页面里做什么 | 核对结果 |
| :--- | :--- | :--- |
| 0–2 | 开始第 1 站 → 下一步 → 依次点 S 和 G，预测最少步数，再看回放。 | 都走 **8 步**；BFS 展开 29 格，A\* 展开 8 格。 |
| 2–5 | 从八站目录到第 7 站「施工区绕行」，进入预测，比较入队号再提交。 | 第 2 次有效选择是 **(1, 0)**，入队序号为 1。[提交后反馈](国赛/techdoc_20261216/assets/stations/07-lab-feedback.png) |
| 5–8 | 第 8 站「绕路挑战」→ 下一步 → 提交预测并对比 → 固定本轮作对照。选「擦除障碍」，只点顶行正中的墙 `(4, 0)`，重新预测并提交。 | 提示「只改了 1 格墙」。步数 **20 → 8**，BFS 展开 **56 → 32**，A\* 展开 **35 → 8**。 |
| 8–10 | 打开[作品介绍](国赛/作品介绍.pdf)第 9 页，对照同一张关门地图的两种估计权重。 | 权重从 1 调到 2，展开 **21 → 14** 格，路线反而从 **10 → 12** 步。 |

十分钟用于抽查，不是完整课时。已有进度时点首页「8 站路线」选站，无需清空存档。

<a id="search-replay"></a>

### 同样走 8 步，第一步也一样吗？

![第 1 站双图回放：BFS 先向上，A* 先向右。两条最短路都走 8 步，分别展开 29 格和 8 格。](docs/assets/n2/search-replay.gif)

盯住起点 `S`：BFS 找到的路线先向上，A\* 找到的路线先向右。格内数字表示展开顺序，连线才是最后走的路。回放按选格次数同步，不代表运行耗时。

<details>
<summary><b>先猜再看：换成一条没有岔路的走廊，A* 还能少查吗？</b></summary>

**这次打平。** 两张地图的起点、终点相同，最短路都是 **23 步**。在「教学楼绕行」里，BFS 展开 299 格，A\* 展开 70 格；在「单通道」里，每一步都只有一个新方向可走，两者都展开 23 格。

![两张地图的实际搜索范围：教学楼绕行时 A* 少展开 229 格；单通道中两种算法检查的格子完全相同。](docs/assets/n2/route-choice.png)

[核对这四组结果](国赛/techdoc_20261216/src/facts-check.txt#L43-L46) · [查看独立复算代码](国赛/techdoc_20261216/src/check_n2.py)

</details>

### 一格墙，为什么能省 12 步？

<a href="国赛/techdoc_20261216/assets/stations/08-playground.png"><img src="docs/assets/n2/one-wall.png" width="100%" alt="第 8 站实测地图重绘：左图必须向下绕 6 步再返回，右图擦掉顶行中央一格后可直行。橙框为唯一改动，绿线为一条最短路。"></a>

原图只能从墙底绕过，横向 8 步之外还得向下 6 步、向上 6 步。擦掉橙框里的一格，就能沿顶行直走。图中绿线是一条最短路；**展开数**统计的是算法取出并检查邻居的格子，两者不能混用。[查看当次实验界面](国赛/techdoc_20261216/assets/stations/08-playground.png)

<a id="lessons"></a>

## 八站课程

| [先认地图](国赛/techdoc_20261216/assets/stations/01-intro.png) | [再自己选格](国赛/techdoc_20261216/assets/stations/05-primer.png) | [用记录解释选择](国赛/techdoc_20261216/assets/stations/07-lab.png) |
| :---: | :---: | :---: |
| ![第 1 站，对照两种搜索](国赛/techdoc_20261216/assets/stations/01-intro.png) | ![第 5 站，比较候选格](国赛/techdoc_20261216/assets/stations/05-primer.png) | ![第 7 站，提交预测前核对证据](国赛/techdoc_20261216/assets/stations/07-lab.png) |
| **01–02 认识寻路**：从起终点到[生活里的导航](国赛/techdoc_20261216/assets/stations/02-life.png)。 | **03–05 学会选择**：看[图解](国赛/techdoc_20261216/assets/stations/03-pictures.png)和[视频例题](国赛/techdoc_20261216/assets/stations/04-video.png)，用已走代价 `g` 和估计余程 `h` 算出 `f = g + h`。 | **06–08 独立实验**：[闯关画路](国赛/techdoc_20261216/assets/stations/06-game.png)，到工作台做预测，再自由改图。 |

可以跳过，也可以回来补学。预览证书不会增加进度，八站逐一确认后才能签发。它记录课程完成情况，不代表掌握程度。[看一次跳过与补学的复测](prompts/README.md#skip)

<a id="verify"></a>

## 源码与验证

**[N2 的 HTML](国赛/PathLab_AI_v4_国赛版_N2_20261215.html) 既是作品，也是可读源码。** GitHub 文件页不会直接运行它。下载后搜索 `selfCheck`、`lensRun`、`readJourney` 和 `advance`，可分别定位算法自检、权重对照、进度恢复与签发条件。[源码定位表](docs/README.md)

在仓库根目录执行以下命令，只需 **Python 3.9+ 标准库**。脚本读取 HTML 内的地图重新计算，不会改写学习记录。

```powershell
python -B 国赛/techdoc_20261216/src/check_n2.py
```

预期末行：`PASS: 5 choices + 1 door + 2 races + weighted example`。完整参赛包内的等价命令为 `python -B 04-源码与演进/独立复算.py`。

**想核对代码从哪里来？** 在带完整历史的 Git 仓库根目录运行 `python -B scripts/verify-n2-history.py`。它会比对原始提交、核对三条迭代的可见消息和附图，再运行上面的独立复算。N2 延续 N1 的教学内容，并单独开发八站学习层。[查看 29 个网站版本和基础工程构建方法](docs/site-history.md)

<details>
<summary><b>工程依赖、环境变量与离线交互回归</b></summary>

[PathLab-AI/](PathLab-AI/README.md) 是课程基础工程，不是 N2 的启动器。`build:html` 不会重建 N2 的全部独立交互层。以下命令从干净的仓库副本根目录执行，`ci` 会重装依赖。首次安装需要网络或可用的 npm 缓存。

- 环境：Node.js ≥ 22.13.0、npm、PowerShell；交互验证另需桌面 Edge。本次验证使用 Node 24.19.0、Edge 159。
- 运行依赖：Next.js 16.4.2、React / React DOM 19.3.1、Ajv 8.20.0。开发工具包括 TypeScript、ESLint、Playwright 和 axe。[完整清单](PathLab-AI/package.json) · [依赖锁](PathLab-AI/package-lock.json)
- 离线 N2 **没有必填环境变量**。仅基础工程启用可选服务端复盘时，才按[八项环境变量模板](PathLab-AI/.env.example)配置本地 `.env.local`。默认 `AI_ENABLED=false`，密钥与访问令牌留空。不要把凭证写入 HTML 或提交到 Git。

```powershell
.\scripts\Invoke-ProjectNpm.ps1 ci
.\scripts\Invoke-ProjectNpm.ps1 run check
node 国赛/techdoc_20261216/src/verify_n2.cjs
```

工程检查覆盖类型、静态检查与 171 项测试。N2 单独验证八站、跳过补学、主题、证书与离线请求；脚本还在内存中把开门预期从 4 改为 5，必须检出 1 项不匹配，恢复后回到 8/8。以上为 AI 执行的自动化验证。

</details>

<details>
<summary><b>核对下载文件与版本</b></summary>

在下载目录运行 `Get-FileHash .\PathLab-AI-N2* -Algorithm SHA256`，按文件名与 [SHA256SUMS.txt](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/SHA256SUMS.txt) 核对。网页 SHA-256 为 `c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`。

如果浏览器只显示代码，确认下载的是 `.html` 而不是保存的 GitHub 页面。若浏览器限制本机存储，跨次打开可能不能恢复进度。更换浏览器或移动文件前，先导出需要保留的内容。

</details>

<a id="trace-code"></a>

### 复现第 1 站的搜索曲线

**CLI · 对比路径长度和展开格数**

在仓库根目录用 Node.js 22.13.0 或更高版本运行。示例直接调用[第 1 站的算法](PathLab-AI/src/domain/learning/astar-primer.ts)，不用安装依赖或启动网站。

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

## 参赛材料与 AI 协作

**[下载完整参赛包](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2-review.zip)**，完整解压后打开 `00-打开最新参赛材料.html`。包内 21 项材料包括独立演示视频。GitHub 自动生成的 `Source code` 不含演示，非完整参赛包。

| 想核对什么 | 阅读入口 |
| --- | --- |
| 教学设计与实验结果 | [12 页作品介绍](国赛/作品介绍.pdf) · [30 页技术文档](国赛/技术文档.pdf)，第 12–26 页说明意图控制、架构与可复现性 |
| 一条需求如何改变代码 | [分步学习](prompts/README.md#route) · [提前预览](prompts/README.md#preview) · [跳过与补学](prompts/README.md#skip)，同一会话 7 次输入、15 条可见回复，对应 9 次网页提交 |
| 哪些修改由作者引导 | [真实纠正记录](prompts/README.md#correction) · [7 分钟视频](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261218/PathLab-AI-N2-demo.mp4)，04:00 起看 AI 协同，05:56–06:56 对照作者要求、代码与补学实测。这是依据开发记录剪辑的复现。 |
| 完整版本演进 | [Git 历史](https://github.com/ljqzs08/PathLab-AI/commits/main/) · [历版网页](docs/site-history.md) · [开发日志](docs/evolution-log.md) · [版本与证据边界](docs/progress-status.md) |

---

[国赛入口](00-正式参赛入口.md) · [Release 与校验值](https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261218) · [返回快速复现](#quickstart)　｜　公开展示不授予额外的代码或素材使用许可。
