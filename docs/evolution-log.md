# 开发演进与参赛证据索引

更新日期：2026-10-25（各阶段保留原日期）。事实来自实际操作，不补造之前的代码、提交、缺陷或用户追问。

## 当前状态

- Git 仓库根目录：本工作区；应用目录：`PathLab-AI/`，不另建嵌套仓库。
- 分支为 `main`；文档/工具基线已真实提交：`30523e1622322bd44592b87f3c550cb8a88ef279`，只包含当时已有规格、规则与归档工具，不包含未来应用功能。当时没有远程仓库；E020 已按授权推送 GitHub，状态以带日期的阶段记录为准。
- 2026-10-17 用户提供作者名称 `LJQZS08` 与邮箱；已仅在本仓库配置 `user.name` / `user.email`，并核对实际作者与提交者身份。保留仓库级 `user.useConfigOnly=true`；未更改全局配置、伪造身份或倒填时间。
- 阶段 0 规格、阶段 1 应用壳、阶段 2/3 BFS/A* 与二叉堆、阶段 4 门控预测/Canvas/回放均已实现；阶段 5 本地条件实验、真实前后指标、证据反馈和解释报告已连接工作台。阶段 6 已完成本机自动存档、JSON 备份/预览/确认、安全恢复与旧档保护；E015 已接入自由地图，E017 已实现可选 DeepSeek 服务端复盘（默认关闭、未真实联调），不是最终参赛交付。E000—E004 最终答复均已补齐；E005—E009 同一自主轮已补齐 9 条真实可见消息（含最终答复）。E016 已整理核心链、补齐 E015 最终答复并准备体验包，当前缺口见最新章节。当前功能与证据缺口分列 progress-status.md，不用内部 0/3 证据口径概括开发完成度。
- 阶段 1 应用提交：`ca4aa7ddeba2c5dd44c6322c1af4f42975e48c26`；工具修复：`90e64270ae54efa26ab720b5ee2e521717b780a6`；阶段 1 证据索引：`f6994513aa362fd0152a92babdfdfb5275e78f60`。阶段 2 提交按 E004 登记，不改写历史。
- 初始阶段未创建或推送远程；E020 已按明确授权完成 Public GitHub 上传与匿名验证。E021 新材料的本地提交/推送状态单独记录，不能据旧访问快照宣称新材料已上传。

## 本轮 E000：强制演进与留证规则

| 字段 | 真实记录 |
|---|---|
| 用户意图 | 以后每轮对话和模块完成时，主动保留细粒度 Git 历史和真实 AI Prompt 过程；至少三条核心链包含用户引导 Bug 修复 |
| 原始 Prompt 与可见答复 | `prompts/sessions/2026-10-17-codex-policy-update.md`；同名 JSONL 含原文字段、原始记录行号和 SHA256 |
| 归档来源/局限 | 从当前会话真实本地记录只读提取可见文字，不是事后重建或原生全量导出；2026-10-17 已补齐真实最终答复，共 4 条消息，`finalCaptured=True`；未生成截图/录屏 |
| 变更 | `AGENTS.md`；总控 Prompt 包；`.gitignore`；可见消息提取脚本与回归检查；本索引 |
| 对既有方案的必要纠正 | 平台按用户最新摘录统一 GitHub；仓库与证据统一放父根目录避免漏入提交；视频 AI 协同片段由 1:45 修正为 2:15；移除未经核验的校内通知依据 |
| 实际问题 1 | 会话记录正被主程序写入，普通 ReadLines 读取失败；改为只读 FileStream 并允许读写/删除共享，不改动原始会话文件 |
| 实际问题 2 | Windows PowerShell 5.1 将无 BOM 的中文 UTF-8 PS1 按旧编码解析，导致字符串语法错误；只将执行脚本保存为 UTF-8 BOM 后复测通过，Markdown/JSONL 仍为 UTF-8 无 BOM |
| 问题引导者 | 上述问题由 AI 执行时自行发现、自行修复；用户未实际追加 Bug 指引，**不能冒充用户引导修复链** |
| 执行者 | AI 通过本地 PowerShell 实际执行；尚无人类验收记录 |
| 验证结果 | Windows PowerShell 5.1 与 PowerShell 7.6.5 各通过 14 项自动检查；2026-10-17 作者确认轮次已在两者重跑并各通过 14 项；真实会话提取在两者均成功 |
| Git 状态 | 已真实提交 `30523e1622322bd44592b87f3c550cb8a88ef279`；消息 `docs: establish competition evidence policy and prompt archives`；本索引在后续证据归档提交中登记该哈希，不改写基线 |
| 核心链计数 | 0/3；本轮是流程与工具准备，不算应用核心功能链 |

## E001：作者确认与首个真实基线（2026-10-17）

| 字段 | 真实记录 |
|---|---|
| 用户意图 | 提供 GitHub 名称 `LJQZS08` 与 Git 作者邮箱，解除本地提交的身份阻塞；不是远程发布授权 |
| 原始 Prompt 与可见答复 | `prompts/sessions/2026-10-17-git-author-baseline.md` 与同名 JSONL；已刷新为 3 条真实可见消息，`finalCaptured=True`；含实际最终答复 |
| 实际操作 | 仅配置本仓库作者名称与用户提供的邮箱；核对实际 author/committer；补齐 E000 最终答复；审查暂存范围后创建首个本地文档/工具基线 |
| 归档变更 | 本索引登记已经存在的基线哈希；归档本轮作者确认快照；不启动应用、不增加虚构功能或空提交 |
| 实际验证 | 本轮两版 PowerShell 各重跑并通过 14 项检查；核对两组真实 JSONL 全部消息的原文 SHA256；显式暂存文件清单与预期一致；暂存差异检查通过；限定文件中未匹配到所检查的常见凭证模式，但不等于全面安全认证 |
| 基线提交 | `30523e1622322bd44592b87f3c550cb8a88ef279`，`docs: establish competition evidence policy and prompt archives`；真实作者与提交者均为用户提供的身份，使用自然当前时间 |
| 当前归档提交 | 本记录与作者确认快照构成独立证据归档；用 `git log -- prompts/sessions/2026-10-17-git-author-baseline.jsonl` 定位，不为填入提交自身哈希反复 amend |
| 远程与隐私 | 无远程仓库、未 push、未变更 Public/评审权限；Git 作者元数据与本地原始 Prompt 含邮箱，未来发布前须确认公开范围 |
| 剩余缺口 | E001 最终答复已于阶段 0 开始补齐；三条应用核心链仍为 0/3，本轮不计入核心功能迭代 |

## 可复用验证命令

从仓库根目录运行：

```powershell
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File .\scripts\Test-PromptSnapshot.ps1
pwsh.exe -NoLogo -NoProfile -File .\scripts\Test-PromptSnapshot.ps1
```

当前脚本每个运行包含 17 项检查（E000/E001 当时为 14 项）：开放轮次不冒充已结束、中文原文保持、隐藏/系统消息排除、不隐式覆盖、真实最终答复追加、内部摘要/后续轮次排除、原文哈希、禁止篡改旧消息、拒绝歧义前缀、缺失 Prompt、会话身份、工作区范围、未写完尾行标注、输出路径穿越；另有生成标题尾空白、破折号式内部交接不被当成最终答复及其正文不导出的检查。阶段 5B 在两版 PowerShell 实测各 17/17，见 evidence/stage-5-prompt-tools.json；合成测试对话不能冒充真实参赛链。

测试使用明确标记的合成对话，仅作测试夹具；不作为真实参赛材料。检查目录和生成的测试快照均在本工作区内，用后删除；保留真实 Prompt 证据。

## 快照完整性与下一轮补齐操作

E000 已用下列命令读取真实记录补齐最终答复，共 4 条消息且 `finalCaptured=True`。重复刷新仍只允许追加原文，不推测生成：

```powershell
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File .\scripts\Export-PromptSnapshot.ps1 -PromptPrefix '**2.1代码仓库与演进记录**' -SessionId '01a146d1-cc80-7722-a40f-28321250bcce' -OutputStem '2026-10-17-codex-policy-update' -Refresh
```

核验输出 `finalCaptured=True`；若最终答复不在原始记录中，则如实标记缺失，采用真实导出/截图/录屏补充，不自行写成“原文”。

E001 已补齐至 3 条真实消息，含最终答复。以下命令为已执行的刷新记录：

```powershell
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File .\scripts\Export-PromptSnapshot.ps1 -PromptPrefix '[**LJQZS08**]' -SessionId '01a146d1-cc80-7722-a40f-28321250bcce' -OutputStem '2026-10-17-git-author-baseline' -Refresh
```

再核对 `finalCaptured=True`、原文哈希与未覆盖附件；不要把内部交接摘要当成人类 Prompt。

后续每轮使用本轮 Prompt 的唯一真实前缀及新的 OutputStem。若存在附件、图片或录屏，这个文字提取脚本不会替代对应原始媒体；须另外保留。发现公开材料含敏感信息时保留本地原件，提供标明脱敏范围的评审副本，不自动外发。

## 三条核心完整链跟踪

| 链编号 | 对应核心功能 | 人类初始 Prompt | AI 建议/修改 | 真实问题与复现 | 用户实际引导修复 | 回归验证 | 对应提交 | 状态 |
|---|---|---|---|---|---|---|---|---|
| C01 | 算法内核与确定性 | 阶段 2 与自主继续原文已归档 | BFS/A*/二叉堆已实现 | AI 自测失败与脚手架纠正已留原文；非人类引导 | 尚无真实用户引导修复 | 独立 oracle、schema、两版 shell；当前 92 项测试 | 5c3eec6 / 5ade0e8 | 功能已验证；完整链缺用户实际引导，不能计入完成数 |
| C02 | 预测交互、Canvas 与回放 | autonomous-iterations 原文已归档 | 私有轨迹、门控 UI、Canvas/DOM/回放已实现 | AI 自测与工具问题已留证；阶段 5 补充实际屏外焦点回归 | 尚无真实用户引导修复 | 四视口浏览器、DPR/像素/axe、键盘门控 | 572e15d / fd82d8f / f4a43ca | 功能已验证；完整链缺用户实际引导，不能计入完成数 |
| C03 | 学习诊断或反事实复盘 | autonomous-iterations 原文已归档 | 单因素条件实验、本地规则反馈、证据报告已实现 | AI 自测发现两项测试假设错误，另有检查发现 reset 禁用和实际焦点缺陷；角色已区分 | 尚无真实用户引导修复 | 六组合原图/新条件、引用边界、报告历史、四视口流程 | 3b2e9f3 / f4a43ca | 功能已验证；完整链缺用户实际引导，不能计入完成数 |

完整链可以跨多个真实对话与提交，不要求单轮凑齐。AI 自测自修有价值，但不能代替用户真实引导。没有实际 Bug 时不制造 Bug；可以围绕实际失败或明确验收偏差记录迭代，最终是否满足赛事条款须按真实材料核对。

## 后续每轮记录字段

1. 事件编号、日期、模块/核心链编号及本轮目标。
2. 原始 Prompt、AI 可见建议、用户追加约束的文件及消息位置。
3. 实际修改文件、设计决定和验收标准。
4. 问题/复现条件；谁发现、谁运行、谁引导，不混淆角色。
5. 实际检查命令、结果和未覆盖范围。
6. 对应真实提交哈希；没有提交则明确缺口与原因。
7. 当前链状态：规划 / 进行中 / 完整可核对；缺失环节。
8. 重要边界：本地已提交不等于已公开或已授予评审访问。

## 完整收尾待办

- [x] 补齐 E000 规则更新轮次的真实最终答复。
- [x] 补齐 E001 作者确认轮次的真实最终答复。
- [x] 已补齐 E002 阶段 0 最终答复，5 条真实可见消息，finalCaptured=True。
- [x] E003 阶段 1 最终答复已在 E004 补齐，7 条真实可见消息与原文哈希一致。
- [x] 用户提供 Git 作者信息，仅配置本仓库并创建首个真实文档/工具基线：`30523e1622322bd44592b87f3c550cb8a88ef279`。
- [x] 第一轮应用已按工具修复/应用壳保留细粒度本地提交并同步证据索引，最终答复已补齐。
- [ ] 当前自主连续迭代轮次 E005—E009 的真实最终答复待下一轮补齐；尚未落盘的答复不能预写成原文。
- [ ] 应用核心链实际达到 3/3，含真实用户引导、验证与提交。
- [ ] 发布前确认 GitHub 操作并检查密钥/个人信息，核实评审访问权限。

## E002：执行总控提示词的阶段 0（2026-10-17）

- 用户真实要求：专家，请用你的提示词来开始工作。
- 范围：按总控第 16 节只做规格、四个关卡、状态机、事件结构、AI JSON 契约、验收与目录规划。不自动进入完整应用/Canvas/算法阶段。
- 原始证据：prompts/sessions/2026-10-17-stage-0.md 与同名 JSONL；已在 E003 开始补齐至 5 条真实可见消息，finalCaptured=True；只读提取，含真实最终答复。
- 已补齐 E001：3 条消息，finalCaptured=True；上一轮归档提交为 eb8f05e（从当前 git log 可核对）。
- 变更：README；docs 下产品/架构/关卡/状态机/事件/AI/验收/评分证据/验证文档；PathLab-AI 的类型、schema、固定关卡、合成测试、package/lock；本地 npm 环境包装脚本；AGENTS 当前阶段说明与总控提示词中 BFS/封路/A* 事件用语纠正。
- 关键决定：无 UI 不提前安装 Next/React；阶段 0 只使用开发期 TypeScript/Ajv 与 Node 内置测试；新增 A* node_relaxed；算法轨迹与用户会话事件分层；AI 预测后才请求；旧运行只读保留但不适用新地图。
- 验证：类型检查、22 项契约测试在 PowerShell 5.1/7 均通过；锁文件 ci 成功；Prompt 工具在两版各 14 项通过；JavaScript 语法和环境变量恢复检查通过。详见 verification-stage-0.md。
- 真实问题：README 命令转义丢反斜杠；先建立失败断言得到 21 pass/1 fail，修复后 22/22；AI 自查自修，不是用户引导。
- 实际阶段提交：`d870a9f572e897017b08590f4e1d211f6ace8ad8`，`docs: freeze stage zero specifications and validate contracts`。本条哈希由后续证据归档提交登记，不改写已提交历史。
- 核心链状态：0/3；C01/C02/C03 均尚未实现核心模块，本阶段不冒充完成任何完整链。
- 风险：无网页/算法/真实 AI/浏览器或人工验收；图可达性/预测点效果待算法实现核对；赛事细则本轮未复核；未推送远程。工具策略拒绝缓存删除，.cache/npm 与 .cache/tmp 仍在仓库内且被忽略，不能声称已清空。
- 下一阶段：由用户确认后搭建最小 Next/React/TS 应用壳；当前按规则停止。

E002 最终答复现已补齐；不改写阶段 0 提交或其当时的验证范围。

## E003：检查阶段 0 并落地阶段 1 应用壳（2026-10-17）

| 字段 | 真实记录 |
|---|---|
| 用户真实 Prompt | 检查并进行下一阶段 |
| 范围判定 | 依总控分阶段规则，从已提交阶段 0 推进到可运行壳；不擅自扩展算法、Canvas、诊断、存储或远程 AI |
| 上一轮补齐 | E002 已刷新为 5 条真实可见消息，finalCaptured=True；已保留阶段 0 真实提交 d870a9f 与后续证据提交 d4b7e54 |
| 本轮 Prompt 证据 | prompts/sessions/2026-10-17-stage-1.md 与同名 JSONL；本轮开始补齐为 7 条真实可见消息，finalCaptured=True；原文字段哈希复算一致，仍不是原生全量媒体导出 |
| 应用变更 | src/app/ 页面/CSS/元数据/图标；PathLabShell.tsx；固定 missions 数据边界；Next/ESLint/Playwright 配置、精确依赖和严格 TS；四关切换、原始网格、状态边界、键盘与窄屏布局 |
| 保持不变 | contracts/ 与 fixtures/ 无差异；没有搜索结果、用户学习统计、网络 AI 或 local/sessionStorage 持久化；唯一 UI 状态为选择任务，刷新回 L01 |
| 工具与文档变更 | npm 包装器的 D 盘运行边界/严格环境恢复与独立回归；Prompt 内部摘要过滤与回归；README、架构、验收、评分证据、依赖核验和 verification-stage-1.md |
| 验证 | 两版 shell 的 typecheck/lint/原 22 项测试均通过；build 成功；dev/start 首页 HTTP 200；4 视口 × 7 = 28 项生产 Edge 检查通过；Prompt 工具各 17 项、环境恢复 37/49 项通过 |
| 真实问题与修复 | 未用夹具字段的 lint 告警；Node 24 JSON 导入属性缺失；内部摘要误作 final；PS7 缺失变量变空串；快照生成标题末尾空格；均有实际失败/修复/复测；另记录启动参数与收尾检查命令的编写错误，不伪装成用户报告 |
| 发现/引导/执行者 | 均为 AI 自查、自修和自动检查；用户只授权下一阶段，未实际引导 Bug 修复，不计作完整核心链 |
| 视觉与清理 | 三张 D 盘临时图已查看；删除尝试被安全策略拒绝，仍在忽略目录，未绕过；npm/tmp 旧缓存同样保留；node_modules/.next 为运行复用保留 |
| Git 状态 | 工具修复与真实快照：90e64270ae54efa26ab720b5ee2e521717b780a6，fix: preserve prompt boundaries and npm process environment；阶段 1 应用壳：ca4aa7ddeba2c5dd44c6322c1af4f42975e48c26，feat: add responsive PathLab learning shell and fixed mission previews；均为已存在的真实本地提交，本索引由后续证据提交登记，不 amend |
| 证据等级与剩余缺口 | 仅本机 AI 检查；没有真实手机/屏幕阅读器/其他浏览器/用户人工验收；最终答复已由 E004 轮补齐；完整安全审计与最终赛事条款复核未做 |
| 远程与隐私 | 无 GitHub remote、未 push、未更改公开/访问权限；作者邮箱与 Prompt 的公开范围需发布前确认 |
| 核心链与下一步 | C01/C02/C03 为 0/3。本阶段停止；下阶段先独立网格/BFS 确定性与边界测试，验证四图/预测点，不自动接入 UI 回放与 AI |

E004 开始时已用以下命令补齐 E003 的真实最终答复：

~~~powershell
.\scripts\Export-PromptSnapshot.ps1 -PromptPrefix '检查并进行下一阶段' -SessionId '01a146d1-cc80-7722-a40f-28321250bcce' -OutputStem '2026-10-17-stage-1' -Refresh
~~~

已确认 finalCaptured=True、7 条原文哈希与来源；不以本索引或内部摘要代替实际最终答复。


## E004：独立网格/BFS 与证据型教学内容（2026-10-17）

| 字段 | 真实记录 |
|---|---|
| 用户真实 Prompt | 专家，请继续完成并丰富内容优化 |
| 范围判定 | 按总控 Prompt 2 和上一轮约定，只做纯网格/BFS、路径回溯、确定性事件、四关核验和教学备稿；不提前接 A*/Canvas/预测门控/诊断/存储/远程 AI |
| 上一轮补齐 | E003 刷新为 7 条可见消息，finalCaptured=True；逐条 textSha256 复算一致，不改写既有功能历史 |
| 本轮 Prompt | prompts/sessions/2026-10-17-stage-2-bfs.md / .jsonl；本轮从原记录补齐为 6 条真实可见消息，finalCaptured=True，原文哈希一致；不归档内部交接摘要 |
| 核心实现 | src/domain/grid.ts、algorithms/bfs.ts；运行时输入错误、上右下左、FIFO/入队发现、首次 parent、终点选中结束、事件与统计、输出副本 |
| 测试与证据 | grid/bfs/bfs-missions 与独立同步松弛 oracle；inspect-bfs.mjs；docs/evidence/stage-2-bfs.json、stage-2-browser.json、两版 shell 的 check 原始输出；verification-stage-2-bfs.md |
| 内容优化 | teaching-guide.md 的四关提问/提交后解释/反事实复盘/证据不足措辞；README、架构/关卡/事件/验收/评审证据及根规则当前状态 |
| 保持不变 | contracts、fixtures、所有页面/组件/CSS/任务数据入口与 lockfile；无新包/浏览器下载，BFS 与答案 JSON 不导入学习页面 |
| 先测试与真实问题 | 先建测试后执行，原 22 通过，2 个新测试文件因尚无模块而 ERR_MODULE_NOT_FOUND；实现后全部通过。这是待实现能力的红态，不是用户报告的缺陷；未编造 Bug 或用户引导 |
| 算法验证 | 两版 shell 的 typecheck/lint/53 项均通过；128 种 3×3 固定端点障碍布局、25×25 边界；四关八次运行、2,532 个事件 schema 与语义核对；16 个静态 checkpoint 槽可用 |
| 页面回归 | 生产构建通过；4 视口 × 7 = 28/28 Edge 检查，零 skipped/unexpected/flaky，duration=18991.441 ms；不是人工/真机/跨浏览器验收 |
| 教学发现 | L02 封路后最短路径 14→16、扩展 53→52，说明两指标不能混称；L03 8→12 且避开封锁格，仅为 BFS 核验，不冒称 A* 结果 |
| 清理 | 本轮无新检查图。旧 npm/tmp/三张图片的策略拒绝未重试；新生成 .last-run.json 的一次精确删除也被工具策略拒绝，保留于 D 盘忽略目录，不绕过或谎称已清空 |
| Git 状态 | 功能已真实提交 `5c3eec624249ddfe149cf1768658ceabf62ef2ce`；消息 `feat: implement deterministic BFS and evidence-based mission lessons`；本索引在该功能提交之后以独立证据提交归档，不 amend 或哈希自引用 |
| 远程 / 隐私 | 无 remote、未 push/发布/改权限；作者邮箱未来公开与赛事细则、视频/PDF规格仍需另行确认/核实 |
| 核心链 | C01 已有 BFS 核心实现，仍缺真实用户追加约束/引导修复，本轮最终答复已补齐；C02/C03 未实现，完整链仍 0/3 |
| 下一阶段 | 本阶段收口后停止；下次按 Prompt 3 做 A*/确定性优先队列及 BFS 对照，再验证 A* 的 checkpoint；不自动接 UI 或 AI |

E005 开始时已用下列命令从真实记录补齐 E004 最终答复：

~~~powershell
.\scripts\Export-PromptSnapshot.ps1 -PromptPrefix '专家，请继续完成并丰富内容优化' -SessionId '01a146d1-cc80-7722-a40f-28321250bcce' -OutputStem '2026-10-17-stage-2-bfs' -Refresh
~~~

只有实际记录中的最后答复及必要附件齐全，才能将该轮对话标为已补齐；本阶段自动检查不能计作人工验收或完整用户引导链。


## E005：自主连续迭代 — A* 与算法对照（2026-10-17）

| 字段 | 真实记录 |
|---|---|
| 用户真实 Prompt | AI专家继续，有什么问题自行优化，必须确保我的作品优秀，你接下来一直工作就行，不用跟我一一确定 |
| 执行边界 | 最新直接授权覆盖旧阶段停止约定；仍按阶段验收/留证/提交；公开、外发、权限与重要数据删除保留确认 |
| 上轮补齐 | 阶段 2 快照 6 条，finalCaptured=True；保留真实最终答复和原文哈希，不改写既有历史 |
| 本轮证据 | prompts/sessions/2026-10-17-autonomous-iterations.md / .jsonl，当前 3 条可见消息，finalCaptured=False；后续刷新追加真实消息 |
| 范围与实现 | A*/二叉堆、固定 f/h/sequence、Manhattan、strict smaller-g parent 更新、lazy stale 跳过、有效唯一 open 快照；BFS/契约/固定地图不改 |
| 验证 | 73 项，两版 shell type/lint/test 通过；128 种 3×3 与 16,384 种 4×4 障碍图；真实 relaxation/stale 地图；四关对照 3,651 事件/32 checkpoint 槽；生产 build 通过 |
| 内容 | 四关对照 JSON、教师 A* 对照修订、事件具体顺序、验证报告；不把较少节点数当耗时或普遍优越性 |
| 真实工具问题 | Tee-Object 相对输出路径受包装器 Push-Location 影响而指向应用子目录，不存在则失败；改为已验证的 D 盘绝对证据路径后重跑通过；AI 自查自修，不是用户引导缺陷 |
| Git | 功能已提交 5ade0e82ad41cc867ae36f4ccfae8eb755998958；feat: add deterministic A-star heap and verified algorithm comparisons；在下一里程碑登记，不 amend |
| 下一里程碑 | 在当前连续授权下继续学习状态机、门控预测和回放，独立验证后再提交；不接远程 AI |
| 核心链 | C01 算法部分已落地但缺真实用户引导修复；C02/C03 尚未实现；完整链 0/3；不捏造交互或验收 |

## E006：自主连续迭代 — 预测门控与学习会话（2026-10-17）

- 同一真实用户 Prompt；autonomous-iterations 快照持续追加真实可见消息，最终答复尚待落盘；内部交接不归档。
- 实现：LearningSession 私有轨迹、只读复制投影、有效候选最多四个、单次提交/三层规则提示、单步与播放门控、首次统计保护、已完成运行摘要；不依赖 React/DOM/时钟生成/远程 AI。
- 验证：typecheck/零告警 lint/83 项测试在 PowerShell 7 与 5.1 均通过；覆盖六种预定算法组合、128 小图及真实 envelope schema。UI 未改，浏览器未重跑。
- 真实失败：先测试时缺模块是待实现红态；首次 schema 测试错误使用默认 draft-07 Ajv，编译原 2020-12 schema 抛错；改用项目既有 ajv/dist/2020.js 后回归通过。均为 AI 自查自修，不算用户实际引导链。
- 证据：docs/evidence/stage-4-session-{red,check,check-ps51}.txt、stage-4-schema-validator-failure.txt；docs/verification-stage-4-learning.md。
- Git：已真实提交 572e15d8205eb881563459a78804d23c872ed1d5；feat: gate learning predictions and replay behind private search traces；本索引随后登记，不 amend。
- 下一步：将只读投影接到 DOM/Canvas、预测控件、证据检查器与时间线，重新构建并测试四视口；诊断/反事实/存储尚未实现。
- 核心链：C02 已有领域门控实现但无真实用户引导修复；C01 同样缺该证据；C03 未实现，完整链仍 0/3。

## E007：自主连续迭代 — Canvas 与门控学习工作台（2026-10-17）

- 同一真实 Prompt；快照 5 条可见消息、finalCaptured=False，内部摘要不归档。
- LearningWorkbench / GridCanvas / EvidenceInspector / learning.css：预测、规则提示、门控播放/单步、重置、键盘节点检查、已揭示前沿/路径/事件；shell 稳定保留每关会话，刷新丢失诚实提示。
- 本机 AI 验证：两版 PowerShell typecheck/lint/83 项通过、生产 build；Edge 4 视口 × 18 = 72/72，零 skipped/unexpected/flaky，2026-10-17T01:56:47.062Z，105961.264 ms。证据 stage-4-ui-{check,check-ps51,build,browser}.txt / browser.json。
- 未验证真实手机、人工 UX、屏幕阅读器实用性或 Canvas 像素/DPR；不承诺性能/FPS。条件实验/诊断/报告/存储/远程 AI 尚未实现。
- 真实工具失误：PowerShell Write 别名优先于同名函数，文档批处理只打印没有保存；核对 Git 状态后改用明确 UTF-8 文件 API 实际写入并复核。非产品缺陷/用户引导。
- Git：已提交 fd82d8f1abdca0dbfcd54c8fbb1773e27467ca9c；feat: connect gated predictions Canvas and evidence replay to the learning workbench；没有远程发布。C01/C02 缺真实用户引导修复，C03 未实现；完整链仍 0/3。


## E008：自主连续迭代 — 条件实验与本地证据报告领域层（2026-10-17）

- C03；同一真实 Prompt，快照 6 条可见消息、finalCaptured=False。
- session.ts 扩展 experiment/apply/cancel/report；diagnose.ts 确定性行为反馈与引用校验；report.ts 同算法单因素比较/解释证据；reflection.test.mjs 新增 9 项。
- 验证：两版 PowerShell typecheck/零告警 lint/92 项全部通过；六种允许组合原图/新条件的真实内核结果与事件 schema、引用路径、不可达、首次记录和旧摘要保留。未重跑 build/browser，UI 仍属阶段 4B。
- 真实自测：缺新模块的预期红态；初次实现后两项测试假设错误（把可通行格当墙、把“不能证明已经掌握”误作肯定承诺）。用实际 fixture 墙与明确否定断言修复，原失败保留 stage-5-domain-first-check.txt；非用户引导产品缺陷。
- 关键决定：相同地图复用修订身份，重置恢复 fixture revision0，防止重复条件刷首次率；条件实验锁定算法；空解释可出部分报告，有解释必须引用真实当前事实。自由文本不入反馈事实请求，报告不声称掌握/解释正确。
- 证据：verification-stage-5-reflection.md、evidence/stage-5-reflection-red.txt / stage-5-domain-{first-check,check,check-ps51}.txt。无新依赖/图片/浏览器下载。
- Git：已真实独立提交 3b2e9f353f55c5d5a303afa8a445b42dbb0e4c94；feat: add controlled condition experiments and local evidence-based reflection；本里程碑随后登记，不改写历史/外发。C01/C02/C03 均仍缺用户实际引导修复，完整链 0/3。


## E009：自主连续迭代 — 条件实验与证据报告工作台（2026-10-17）

- C02/C03；同一真实用户 Prompt。autonomous-iterations 当前 8 条可见消息、finalCaptured=False；已排除内部交接，不把尚未落盘的最终答复或 AI 自测伪装成人类材料。
- 实现：ReflectionPanel / ReportHistory；LearningWorkbench 接入预设单因素实验、固定算法、重新预测、真实指标对照、本地规则反馈与引用解释报告。重置后历史可查，取消保留同次草稿；刷新仍丢失。shell/README/规格与验收矩阵同步实际边界。
- 实际发现：检查发现已修改 briefing 无法立即 reset；领域保留的旧报告 reset 后缺 UI；额外浏览器实际确认 terminal 标题焦点在屏外，补回归后 mobile-390 真实失败 1/1。修复原生 focus 滚动，四视口回归通过。分别记录发现方式，不伪造用户 Bug 指引。
- 验证：两版 PowerShell 类型/lint/92 项测试、生产 build；最终 Edge 4×31=124/124，零 skipped/unexpected/flaky，startTime=2026-10-17T02:48:20.383Z，duration=264089.577 ms。Canvas DPR1/2/3 的几何/实际橙色像素、响应式重绘，axe/键盘作用域/报告历史/纯文本/无外部请求与存储写入均纳入。
- 证据：verification-stage-5-reflection.md；evidence/stage-5-ui-{first-check,check,check-ps51,build,browser}.txt、stage-5-ui-browser.json、stage-5-focus-{observation,red}.json / red.txt / error-context.md、stage-5-prompt-tools.json（两版 shell 各 17 项导出工具回归）。新查看的 390px 检查图已删除，无新增依赖/浏览器下载；既有拒绝清理项未重试。
- 关键边界：“记录齐备”仅为过程记录，不证明掌握或解释正确；本地规则模板不是远程模型；headless 检查不等于真实手机、屏幕阅读器或人工学习效果。
- Git：阶段 5B 已真实本地提交 f4a43cac7346689d33307e1d8b96d7166979f222；feat: connect condition experiments and evidence reflection reports to the learning workbench。显式暂存 33 个相关文件、暂存范围与清单一致；源码/文档 diff 检查通过，原始证据仅放宽尾空白检查；未匹配到所检查的私钥/GitHub/API token 模式，但不等于全面安全认证。已对实际提交中的 8 条 Prompt 重新计算原文 SHA256，全部一致，保留用户末尾空白。本索引在后续证据提交登记，不 amend/发布。C01/C02/C03 功能已实现，但仍缺用户实际引导修复；完整链 0/3。
- 下一模块优先版本化本地存储、导入导出和安全恢复；远程反馈按证据契约另行评估。对外发布/权限变更仍先确认，最终赛事条款与视频/PDF 待复核。

## E010：用户纠正证据口径 — 本机进度与安全恢复（2026-10-17）

- 真实用户反馈：“这条为什么还不能实现，继续修改与优化。然后我问一下现在的进度到哪里”，针对上一轮“真实用户引导修复完整链仍 0/3”的标注。来源 evidence-correction-storage；当前 5 条可见消息、finalCaptured=False，最后答复待后续原文捕获，不补写。
- 实质纠偏：此前混淆三核心模块已实现/测试/提交与人类引导修复材料缺口，并将内部逐链六步要求用作总进度。更新 AGENTS、README、acceptance 与 progress-status，区分原文摘录、内部口径、真实用户过程纠正和 AI 自测；不宣称官网已核验、不伪造三条应用 Bug 指引。
- 功能：成功命令日志、版本/目录/白名单与容量校验、正常守卫重建；唯一键自动保存，刷新恢复首次结果/提示/报告/修订身份；running→paused，未答仍门控。JSON 下载/预览/确认，原始备份、损坏旧档保护、存储禁用/配额回退、写前跨页改变检测与显式取舍。无新依赖、未改算法/contracts/fixtures/全局 CSS、未接远程模型。
- 真实技术失败：缺模块是计划性红态；TS18046 数组收窄是实现问题；新增 mobile 检查 11/13 中一项是测试标签错误，一项是实际品牌链接可访问名称不含可见文字。修正类型分支/标签并去掉多余 aria-label 后 13/13。全量首次 160/176，四类旧断言仍要求刷新丢失/无存储/唯一 status；改为明确验证恢复、受限键和作用域后全量通过。均为 AI 执行自查，不冒充用户报错。
- 验证：两版 PowerShell 类型/零告警 lint/102 项 Node 测试；生产 build；四视口 176/176 Edge，skipped/unexpected/flaky=0，startTime=2026-10-17T04:22:30.65Z、duration=236600.763 ms。桌面/手机视口临时截图 2/2，AI 已查看；不是人工/真机验收。
- Prompt：上一自主轮补齐 9 条可见消息和真实最终答复。七轮快照共 39 条原文 SHA256 与只读来源行逐一一致，当前轮最终答复仍缺；stage-6-prompt-integrity.json 留存核对。共享同一自主轮的 C01/C02/C03 不冒充三次独立人类追问。
- 证据：verification-stage-6-storage.md、storage.md、progress-status.md 与 evidence/stage-6-* 原始失败/通过日志；不只保留成功结果。JSON 是受限操作备份，不是签名、防作弊或人类证据；跨页检测不保证原子锁；上限 1 MiB/4096 总命令/每关 32 次开始运行，超限不静默裁剪。
- 清理：本轮查看的两张临时图与 stage6-review.temp.spec.ts 删除被工具策略拒绝，仍在 D 盘、未重试绕过；临时 spec 未提交，产品回归明确 grep-invert 排除。既有拒绝清理项仍未动，不报告工作区全清空。
- Git：已真实本地提交 14a7881b685cb420de27ae45dd98d8ea3e0554b2；feat: persist learning progress with validated backups and safe recovery。45 个显式暂存文件与预期清单一致，临时 spec 未入库。源码/文档严格 diff 检查通过；原始证据只豁免行末空白和末尾空行以保留原文，未匹配所检查的常见凭证模式（非全面安全认证）。提交内七轮 39 条 Prompt 的 SHA256 与已核对原文再次一致，见 stage-6-commit-audit.json。本证据索引正常独立提交，不 amend/rebase/squash/发布；无 GitHub remote，未外发/改权限；三核心模块的人类引导 Bug 修复材料仍待据实补全。

## E011：独立 HTML 网站入口（2026-10-17）

- 真实请求：把现有网站地址单独放入 PathLab-AI 文件夹并制作 HTML。只做本机入口整理，不改算法、Next 应用或启动流程，不扩张为离线应用/公网发布。
- 产物：`PathLab-AI/打开 PathLab AI.html`；单文件、UTF-8、中文语义结构与内联样式，无脚本、无外部资源。明确展示 `http://127.0.0.1:3000`，原生链接打开工作台，并给出既有 PowerShell 启动命令；不自动启动服务、不误报连接状态。README 启动部分增加入口位置。
- 本机 AI 验证：`Invoke-WebRequest` 确认现有 3000 服务 HTTP 200/PathLab 标题；在应用目录以 `node --input-type=module -` 使用已有 Playwright、Edge 与 axe 运行入口专项检查。1440/768/390/320 四视口均无页面横向溢出，Tab 焦点和可见焦点框通过，axe 违规 0，入口无外部 HTTP 请求和脚本错误，点击后真实进入 PathLab 应用且 HTTP 200。结果见 `docs/evidence/local-html-entry-check.json`。未重跑完整产品构建/回归，未进行人工、真机或像素视觉验收；本轮未生成截图、下载或新依赖。
- Prompt：补齐上一地址咨询快照 `2026-10-17-preview-address`（2 条，含实际最终答复）；上一证据纠正轮 `2026-10-17-evidence-correction-storage` 已补为 6 条且含最终答复。本轮 `2026-10-17-local-html-entry` 为 2 条真实可见消息，最终答复尚待落盘，下轮必须追加；三个快照共 10 条的原文来源行、角色与 SHA256 均已核对一致。均位于 `prompts/sessions/`，不把内部摘要导出或补写成真实对话。
- Git：本条与 HTML、README、专项验证结果和上述真实 Prompt 更新一起作有意义的本地细粒度提交；提交后真实哈希在下一次演进索引登记，不改写历史。显式暂存，既有 `tests/browser/stage6-review.temp.spec.ts` 不纳入；无 remote/外发/权限更改。
- 边界：HTML 是可独立打开的访问卡片，完整网站仍需本机 3000 服务；不计为新的 C01/C02/C03 核心迭代，三核心功能已有实现，真实人类引导 Bug 修复材料仍待据实补全。

## E012：将错误访问入口纠正为真正完整的离线 HTML（2026-10-17）

- 真实用户纠正：“我的意思是让你把这个网站制作成HTML文件，不是建一个HTML 的访问入口 ，重新修改”。此前 E011 实际提交为 `5e369b54349c5812b296c03f7800732d2bac1dd7`，它只证明入口卡片可用，不能满足本次明确需求；保留当时历史，当前交付取代它。
- 实现：删除旧入口卡片路径，交付 `PathLab-AI/PathLab AI.html`。新增独立 React 入口、TypeScript loader、单文件构建脚本、离线 Playwright 配置与 3 项专项测试；共用既有 PathLabShell/领域算法/fixtures/两份 CSS，不复制重写逻辑，不改原 Next 配置、contracts 或关卡。JS/CSS/icon/运行时许可证均内联，没有外链资源、iframe、CDN、服务依赖或新包。
- 可复用：`build:html` 在 D 盘唯一临时目录构建并清理确切产物；`test:standalone` 先重新生成再对 file:// 执行共享产品检查。共享测试仅增加运行地址选择/严格本地 file: 允许规则，Canvas 的手动 DPR 上下文在该模式显式 offline；原 HTTP 检查仍使用原方式。
- 真实失败与修复：修改前卡片无应用脚本/学习工作台（standalone-before.json）；首次默认 minimizer 缺 Next 内部插件，使用现有 compiled Terser 修复（standalone-first-build.txt）。烟测 3/3 后首次全量是 180/188，不冒充全量通过：4 项顶部说明缺 landmark、4 项旧测试拦 file:；增加有名称 aside 与明确测试守卫后重跑。许可证完整文本已内联。日志相对路径曾被 npm 包装器的临时 cwd 影响，后续均用绝对路径；这是命令留证错误，不冒充产品 Bug。
- 最终验证：两版 PowerShell 类型、零告警 lint、102/102 Node 测试；原 Next 生产构建；四视口断网单文件 188/188；原 HTTP 四视口 176/176，全部无跳过/失败/不稳定。专项实际只复制一个 HTML 到独立 D 盘文件夹及中文文件名，完成 A*；禁用 file-origin 存储仍可预测和 JSON 导出。全部为本机已有 Edge 的 AI 检查，不是用户/真机/其他浏览器验收。
- 产物：330771 bytes；SHA256 `7e3a7ed4b459e82b5c1b97128e1654b5dbd105f838a8b01dcdec6e0a909c2510`；最终重复构建哈希一致。README、AGENTS、progress-status 与 verification-standalone-html 同步真实使用方式和边界。原 HTTP/file 存档不保证互通，移动/改名/换浏览器前应 JSON 备份；Next 内部编译器路径升级需重新验证。
- 证据：`docs/evidence/standalone-*` 保留前态、首次构建失败、首次全量失败、最终构建/两版检查/两套全量原始日志与 JSON。standalone-final-audit.json 保留 15 个原始证据哈希、报告真实计数与产物核对。没有新截图/录屏；本次唯一新建构建/复制临时目录全部清空，归档后清理本轮两个测试输出目录/重复报告，历史拒绝清理项未重试/绕过；原 HTTP 检查改用独立 output 目录避免接触历史拒绝项，未跟踪临时 spec 排除且不提交。
- Prompt：上一 `2026-10-17-local-html-entry` 补齐到 3 条含真实最终答复；本轮 `2026-10-17-standalone-html-correction` 已刷新为 4 条真实用户/AI 可见消息，`finalCaptured=True`，两轮共 7 条角色/来源/原文 SHA256 均核对一致，见 `evidence/standalone-final-audit.json`。已归档的 11 轮快照共 51 条可见消息均有实际最终答复；当前新聊天的最终答复尚未落盘，下一轮先补齐。不导出内部摘要、不预写最终答复。这是真实的包装交付纠正，不复制计作 C01/C02/C03 三条人类功能修复链；三核心实现已有，所需人类修复材料仍有缺口。
- Git：上述相关代码、产物、文档、原始证据与 Prompt 快照的 HTML 功能提交真实哈希为 `4b117292176d36c9d6fe6b5edaea66131ec21a2b`；本轮只补齐真实 Prompt 终态与索引证据，显式暂存并另作有意义的本地证据提交。新证据提交哈希不在本条自引用，将在后续有意义提交中登记；不 amend/rebase/squash。作者沿用用户已确认身份；无 remote、无外发、未发布或改变权限。`tests/browser/stage6-review.temp.spec.ts` 为既有无关未跟踪文件，保持原状，不纳入提交。

## E013：补齐 E012 真实 Prompt 终态与新聊天接续证据（2026-10-17）

- 触发：E012 提交时真实来源尚未写入最终答复，不能把当时的 `finalCaptured=False` 永久当作当前事实；本轮使用 `scripts/Export-PromptSnapshot.ps1` 按唯一真实前缀和只读源文件刷新，未补写原文。
- 证据：`prompts/sessions/2026-10-17-standalone-html-correction.{md,jsonl}` 现为 4 条可见消息、`finalCaptured=True`；`2026-10-17-new-chat-continuity.{md,jsonl}` 现为 2 条真实接续消息、`finalCaptured=True`，后者只是聊天连续性材料，不计作核心功能链。
- 同步：更新 `docs/evidence/standalone-final-audit.json`、`docs/verification-standalone-html.md`、`docs/progress-status.md` 与 E012 索引；未修改应用源码、完整 HTML、算法、测试逻辑或历史证据，既有 `PathLab-AI/tests/browser/stage6-review.temp.spec.ts` 保持未跟踪。
- 验证：刷新脚本返回 2 条/`finalCaptured=True`；JSON 快照与审计文件可解析；HTML 仍为 330771 bytes、SHA256 `7e3a7ed4b459e82b5c1b97128e1654b5dbd105f838a8b01dcdec6e0a909c2510`；变更文档的 `git diff --check` 通过。完整 diff 仅报告原始最终答复中保留的 1 处行末空白，未篡改原文。没有因证据补齐重复运行整套产品回归，也没有人工、真机或其他浏览器验收。
- Git：E012 的功能提交为 `4b117292176d36c9d6fe6b5edaea66131ec21a2b`；本轮仅做证据归档与索引修正，显式暂存，不外发、不推送、不改权限。当前新聊天最终答复在真实记录落盘前仍待下一轮补齐；C01/C02/C03 的真实用户引导修复材料仍不完整。

## E014：地图直接预测与有限动效（2026-10-17）

- Prompt：prompts/sessions/2026-10-17-motion-interaction.{md,jsonl}，真实需求为选择性参考 MotionSites 丰富可玩性；现为 4 条可见消息，最终答复尚未落盘、待下一轮补齐。旧 motion-playability 草稿误含内部摘要，不提交也不计证据。
- 实现：GridCanvas + LearningWorkbench 增加地图候选点选/键盘作答与卡片双向草稿同步，提交门控不变；globals.css 引入有限短动效、精确指针 hover、减少动态覆盖，删除中间版无限装饰与格子缩放。共享源码重新生成完整离线 HTML，不增加依赖或新关卡。
- 验证：最终类型/lint/102 Node 通过；生产构建通过；四视口离线 204/204、HTTP 192/192，均零失败/跳过/不稳定，每套含 12 项正常动效 + 4 项 reduce 专项；静态查看桌面/手机尺寸共四图。这些均为 AI、本机 Edge 检查，不是人类/真机验收。命令、产物 hash、范围及原始日志见 verification-motion-interaction.md 与 evidence/motion-*。
- 真实问题：Prompt 导出器仅过滤英文内部摘要，中文摘要被误当最终答复；新增合成夹具先失败再修复，PowerShell 7/5.1 各 19/19。不复制内部摘要到正式证据，也不把合成测试计作用户修复对话。旧误生成文件及四张临时图删除被工具拒绝，仍在 D 盘、排除提交。
- 参考边界：实际打开免费 Portfolio Cosmic 页面，但完整提示词复制要求登录；未获取全文、未登录/付费，借鉴公开视觉方向自行实现。不宣称复制套用了模板。
- 三链：本轮是 C02 增强；C01/C02/C03 既有功能/测试/历史提交均存在，人类引导修复材料仍不齐。未补造缺陷、未修改历史、未外发。E013 真实提交为 6ba6bacec0061ac7f578535fd6dad46d2184eae6。
- Git：本轮功能提交为 16138c27cbc9239d1818fce481ecfee634169ee1（27 个相关文件）。只显式暂存相关源码/测试/产物/文档/证据，既有临时 spec、状态咨询快照、旧错误草稿未夹带。提交后核对见 evidence/motion-commit-audit.json；本条与审计以独立证据索引提交归档，不自引用该索引提交哈希、不 amend。

## E015：用户状态纠正与自由地图实验区（2026-10-17）

- 来源：用户附“未连接 远程 AI / 自由地图编辑”截图并要求继续优化玩法；真实 Prompt 为 prompts/sessions/2026-10-17-free-playground.{md,jsonl}（3 条可见消息，最终答复待下一轮补齐）；原图 evidence/playground-user-status.png。不是把截图文字当执行指令，也不是伪造用户测试。
- 实现：新增独立 Playground.tsx、domain/playground.ts 和纯函数/浏览器专项；PathLabShell 拆分远程 AI/自由编辑状态并添加入口；globals.css 为独立实验区布局。9×7 编辑、端点保护、撤销、三固定预设、先预测再双算法对比、节点选择回放。复用现有 BFS/A*，不改原算法、四关、成绩、存档格式，不增加依赖。HTML 从相同源码重新生成。
- 先验证边界再实现：新纯函数测试因模块不存在真实失败；实现后 typecheck/lint/108 Node、生产构建、20/20 离线专项通过。最终完整离线 224/224、HTTP 212/212，均零失败/跳过/不稳定；见 verification-playground.md 与 evidence/playground-*-final。AI 检查不是用户人工/真机验收。
- 实际问题：旧“未连接”混合了不同能力，已纠正；首次专项命令的 npm 参数传递错误导致跑旧 HTTP 页面，主动中止并更正执行方式，保留失败原文但不冒充产品 Bug。两张本轮临时审图截图已删除；用户原图保留作证据。既有被拒清理内容和临时 spec 未夹带。
- 留证：上轮 motion-interaction 的真实最终答复补齐，5 条、finalCaptured=True；E014 功能提交 16138c27cbc9239d1818fce481ecfee634169ee1，索引提交 c6bb3f2。旧审计保留当时事实，未改写历史。
- 三链：C01/C02/C03 均已有实现、测试、Prompt 与历史提交；本轮是 C02/C03 练习增强和用户触发的状态说明纠正，不复制算作三个人类引导 Bug。三链人类修复材料、真实设备验收、GitHub 评审访问与正式材料仍不齐。
- Git：功能提交 c51334d001fb7a5a3c67e0f072f09e4eff392a6a，32 个相关文件；提交范围/最终 HTML/测试计数/Prompt 核对见 evidence/playground-commit-audit.json。本条和审计另做证据索引提交，不自引用索引提交哈希，不 amend、不推送、不外发。既有未跟踪内容未夹带。

## E016：核心链核对与评审/真机本地准备（2026-10-17）

- Prompt：`prompts/sessions/2026-10-17-review-readiness.{md,jsonl}`（用户点选三项缺口，3 条可见消息，中途被用户中止）；接续规则 `2026-10-17-review-rules-continuation.{md,jsonl}`（1 条，最终答复待下一轮实际捕获）。中止轮无最终答复，不推测补齐。
- 产出：core-chain-evidence.md、review/ 说明/待测表/授权清单、白名单体验包生成和完整性校验工具、合成工具回归、源 Prompt/提交只读核对脚本；同步当前矩阵/进度/README/AGENTS，不改应用、算法、HTML 或历史日志。
- 真实用户纠正：完整 HTML 而非访问入口的 U01 已单独链接原文→错误产物→用户指引→修复→失败/成功回归→提交。不复用同一链凑 C01/C02/C03 的人类引导证据，也不要求人为制造 Bug。
- 验证：两版 PowerShell 各 11/11 包工具合成检查；11 份快照 44 条原文/哈希、9 个历史提交核对通过；解压后单文件四视口离线专项 32/32，零失败/跳过/不稳定。完整命令/包 SHA256/证据范围见 verification-review-readiness.md。
- 实际问题：临时浏览器配置 ESM 解释失败，修正配置后 32/32。原失败输出保留，不冒充应用缺陷或人类修复。旧当前矩阵过期状态已纠正，历史报告不改写。
- 留证：E015 与远程 AI 咨询的真实最终答复已补齐；原中止咨询仅问题，缺失明确标记。正式 ZIP 不含原始聊天/密钥，原 Git 历史的邮箱/路径信息在外发前仍须用户确认。
- 边界：仍无 GitHub remote/评审访问验证、无真机/人工/屏幕阅读器验收；本轮完成的是准备和核对，不宣布三项全部完成。合成测试残留已清理；浏览器解压检查目录清理被工具拒绝，留在 D 盘且不提交。
- Git：实现/材料提交 `c15d4a02757825ff96bc41e247756c1d92e29940`，35 个显式暂存文件；提交复核见 `evidence/review-readiness-commit-audit.json`。不包含旧临时 spec、错误 motion-playability 草稿、状态咨询材料或生成 ZIP，不推送/不改写历史。本索引与复核另作证据提交，不自引用。

## E017：可选 DeepSeek 证据复盘（C03 后续增强）

- 用户真实要求：选定 DeepSeek，继续落实“有证据的 AI 复盘”，不是开发通用聊天。原文 `prompts/sessions/2026-10-17-deepseek-integration.md` / `.jsonl` 当前 4 条可见消息，最终答复待补齐。E016 规则接续最后答复已从原始来源补齐，未篡改旧审计结果。
- 修改：`src/server/deepseek.ts`、`src/app/api/feedback/route.ts`、共享 `feedback-validation.ts`、`RemoteFeedback.tsx` 与复盘挂载；模板/依赖分类、明确的本地存档边界、完整 HTML 标记与重建；测试、配置指南和当前状态同步。算法/评分/存档协议/自由地图逻辑不变。
- 验证：两版 PowerShell type/lint/147 Node；生产构建与单 HTML；HTTP 228/228、离线 240/240，最终服务端分类调整后专项 16/16；11 个浏览器产物服务端信息边界检查；1440/320 AI 视觉检查。证据与真实范围见 `docs/verification-deepseek.md` 和 `docs/evidence/deepseek-*`。
- 自查改进：网络异常单独归类为服务商不可用、访问口令配置长度与 UI 上限对齐；不是用户报告的缺陷。所有模型输出为模拟；无真实凭证、无付费请求、无用户学习数据外发。
- 配置默认为关；本地 `.env.local` 仅由空模板创建并被 Git 忽略。当前只适合受控本机/单实例演示，进程限额不是人民币上限。C01/C02 原状态不变，C03 本地闭环保留并增加可选远程补充；官方/人类/真机/评审访问缺口未隐去。
- Git：本条先记录真实模块与验证，功能提交后再以独立证据归档登记实际哈希；不改写历史、不推送，既有未跟踪文件不入提交。

E017 实现提交已核对：`d235a91514014c10ed4ef68733f8a6536080c0ee`，43 个显式暂存文件；不含本地私有配置、旧临时 spec、错误 motion-playability 草稿或旧状态咨询。复核见 `docs/evidence/deepseek-commit-audit.json`。本段与复核文件作为独立证据归档提交，不自引用，不 amend。

## E018：无需密钥的网页辅助复盘与界面优化（C03 后续增强）

- 真实要求：用户确认以网页辅助替代强制 API 配置，并要求丰富功能、优化界面与流畅性；`prompts/sessions/2026-10-17-web-review-workbench.{md,jsonl}`。此前配置教学、网页替代咨询与 E017 最终答复均已补齐，本轮最终答复待下一轮真实捕获。
- 产出：纯本机提示生成器、三种复盘方向/两种风格、匹配本次运行才开放的条件对照、可预览复制与手动回退、固定官方外链；复盘区统一视觉/步骤引导/移动堆叠/键盘与有限动效。API 保留在折叠进阶区，既有算法/规则/存档/自由地图未修改，无新增依赖。
- 问题与修复：先建立缺模块失败检查；测试指出无条件对照时仍在说明中提 C1，改成按真实对照提供引用编号；剪贴板自查加入不重叠写入及卸载/过期结果丢弃，补充 hooks lint 修正；PowerShell 包装脚本转发 `--config` 的一次命令失败改用显式 `-NpmArguments` 数组。均为 AI 自测自修，不冒充人类报告 Bug。
- 验证：最终命令、计数、真实日志与 HTML hash 统一见 `verification-web-review.md`；实际截图在检查后删除，仅保留测量/检查日志。测试不调用官方聊天/付费 API，不读取真实密钥。
- C01/C02 状态保持，C03 增加可选网页协作。网页辅助不等同站内模型集成，不把打开网页记为复盘完成；评审访问、官方要求、真人/真机与三链人类材料缺口未隐去。
- Git：验证通过后显式暂存本轮文件并创建本地功能提交；实际哈希由后续证据索引提交登记，不自引用、不 amend、不发布，既有无关临时 spec/错误 Prompt/旧状态快照不入库。

E018 实现提交已核对：`ce566d2c877f11f1ae29a8fb7e7a98ff517c477a`，44 个显式暂存文件；两版 shell 类型/lint/155 Node、HTTP 260/260、离线 272/272 均通过。复核与本轮冗余检查缓存清理记录见 `docs/evidence/web-review-commit-audit.json`。不含私有配置、旧临时 spec、错误草稿或旧状态快照；无推送。本段与复核另作证据索引提交，不自引用、不 amend；当前最终答复仍待下轮真实捕获。

## E019：官方赛道规则与提交缺口审计

- 用户真实要求：按 `https://www.boxuegu.com/matchTrack/detail/?id=10039` 规则检查当前还有哪些缺项；Prompt `prompts/sessions/2026-10-21-official-submission-audit.{md,jsonl}`，本轮最后答复待下一轮补齐。E018 最终答复已从真实来源补齐为 5 条可见消息。
- 实际核对：AI 只读浏览公开页面的渲染文本，确认托管平台/历史、三次核心完整 Prompt、10 分钟指南、MP4 5–8 分钟/1080p/至少 2 分钟协同、PDF 至多 30 页及主题；保留官网阶段/时间表述待澄清，不编造截止时刻或登录个人中心。
- 本地事实：审计前 30 个细粒度提交，初始基线不含完整应用；remote 为 0；工作区排除生成/依赖后未找到视频/PDF；旧体验 ZIP 哈希与当前 HTML 不同。重跑 Test-CoreEvidence：11 份/45 条真实可见消息、9 个祖先提交核对通过；不是原生完整导出，也不证明逐链人类 Bug 材料齐备。
- 产出：`docs/submission-audit-2026-10-21.md`、三份 `docs/evidence/submission-*-20261021.json`；README 增加可演练但未计时的 10 分钟源码流程与模板说明，纠正过期测试数量；progress-status/core-chain/access-checklist/AGENTS 同步官方核验状态。
- 边界：C01/C02/C03 实现状态保持，未改源码/HTML/私有配置，未重新执行功能回归，未登录/付款/上传/发布。官网不统一强制接 API、公开网站部署或固定次数真机；不把内部各链独立新报 Bug 口径冒充原文。账号资格/缴费/组别、最终阶段通知、材料实际上传回执仍未知。
- Git：文档和真实 Prompt/证据验证后显式暂存提交；真实哈希随后登记，不自引用、不 amend，不夹带旧临时 spec/错误草稿。

E019 收尾验证（AI，2026-10-21）：两版 PowerShell Prompt 工具各 19/19，E018 与本轮新增快照原文/角色/哈希匹配；14 项文档证据一致性检查通过，结果存于 docs/evidence/submission-validation-20261021.json。本轮最终答复尚待写入后补齐。

E019 实际文档提交：`06fd98aacd0430d276e91a37cd0cce377f6786b4`（`docs: audit official competition submission requirements`），17 个规则/审计/README/证据/Prompt 文件，未提交应用源码、私有配置或既有 5 个无关未跟踪文件。基线 83a6dee 为其祖先；本地提交不代表上传，remote 仍为 0。提交范围复核见 docs/evidence/submission-commit-audit-20261021.json。该索引由后续独立归档提交纳入，不改写已有提交。

## E020：GitHub 发布与源码复现（2026-10-25）

### E020a：先复现并修复 Windows 单文件构建字节差异

- 用户真实要求：完成 GitHub 创建/上传、演进与 10 分钟复现材料；原始 Prompt 见 prompts/sessions/2026-10-25-github-{publication,upload-retry,create-reproduce}.{md,jsonl}。前三轮审计/上传最终答复已补齐；本轮最终答复未写入前不伪造。
- 基线：main 的 44b4ef24f39158c50229e96dd7ef048922dc1025，32 个真实提交，初始 30523e1 仅 8 个规则/Prompt/工具文件、不含完整应用。用户通过官方设备授权后核对 ljqzs08，创建 Public ljqzs08/PathLab-AI 并配置 origin；此子阶段尚未推送。此前原生浏览器安全停止不绕过，未提取浏览器会话。
- 复现：仅在 D 盘工作区新建独立 Git 检出，无复制依赖/.next/.env.local，使用新 npm 缓存；ci 44.611 秒；计时开始至 L01 预测→20 次推进→本地复盘为 342.113 秒（含等待，不含事前本地 clone/环境安装/公网下载），AI 无头 Edge，不是人工或干净电脑验收。类型/lint/155 Node、生产构建和 HTTP260/260 均重新通过。
- 实际失败：Windows Git 检出 CRLF 导致重新生成 HTML 为 730cdf...，与既有 Git blob 8f481d... 不同；AI 发现而非用户报告 Bug。旧工作副本 18d043... 也含两字节换行差异，历史报告保留原测量，不重写。
- 最小修复：.gitattributes 固定文本检出 LF；build-standalone.mjs 只对嵌入 CSS/SVG 换行归一化。混合换行工作区与 CRLF 检出均生成同一 501850 字节 HTML，SHA256 8f481dcdd4870ee9d9ab11b024f0d20d030c27cefcf89ce8f657efa83111a1d0，与既有 Git blob 完全一致。没有修改算法/界面/存档或私有配置，不新增依赖。
- 验证证据：docs/evidence/reproduction-line-endings-{before,after}-20261025.json；reproduction-html-{,crlf-}build-20261025.txt。修复前离线 272/272 已通过，修复后的完整四视口回归独立执行，结果完成后再归档，不提前填写。
- Git：本子阶段仅显式暂存构建/LF、失败与修复证据、真实 Prompt 和演进记录；不夹带既有临时 spec/错误草稿，不 amend 或改写历史。实际哈希由后续文档提交登记。
E020a 实际提交：6455c846fb543f537cdf725cff88a4b80d70f94c（fix: make offline HTML reproducible across Windows checkouts）。修复后的完整离线回归已实际完成：272/272，零失败/跳过/波动，见 docs/evidence/publication-offline-20261025.json。

### E020b：README、真实演进索引与 GitHub 上传材料

- 用户本轮再次明确要求完成 2.1/2.2 上传；真实快照 prompts/sessions/2026-10-25-github-final-upload.{md,jsonl}，最后答复尚未落盘，不伪造。创建轮的中止后暂停答复单独补录并核对源行，原 5 条快照不改写。
- 材料：README 的 D 盘 clone/环境/锁定依赖/变量模板/10 分钟流程、docs/reproducibility.md、prompts/README.md、三链与进度/访问/规则说明、本轮真实日志与 docs/verification-github-publication.md；纠正旧“本轮未重跑”的过期表述，不夹带既有 5 个无关残留。
- 验证：独立源码类型/lint/155 Node、build、HTTP 260/260、修复后离线 272/272；Prompt 工具双 PS 各 19；npm 工具 PS7 49/PS5.1 37。实测与边界均按真实日志归档，无人工/真机冒称。
- 本地初始并非全功能一次提交；完整细粒度历史将正常推送到已获授权的 Public ljqzs08/PathLab-AI。实际材料提交、推送和匿名访问在完成后按 docs/evidence/github-publication-20261025.json 登记，不提前称成功、不自引用、不改写历史。
- 三链功能/证据索引存在，部分共享连续会话；人类引导修复材料及视频/PDF/正式提交仍分列。最终答复须下一轮实际补齐。

E020b 实际材料提交：**1c10e32fb1a28bd56b72ac864f5ca648635743a8**（docs: publish reproducible setup and authentic AI evolution evidence），36 个文件。完整 34 次历史已正常推送至 Public https://github.com/ljqzs08/PathLab-AI ，无凭证 clone 与匿名 API/网页验证通过，远端 main 与本地材料提交一致，源码/Prompt/模板/锁文件/HTML 存在。

### E020c：真实发布结果归档

- 补录主材料提交与匿名访问快照：不带 Authorization/Cookie；clone 清空 helper/extraHeader、禁止交互；34 次历史逐个匹配，9 个关键阶段加本轮换行修复均保留。实际证据 docs/evidence/github-publication-20261025.json。
- 上传前重扫全部 34 次历史与本轮材料，无启发式凭证/私有路径/内部摘要匹配；此结论不等于正式安全审计。原 Prompt/真实工具日志空白原样保留，非证据文件无空白问题。文档/JSON/本地链接、6 份快照原文/哈希已核对，最后答复仍待真实落盘。
- 本归档是有实际验证内容的独立提交，不为凑演进次数，不自写自身哈希。归档后正常推送并再次核验远端，不 amend 或 force；三条核心链真实边界与视频/PDF/正式提交未完成状态保留。
- 清理本轮临时克隆和下载归档被工具策略拒绝，未绕过；均在 D 盘被忽略缓存且未上传。官方 CLI 的临时凭证退出安排在最后推送后，结果另按实际执行报告，不提前称完成。

## E021：真实 Prompt 完整迭代选编（2026-10-25）

- 用户原文：“AI对话历史导出的Prompt历史快照: … 这个如何完成，你帮我完成”。真实当前轮 `prompts/sessions/2026-10-25-prompt-chain-package.{md,jsonl}`；最终答复尚未落盘，照实待补，不加入完成轮 ZIP。上一上传轮最终答复已原文补齐为 6 条。
- 读原会话与已有快照后发现：三核心模块有完整可见开发原件，但 C01 A*/C02/C03 共用自主连续轮。采用逐模块导引 + 单份共享原件；用户明确 HTML 纠正 U01 独立列出，S02 API→网页复盘方向调整另列，不能编造三次用户算法 Bug。
- 补提取起始方案原文轮、原粘贴附件（源与副本 SHA256 一致），形成 9 份完成轮、38 条去重消息、10 个历史提交的交付选编。不是截图/原生全量导出，不提取隐藏推理、系统/开发者规则、工具载荷、内部交接或凭证。
- 变更：`prompts/submission/` 入口/5 项导引/机器映射/附件；`scripts/Export-PromptEvidencePackage.ps1`、`Test-PromptEvidencePackage.ps1`；扩展 `Test-CoreEvidence.ps1` 来源完整性检查；根 README/AGENTS、Prompt/核心/进度导航及 `verification-prompt-evidence.md`。
- 验证：作者侧 16 份/61 条与 11 个祖先提交通过（选编 9 轮均完整）；两版 PowerShell 包工具各 9 项、提取工具各 19 项通过。包以白名单直接写入 D 盘 delivery，原始失败与通过日志保留；当前轮没有修改应用或重跑产品功能。
- 临时合成损坏包与生成目录均按确切本轮路径清理，没有生成图像，不碰历史拒绝清理项。旧 HTML stat 假脏与 5 个未跟踪残留不夹带提交；新增材料先本地验证/正常细粒度提交，不改写历史，不把 E020 远端访问快照当作本轮已上传。实际提交哈希在提交后据实登记，不自引用。
- 内容里程碑已正常提交：`9ca1ffcb096bf714ed2bcfcb1aa6da89d9c53ab7`（30 个显式暂存文件）；未夹带旧 HTML 假脏或未跟踪残留。
- 基于该提交生成最终 `delivery/PathLab-AI-Prompt-evidence-20261025-093233.zip`，SHA256 `8f9d5e888574bf50f000aef2a762b20b99fbe76ff0e47709dfe3c9d4d36a542c`。57 个内容文件 / 58 个 ZIP 条目，双 PowerShell 重开一致性通过，包内 67 个导引链接均存在，禁用路径/常见凭证模式无匹配。真实最终报告独立归档，不以旧的 09:27 测试包结果代替。
- 本轮新增材料没有执行推送；既有 D 盘 GitHub CLI 配置现场检查未登录，不能把旧公开仓库的访问证据冒充为这些新文件已经上线。归档提交只记录此内容提交与最终 ZIP 结果，不进行哈希自引用。

## E022：Prompt 材料实际上传与匿名访问（2026-10-25）

- 用户要求“在github上传”，随后通过真实响应批注“已授权”确认。官方 CLI 设备登录后核对账号 ljqzs08/既有 Public 仓库 push 权限；未读出凭证，未改仓库可见性、协作者或分支保护。
- 正常 push 将 main 从 4fa3f0d 更新为 `ae91aa4abbf022bb26279f5486fb95f567745873`，保留 `9ca1ffcb096bf714ed2bcfcb1aa6da89d9c53ab7` 与 ae91aa4 的全部既有父历史。不 squash/amend/rebase/force，不夹带未提交 HTML/旧草稿。
- 无凭证 fetch 的 37 次主材料历史逐个匹配；25 个关键文件 blob 一致，匿名 API private=false。证据 `docs/evidence/prompt-github-publication-20261025.json`。
- 发布 prompt-evidence-20261025 Release，将已冻结 ZIP 与 .sha256 一并上传，来源锚定 9ca1ffc；两附件无授权重新下载后字节 SHA256 与本地/GitHub digest 均一致。证据 `docs/evidence/prompt-release-assets-20261025.json`；完整边界 `docs/verification-prompt-upload.md`。
- E021 真实助手续答/最终答复四条补充已提取；前次授权轮三条含最终答复，本轮“已授权”快照如实待最后答复落盘。均不算新增核心迭代，不扩大 9 轮/38 条选编、不导出内部控制/交接信息。
- 此次仅更新材料导航/状态/来源与上传核验，未修改应用或重跑产品功能。收尾归档另作正常有意义提交，自己的哈希不写入自身；完成推送与匿名核验后再退出临时本机登录，不提前声称结束。

## E023：不超过 30 页的技术文档（2026-10-25）

- 用户要求“技术文档:PDF格式，不超过30页”，三重点为意图控制、架构设计与可复现性，明确本地不上传。真实 Prompt：`prompts/sessions/2026-10-25-technical-document.{md,jsonl}`；最终答复前追加作品介绍，未预写 final。上一上传轮最终答复已独立真实补充，不增核心轮计数。
- 修改 / 产物：`docs/technical-report.md`、`scripts/build-technical-report.py`、`output/pdf/` 下 24 页 PDF / 来源清单 / 校验记录 / SHA256、`docs/verification-technical-report.md` 及进度 / 导航。
- 实际校验：固定基线 e438363 的 67 条来源、9 轮 / 38 条原文与提交关联；24 页均渲染并由 AI 查看，文字 / TrueType 字体 / 边界 / 页数通过。附录溢出由生成断言捕获并修正；未重跑产品回归。PDF SHA256 `ead851bb3c7f9417837376fc440219572526472c76c4ac5a5dd0b97dfac1dd2e`。
- C01 / C02 / C03 实现和来源边界不变；AI 视觉复核不是人工 / 真机。视频、正式提交等不因文档完成而宣称齐备。
- 正常本地独立提交，不改历史，不 push；本提交哈希不自引用，下一有意义归档可登记。


## E024：作品介绍文档 PDF 本地收尾（2026-10-25）

- 用户真实要求见 `prompts/sessions/2026-10-25-project-introduction.{md,jsonl}`；本轮“继续”及其真实可见收尾见 `prompts/sessions/2026-10-25-project-introduction-continue.{md,jsonl}`。后者不计作核心功能链，不把交接摘要冒充新的用户 Bug 对话。
- 新增 `docs/verification-project-introduction.md`；更新作品介绍构建脚本，使每次重建都记录 15 页、4 张联系表、9 个嵌入截图对象的 AI 视觉检查范围，并保持人工/真机/上传字段为 false。
- 作品介绍 PDF 已完成：15 页 A4，9 张截图来自 `PathLab-AI/PathLab AI.html` 的本地实际运行；页面异常和外部请求均为 0；PDF 结构和 SHA256 已核对，哈希为 `9af5d3182881c005775e6139e8d18dce855389dbb3e7cc91574b4b28b3cb2339`。
- 本轮没有重跑完整产品回归，没有真实 DeepSeek 调用，没有人工或真机验收，没有上传新材料；不宣称三条核心链已经具备完整独立人类引导修复证据。
- 相关文件已显式暂存并创建本地细粒度提交 `e30dfcd`（`docs: add project introduction PDF and verification`）；不修改既有历史、不 amend、不 squash、不 push。该哈希在本次独立证据归档提交中登记，避免自引用。


## E025：按规则整理非视频材料与预指导字段（2026-10-25）

- 用户要求按两个链接整理现有作品，明确视频后补，并纠正 GitHub 已上传。真实主 Prompt `2026-10-25-submission-organize`，纠正片段/可见说明 `2026-10-25-submission-github-clarification`；自动浏览器上下文、内部交接不当人类原文。本轮最终答复待落盘补齐，不预写。
- 官网与 WPS 实际 DOM 核验：链接是预指导，截止 2026-10-31 15:00:00，第 5 项要网盘、第 6 项只允许一份≤100MB介绍、第 7 项公开视频必填。不能保证视频后补能先提交，不混淆官网 11 月 18 日的另一阶段/指导措辞。
- 新增 `scripts/build-submission-packet.py`、安全测试、材料验证器、有限包冒烟；字段映射、规则/匿名远端/完整性证据及 `docs/verification-submission-handoff.md`。输出仅在 D 盘 delivery；不上传、不重复 push、不登录填表。
- 公开 e438363 的 384 源码文件 / HTML / 38 完整历史与两 PDF 资料基线一致。整理 ZIP 7,695,581 字节，425 条目，SHA256 `69ae06d8129189b807b1f7606947c335b3239e331ab813bdb30fe294129dc3d6`。含原冻结 9轮/38原文 Prompt ZIP、15+24页独立 PDF、9正式截图与文档源稿；不含视频/私有环境/依赖/缓存/本轮内部摘要。
- 实测 ZIP SHA/CRC/源码384、全新 Git 恢复38历史及parent图/fsck、PDF结构、截图SHA、12导航链接、399文本常见凭证模式无命中；10/10工具单测、两版 PowerShell Prompt 重验通过；4模拟视口解压HTML到L01复盘成功（6步/22扩展），无页面异常/外网请求/水平溢出。2入口布局临时图由 AI 查看。不是全套产品回归、人工/真机或安全认证。
- E024 真实最终答复从原始第4804行另附 `2026-10-25-project-introduction-completion-final`；旧继续快照误抓的内部交接不作为最终答复、不改历史，不在本包公开源码基线内。C01/C02/C03 与 U01 的真实边界不变，不把共享轮变成三次人类Bug。
- 两个本轮临时验证目录清理命令被当前工具策略拒绝，约24.53MB仍在D盘，需后续手动清理；证据 `submission-cleanup-20261025.json`，未删正式截图或旧残留。
- 本地正常细粒度提交，不 push、不 amend/rebase/squash；真实提交哈希在产生后报告，避免自引用。此前 E024 归档提交为 `650eb914a15240b44772444cb4d06f57ab0f2dfa`。本轮不夹带旧 HTML 假脏、1个旧测试草稿与4个旧Prompt文件。

## E026：为评委增补 GitHub 链接（2026-10-25）

- 真实要求：`prompts/sessions/2026-10-25-submission-github-links.md`；用户给作者主页，实际材料将具体 PathLab-AI 仓库作为主入口，主页补充。前轮 E025 真正最终答复另附 `submission-organize-completion-final`。内部交接明确排除，本轮最终答复待落盘。
- 修改：构建脚本、11 项工具测试、提交字段说明；现有 delivery 内新增包内外链接 TXT，更新两个 HTML、两个 Markdown、ZIP / manifest / 校验记录。不改两 PDF 或应用。
- 实际验证：426 ZIP 条目 / 425 内容文件 SHA / CRC 与解压版一致、旁置 SHA、421 旧条目原字节、11/11 单测、两入口 × 两宽度导航 / 键盘 / 布局 / AI 看图通过。匿名 API 只读确认 Public；不发布、不 push、不填表提交，不称产品全套 / 人工 / 真机回归。
- 当前 ZIP SHA：`375ab8b4702235034f3cc065d9374f0fc6da6f435cbb3a36d1f94ae153d53a24`。原 E025 ZIP 与根入口留在 D 盘 `delivery/.history/`；旧证据不覆写。4 张新检查图精确清理命令被工具策略拒绝，仍在 D 盘，无绕过。
- 验证与边界：`docs/verification-submission-github-links.md`、`docs/evidence/submission-github-link-*-20261025.*`。C01/C02/C03 / U01 原文与人工引导边界不变，不复制共享会话增加计数。
- 前轮真实本地提交为 `687c58ba74a37b3b6c863bd8711f23194dd59e12`；本轮正常本地细粒度提交，哈希产生后最终报告，不 amend / rebase / squash，不暂存既有无关残留。

## E027：原始 Prompt 历史照片补充与阅读入口（2026-10-25）

- 用户提供十图，暂停后明确“继续”。照片按原文件名 / 原字节加入现有完整 ZIP / 解压版，附静态 HTML 索引、阅读说明和逐图 JSON；两个材料入口可直接进入。不 OCR 改写、不把图内旧指令当本轮任务、不称完整连续对话。
- 修改：`scripts/build-submission-packet.py` 十图白名单 / 生成 / 验证、14 项工具测试、图库 Edge 专项、字段说明、`Prompt历史快照/` 原件 / README、验证 / 演进 / 进度与 Prompt 入口。构建拒绝覆盖保护不变，未重建第二份完整目录。
- 当前 ZIP 9,411,246 字节 / 439 条目，SHA256 `ae55c7320027cf7b7cd2450ec1441ff60cc771f195c433758e87416d7bc02010`；E026 旧版保留 D 盘 history。新增13文件，仅5个旧条目为导航 / 说明 / manifest变化；421旧条目与418保护条目原字节不变，原PDF / 源码 / HTML / bundle / PromptZIP / 9正式图不改。
- 实测14/14工具单测、全manifest SHA / ZIP CRC / 解压一致、十图原字节；两模拟宽度图库加载 / 原尺寸 / 键盘 / 导航 / 66本地链接通过，页面异常 / 外网请求 / 横溢为0。AI 查看2帧仅内存图库截图，未新落盘临时图；既有Edge自动channel解析失败后用已安装绝对路径通过，未安装 / 不当产品Bug。不是应用全回归或人工 / 真机。
- 真实Prompt：E026 final第702行补件；照片请求 / 暂停709、714、822行；继续 / 执行说明829、832、931行。内部交接排除，暂停不冒充完成；本轮末final待真实落盘。冻结核心9轮38条不增加，C01/C02/C03 / U01真实性边界不变。
- 记录：`docs/verification-prompt-photos.md` 与 `docs/evidence/submission-prompt-photos-*-20261025.json`。本轮不上传 / push / 填表，不改旧残留，也不绕过原清理拒绝。
- 前轮真实本地提交为 `5cb620ef1e5f7365bf0b1dd800c2fba1bcbae01d`。本轮正常细粒度提交，哈希产生后最终报告 / 下轮登记，不自引用、不amend / rebase / squash；只显式暂存本轮文件。

## E028：可照录的演示视频方案（2026-10-25）

- 用户要求视频条款下的操作指导，真实 Prompt 见 `prompts/sessions/2026-10-25-video-recording-guide.md`；E027 final 从原始第1032行另附补件，内部交接不当 final，本轮末答复待落盘。
- 新增 `docs/video-recording-guide.md`：7:00 分镜 / 口播、2:40 现场 BFS 核心子集复现、两段明确标为新拟的 Prompt、确定性追加验收、U01 历史回顾、D 盘录屏设置及成片核验。不生成新复现代码 / 视频、不改冻结交付包、不把应用内 AI 功能代替开发过程。
- 实际：既有 Node v24.19.0 执行 BFS 11/11 通过；文档路径 / 时间表与保护文件 SHA 检查见 `docs/evidence/video-recording-guide-20261025.json`。不是完整产品、人工 / 真机或视频验收；录像文件还不存在，须本人录制后核验。
- C01/C02/C03 / U01 原文与 9轮38条选编不变，没有新造 Bug 或人工报告。仅本地，不 push / 上传 / 代提交。没有本轮临时检查图；此前拒绝清理残留不动。
- 前轮本地提交为 `06a8ace1514593b464c80dd3c31edc7a173a8629`。本轮显式暂存相关文档 / 索引 / 真实 Prompt，正常细粒度提交；真实哈希产生后报告，不自引用、不改写历史、不夹带旧残留。

## E029：录制指导可编辑 Word 与真实分页核验（2026-10-26）

- 用户原请求“帮我做成word”（2026-10-25），中途打断后在本日收尾；只转换已有 docs/video-recording-guide.md，不改写录制计划或预生成代码 / 视频。
- 新增 output/docx/PathLab-AI-演示视频录制指导.docx 与 scripts/build-video-recording-guide-word.py：7 页可编辑分镜 / 口播 / 两段新拟 Prompt / 设置 / 检查框，4 个代码块与所有非标题原文保留。
- 真实 Word 导出 + bundled renderer 的 DPI / Poppler 图像，AI 查看全部7页；原始标准renderer因缺soffice失败、未安装软件。保护 ZIP / PDF / HTML 的 SHA一致；本轮不重跑BFS或产品测试，不当视频 / 人工 / 真机验收。可选综合审计命令被工具拒绝，未计为通过。
- 真实可见消息：E028真正final第1270行另附；本轮1277/1280两条留证，最终答复待落盘。内部交接排除，不改冻结9轮38条、三链/U01真实性边界。
- 验证：docs/verification-video-recording-guide-word.md、docs/evidence/video-recording-guide-word-20261026.json。临时QA15文件清理被执行策略拒绝，仍在D盘忽略目录，无绕过；旧拒绝残留不动。
- 前轮本地提交 ce11fb1d832fb2d1968879601ae994887dcd86b4；本轮正常本地细粒度提交，真实哈希产生后最终答复 / 下轮登记，不自引用、不改写历史、不夹带旧残留、不push / 上传 / 代交。

## E030：演示视频归档并生成含视频提交材料包（2026-10-28）

- 用户真实要求：将作者提供的 `视频演示.mp4` 加入竞赛材料，真实可见 Prompt 见 `prompts/sessions/2026-10-28-video-material.{md,jsonl}`。附件仅作为素材，不含额外指令。
- 产出：新增 `scripts/build-video-material-packet.py`；在 `delivery/PathLab-AI-参赛整理-20261028/` 生成独立视频、元数据、SHA256、提交说明和含视频 ZIP。ZIP 内新增 `09-演示视频/`，更新评审入口、规则说明和 manifest；旧 20261025 不含视频 ZIP 未覆盖。
- 文件事实：视频 401,809,653 字节，MP4 / avc1 / mp4a，约 05:23.633，1906×1080，SHA256 `abe1403d4a83eb22b9cb2e080b623c934e7393e76d08041f8d7776ba83893845`。含视频 ZIP 411,236,473 字节、443 条目 / 442 内容文件，SHA256 `bedeed758710132a95429993cb27f8b12cae4fd7b46810a3eb364898160b8b06`。
- 验证：轻量 ISO-BMFF 元数据解析、独立副本与包内副本哈希、ZIP CRC、manifest 442 文件哈希和旧 ZIP 保留检查通过，见 `docs/verification-video-material-packet-20261028.md` 与 `delivery/PathLab-AI-参赛整理-20261028/packet-build-verification.json`。
- 边界：5–8 分钟、MP4、1080p 按文件事实通过；是否含至少 2 分钟真实 AI 协同过程无法由元数据判断，仍待作者人工观看确认。未上传视频、未填表、未提交赛事，不把本地整理冒充公开视频或人工 / 真机验收；源码、PDF、Prompt、三链 / U01 未改。
- Git：本轮只显式暂存本轮脚本、文档、证据和真实 Prompt；不夹带既有源码改动、临时 spec 或旧快照。提交哈希由后续证据索引补记，不自引用、不 amend / rebase / squash、不 push。

## E031：按评审意见新增 A* 零基础入门（v2.0.0，2026-11-10）

- 输入：作者提供首次评审截图，总分 68，评语“看完之后还是没有学会A*算法，建议…找一个完全没有学过算法的同学测试一下”。真实 Prompt 见 `prompts/sessions/2026-11-10-reviewer-feedback-astar-primer.md`（人工转录，注明非工具导出）。
- 判断：问题在教学效果，不在材料或工程；v1 未解释 g/h/f 就要求预测，错误反馈只说“去比较”。不新增 AI 调用或无关功能。
- 实现：`astar-primer.ts`（消费真实 runAstar/runBfs 事件、复用 comparePriority 解释决胜规则）、`AstarPrimer.tsx`（6 章先猜后看入门）、关卡候选白话标签与数字化错误解释；首页主按钮与导航指向入门。
- AI 自测自修（不是用户报错）：两轮 AI 模拟零基础学习者走查，第 1 轮 7 问题全部修复，第 2 轮 3 条建议采纳；另修复自身发现的渲染期调用、effect 内 setState、错误提示不可用等问题。不冒充真人测试。
- 验证（AI，Linux Chrome for Testing 156 headless）：tsc / ESLint 通过，Node 160/160，离线 HTML 四视口 280/280，入门逐章 axe 0 违规；HTML SHA256 `1566c663f160ddc8399ce90c5171896882c575c5a0708c82dd62af88196cd167`。Windows Edge 套件本轮未重跑。详见 `docs/verification-astar-primer.md`。
- 交付：`delivery/PathLab-AI-参赛文件-v2/`（新 HTML、视频 v2 = 原视频 + 2:27 入门演示、作品介绍/技术文档追加 v2 章节、含视频完整 ZIP）；旧 `PathLab-AI-参赛文件/` 保留不覆盖。
- Git：功能与文档分开细粒度提交，正常 push，不改写历史；v2.0.0 标签与 Release 的实际状态以最终答复为准，哈希由下一轮补记。

## E032：推送 v2.0.0 到 GitHub（2026-11-11）

- 输入：作者原文“在GitHub上帮我上推送V2版本，修改并保证是最新版”（覆盖 E031 后“GitHub 先不用修改”的暂缓要求）。真实 Prompt 见 `prompts/sessions/2026-11-11-github-v2-push.md`（人工转录）。
- 本地补记：E031 功能/文档提交 `87874dd`、`6bec799`；v2 交付包构建脚本提交 `3b3010c`（交付包 ZIP 432,459,846 字节、460 条目，介绍 17 页、技术 26 页，视频 7:51）。
- 修改：README 去除过时“无 remote”说明并加最新版入口；v2 交付包说明（评审入口、GitHub 地址、表单草稿、恢复历史）改为已推送状态。
- 发布：作者通过 GitHub 官方设备授权（ljqzs08）后正常 `git push origin main`，创建附注标签 `v2.0.0` 与 Release（附 v2 离线 HTML 及 SHA256）；不 force、不改写历史。远端核验结果见 `docs/evidence/github-v2-publication-20261111.json`。
- 边界：未上传网盘/视频平台、未填表、未提交比赛；真人新手测试仍待作者完成。

## E033：对照官方规则核对交付包与升级方案（2026-11-11）

- 只做核对与方案，未改源码 / 交付包。产出 `docs/review-upgrade-plan-20261111.md`：发现 v2 交付包源码快照仍为 v1、历史 bundle 只到 `6bec799`、ZIP 字节数记录与实物差 170（根因：`build-delivery-v2.py` 用 copytree 继承旧包）。本轮 该文件随 E034 文档提交一并纳入版本控制。

## E034：v3.0.0 前后测掌握度闭环与 A* 思考过程可视化（2026-11-11）

- 输入：作者原文“按照你的想法来帮我重新修改，不用管评委的意见，只要把作品做好，重新生成V3版本，先不上传GitHub”。Prompt 记录见 `prompts/sessions/2026-11-11-v3-mastery.md`（人工转录，注明非工具导出）。
- 判断：作品目标是让零基础的人学会 A*。v2 缺两样：一是“学会了没有”的可比数据，二是 A* 决策过程的逐步呈现。不加新算法，不接模型 API。
- 实现：新增 `mastery.ts`（平行前后测、逐关淘汰 `decisionStages`、误区分类 `classifyMistake`、掌握度报告），入门改为 7 章，加入思考过程逐条浮现、淘汰格变灰、学后测与掌握度报告；版本号改为 3.0.0。
- AI 自测自修（不是用户报错）：看截图发现思考流的句子标点重复，结论在思考过程播完之前就已出现，前测页左侧出现与题目无关的空地图，均已修复；React purity lint 指出渲染期调用 `Date.now`，已改到 effect 中。
- 验证（AI，Linux Chrome Headless Shell 156）：tsc / ESLint 通过，Node 165/165，离线 HTML 四视口 284/284，axe 0 违规；HTML SHA256 `dd786be140bebb245698f920155324763165ac7be479693927cabb8a768d0bff`。详见 `docs/verification-v3-mastery.md`。
- 交付：`delivery/PathLab-AI-参赛文件-v3/`，由 `scripts/build-delivery-v3.py` 生成。源码快照改用 `git archive HEAD` 导出，历史 bundle 取真实 HEAD，字节数与哈希在最后一步统一写入，修复 E033 指出的三处问题。旧 v1 / v2 包保留。
- 视频：v3 入门演示段约 1:14，由 Playwright 自动录制并带字幕；替换 v2 的 2:27 旧界面演示段，成片 `视频演示-v3.mp4` 时长 06:37.852，SHA256 `e2af2f40…2e32`。
- Git：本地提交 `5571d33`（功能）、`9c24a4f`（文档）、`a20e505`（录制脚本 / 文档增补 / 打包脚本）。按作者要求不 push、不打标签、不发 Release。交付包构建结果由后续证据提交补记。
- 交付包实测：源码快照取自 `94915eb`，536 个文件与 HEAD 的 blob 零差异；bundle 重新克隆后共 57 个提交；ZIP 443,128,216 字节、608 个条目，SHA256 `aeee9b5f…517d`；介绍 19 页、技术 28 页。证据见 `docs/evidence/delivery-v3-packet-20261111.json`。

## E035：v4.0.0 点击式 7 站学习路线、奶娃向导与闯关游戏（2026-11-14）

- 输入：作者原文“你是一名 A*算法专家和交互式网站专家，我要教一个零基础纯小白学习这个算法，并且从生活中的导航和游戏例子运用了这个原理当中兴趣入手，并且帮我插入上述的图片与视频交会他们，在这个网站基础上改不要一页全展示，做成一个可点击式的交互网站……加一个卡通指引人物奶娃”，附 6 张图片（4 张信息图 + 1 张重复 + 奶娃形象）、1 段视频与 v3 离线 HTML。Prompt 记录见 `prompts/sessions/2026-11-14-v4-journey.md`（人工转录，非工具导出）。
- 判断：保留 v3 全部功能，只改信息架构与增加入门内容；不另起一个与源码脱节的 HTML，继续由源码构建单文件，保证可复现。
- 实现：hash 路由 7 站 + 奶娃向导；生活里的 A*（导航 g/h/f 配对、小镇点哪走哪）、图解 A*（信息图 + 检查题 + 纠错便签）、视频课（H.264 内嵌、章节跳转、视频同款表格亲手填）、闯关游戏（画最短路 3 图 / 快问快答 8 题 / 迷宫设计师 / 证书）。新增 `game.ts`、`weighted-graph.ts`、`media.ts`、`journey.css` 与 6 个组件；构建脚本内嵌 `public/media`。版本 4.0.0。
- AI 自测自修（不是用户报错）：后退到首页失效、隐藏 h1 导致缺一级标题、320px 触控目标过小、深链接抢焦点、无限动画、例题图箭头与标签遮挡、emoji 方框，均已修复，详见验证文档。
- 验证（AI，Linux Chrome Headless Shell 156）：tsc / ESLint 通过，Node 171/171，离线 HTML 四视口 308/308，各站 axe 0 违规；HTML SHA256 `3d9a0231098a83f2fd95fde1b5f01931b245acd3924c65dafe8d72632f01d27b`。详见 `docs/verification-v4-journey.md`。
- 边界：视频（抖音「皮蛋编程」）、信息图与奶娃形象需作者确认授权后再用于公开参赛；未 push、未更新交付包与演示视频；Next HTTP 版未重跑。提交哈希由下一次有意义提交补记。

## E036：先讲清 A* 与 g/h/f + 奶娃桌宠小助手（2026-11-14）

- 输入（用户引导的问题，原文）：“刚打开你首先要解释什么是a*算法，从一步一步引导我学会，而且我根本不知道HFG是什么意思”；追加“加一个奶娃的小助手提示不会的可以点击一下它来提示，类似于桌面宠物一样”。Prompt 记录见 `prompts/sessions/2026-11-14-v4-journey.md`。
- 问题：E035 在定义 g/h/f 之前就要求使用它们。修复：首页先解释 A*；新增「认识 A*」9 页逐步课；常驻名词小词典；可拖动、按站点分级提示的奶娃桌宠。
- 验证（AI）：Node 171/171，离线 HTML 四视口 316/316。详见 `docs/verification-v4-journey.md` E036 节。E035 提交：`a2f6951`（功能）、`7b56426`（文档）。


## E037：指定独立 HTML UI 优化与零基础练习闭环（2026-11-15）

- 输入（真实用户要求）：在 `PathLab_AI_v4_optimized_final.html` 原有基础不变的情况下优化界面交互与创意，并直接补足零基础 A* 教学。实际 Prompt / AI 可见说明见 `prompts/sessions/2026-11-15-ui-beginner.md` / 同名 JSONL；E038 开始时已补齐真正末答复，现为 8 条真实可见消息、`finalCaptured=true`。内部交接不作为最终答复。E036 人工转录缺 final 的旧边界不伪补。
- 范围：仅作者指定独立 HTML 增量增强，不改 Next tracked 源码、旧交付包、视频或 PDF。原文件此前未跟踪，原字节备份保留在 `output/backups/PathLab_AI_v4_optimized_final.before-ui-20261115.html`，原 SHA256 `79e49cc94e14118aa7228e1fdbd2446921d90c8fc39eb736cc508bf074ade0c4`。
- 实现：可跳过欢迎、可见明暗主题、快捷练习/继续学习、响应式层级与有限动效；新增“看懂地图 → 白话定义并算 g/h/f → 比较候选 → 原引擎真实事件回放 → 换题自测/首答与错因/导出”五步练习舱。访问、练过、自测通过、长期掌握分别说明；独立可选本机记忆不写原评分/存档、不存自测答案。保留八站、媒体、奶娃、原课程、游戏与实验。
- 事实纠错：去掉欢迎无依据性能数字；原运行时仅六处教学文字纠正，涉及 h 定义、现实应用不泛化、绕路、最短前提和不把看过当掌握。原媒体和两块原 CSS 逐字不变，原算法/回放/评分逻辑未替换。
- AI 自测自修（不是用户报错）：aria 状态/按钮名称、减少动态、浅色对比、回放提前泄露终局、窄屏 CSS 覆盖奶娃拖动均修复。首次原回归 314/316 的两项拖动失败真实保留，修后完整复跑 316/316；未弱化存档/拖动断言。
- 验证：Windows Microsoft Edge 157.0.4341.46 headless、file:// 离线四视口。原功能 **316/316**（各 79）、新专项 **389/389**、原 Node **171/171**、保护性 **21/21**，实际最终 5 张截图 AI 查看；PS5.1 / PS7 Prompt 工具各 **22/22**。非真人学习、真机或 HTTP/Next 构建验收。详见 `docs/verification-ui-beginner.md` 及 `docs/evidence/ui-*-20261115.json`。
- 产物：7,105,450 字节；SHA256 `9c023fa57c263d921ca0db73528b77beacfe5a9a325f951b6e82d6bb7d634874`。可复现入口 `scripts/enhance-standalone-ui.mjs`，界面层 `scripts/ui-beginner.js` / `ui-beginner.css` / `ui-light-palette.mjs`；三份验证脚本分别对应专项、原回归、保护性核对。
- Prompt 工具必要修复：精确排除特定内部交接，并允许只清除旧交接污染，不修改真实原文；合成测试不是参赛对话证据。
- 已有真实本地提交：`5ddf101` 原稿备份；`8519c4d` Prompt 工具修复/双 PS 证据；`39e51b2` UI 与教学增强/真实 Prompt/完整验证。演进索引由后续文档提交归档，不 amend/重写历史，不 push。
- 清理：临时 e037 测试副本已删除。两个本轮 D 盘缓存目录精确清理被工具策略执行前拒绝，未绕过：`.cache/ui-beginner-20261115`（22 张临时 PNG/1 日志）、`.cache/ui-original-regression-20261115`（测试/浏览器缓存）。原稿和持久证据保留，见清理 JSON。
- 三链/U01：C01/C02/C03 原实现与自动验证状态不变；逐链真人引导/修复材料不制造，本轮只是 AI 验证的新 UI 增量。真人新手迁移与保持测试、媒体授权、旧包同步仍需后续；未上传/正式代交/付费联调。
- 本轮可复用判断：先定义、再动手、先预测、再回放、换题检验；“原功能保留”须用逐字媒体/运行时保护和原套件回归共同验证，不能只凭截图。

## E038：独立 HTML 辅助复盘入口与手动提问路径修复（2026-11-15）

- 真实输入：作者指出“DeepSeek 网页辅助：本机整理、手动复制提问；站内 API 复盘仍为可选”在文件里没有体现，要求直接修改。快照：`prompts/sessions/2026-11-15-web-review-entry.md` / 同名 JSONL；当前 4 条真实可见消息，末答复待落盘后下轮补齐，不把内部交接当可见 final。E037 真正 final 已补为 8 条、`finalCaptured=true`。
- 修改前复现：原功能仍在，但首页可操作入口 0、复盘卡片 0；只有完成任务搜索才显示。记录于 `docs/evidence/web-review-entry-before-20261115.json`。不是把“完全没有代码”当根因。
- 实现：仅增强作者指定 HTML，首页卡片与跨站按钮打开辅助面板；学习提问随时可用，完成任务后直接复用原预览逐字证据；未完成/换关/条件编辑重新门控。预览、真实复制、手动选中回退、固定官方网页、第一次使用路径、离线 API 边界均明确。不嵌入假聊天、不发学习数据、不接收前端密钥、不改评分/存档。
- 文件：`scripts/web-review-entry.js` / `.css`、`scripts/enhance-standalone-ui.mjs`、专项验证脚本与三份既有脚本的独立运行标签；原 Next tracked 源码与旧交付包不改，无新增依赖。
- AI 自测自修（非用户再报 Bug）：首次完整原回归 312/316，四视口同一“初始 DOM 无已激活外链”断言失败；将外链赋值延后到用户打开面板，未放宽原断言，修后 316/316。关闭待完成复制时重置按钮并作废旧操作；专项焦点读取等待真实聚焦。首次失败在 `previousRuns` 保留。
- 最终验证（AI / Windows Edge 157.0.4341.46 headless / file:// 四模拟视口）：新专项 **312/312**、原 UI **389/389**、原回归 **316/316**、原 Node **171/171**、保护性 **21/21**；8 张最终图逐一查看，JS 语法/逐字可复现通过。剪贴板和外链弹窗为受控模拟；不冒充真实账号登录、发送/付费 API、真人学习或真机。
- 产物：`PathLab_AI_v4_optimized_final.html`，7,127,303 字节，SHA256 `7bd7f222529701b1912be5f30f4ea097d8f2205521e6e900d829cd97c03c917a`。入口/验证/清理边界：`docs/verification-web-review-entry.md` 及对应 `docs/evidence/*web-review-entry*20261115*.json`。
- Git：本轮前 HEAD `515752b`；E038 实现 / 真实 Prompt / 最终验证已由显式 22 文件白名单本地提交 **`8c1e6c9df3178ef42a65542d9a5efbebd9e7eed2`**（`fix(standalone): expose manual DeepSeek review with honest evidence gates`）。本次后续文档归档只补真实哈希，不 amend / 改写历史 / push；其自身哈希不自引用。
- 清理：临时测试副本已正常删除；本轮三个已核对 D 盘缓存目录原生精确删除被工具执行前拒绝，未绕过，80 文件 / 20 PNG 仍留 D 盘。旧拒绝目录与重要证据不动，详见清理 JSON。
- 三链 / U01：C01/C02/C03 原实现与历史材料状态不变；本轮是用户引导的 C03 可发现性修复，不编造三条链新的人类 Bug 材料。媒体授权、真人新手迁移保持测试、旧包同步与发布仍未因此完成；不上传 / 正式代交。
- 可复用决策：功能说明必须有可发现、可操作的入口；区分学习模板与实际证据，先有运行再复盘；网页手动辅助不等于站内 API 已接通。

## E039：最新完整材料与v3全部记录迁移（2026-11-15）

- 真实输入：原始请求 `prompts/sessions/2026-11-15-latest-submission-request.md` 与作者明确纠正 `2026-11-15-latest-submission-migration.md`。不能把“留旧目录”当作“已迁入新版”。原错误理解也保留。E038真正final已补为5条、finalCaptured=true；本轮final未写入前明确待补，内部交接不归档。
- 范围：只制作本地完整材料，不改指定HTML/Next源码/v3原件、不用未核验v5、不push/上传/代交。交付目录 `delivery/PathLab-AI-参赛文件-最新版-20261115`。
- 迁移：冻结v3全部622路径大小/SHA256，逐条映射到新版572个唯一原字节文件；旧文档、源码、bundle、HTML、视频、原ZIP和manifest全部有新版内去向，重复副本共用保留文件。迁移JSON可逐项复核。
- 新材料：七张原始Prompt照片、三段新视频原件/三H264兼容版、11张实际截图；12页介绍与16页技术PDF、可编辑DOCX、Markdown源稿；入口、表单草稿、来源与真实性导引、迁移清单及材料验收报告。
- AI实际验证：Edge157 file://四宽度124/124专项；视频原件与兼容版全片解码/输出元数据、28页Word导出/Poppler渲染/AI视觉与字体/嵌图、10/10合成工具自测、当前HTML逐字可复现核验。不是历史312/389/316/171/21全量重跑或人工/真机。首次测试aria语义与OOXML去重假设纠正、图片行距修复如实记录。
- 源码与打包：以本轮材料准备真实本地提交作为Git导出和完整bundle基线，后续独立clone/逐blob/ZIP/链接复核的实际结果落在源码证明及外层packet回执；本段不预写尚未执行的HEAD、ZIP大小或哈希。
- C01/C02/C03/U01：原实现与共享真实开发轮保留；新增749局部用户纠正及E038后续入口修复有明确级别，不伪造每链独立人类Bug。预期90分/提升率不写成实测。新视频低于1080p且两段是回看聊天，不能靠转码变为实时AI协同。
- 清理及后续：本轮临时工具/抽帧/文档检查图验收后清理，正式11图保留；旧被拒绝目录不动。素材授权/隐私、当前表单和真人学习验收仍需本人处理。实际收尾见 `docs/verification-latest-submission.md`。
- 可复用决策：先冻结旧包清单，再完整迁移并逐路径哈希证明；“最新单文件”与基础工程分开复现；归档回执不伪装属于更早的源码基线。

### E039 源码独立恢复补验 2026-11-15

真实材料准备提交为 `a3389d14e849fef03046ea36562d6bfa89e131af`；导出630文件逐个Git blob一致，bundle独立恢复73次历史。先安装锁定依赖后增强--check通过，输出SHA与指定HTML完全一致；首次缺PostCSS的前提遗漏如实保留。技术文档与包外恢复说明已修订，冻结源码和bundle不反写；最终ZIP回执另附，未push。

### E039 完整材料最终核验 2026-11-15

最新 E039 收尾（2026-11-15）：完整最新版在 `delivery/PathLab-AI-参赛文件-最新版-20261115`，v3全部622路径/572唯一原件均已迁入，旧ZIP也保留。主HTML仍为7bd7f222…c917a；12/16页PDF与可编辑Word、七张新Prompt原图、三视频原件/三H264、11正式截图、当前源码与完整历史齐备。真实源码基线a3389d14e849fef03046ea36562d6bfa89e131af，630文件/73历史逐blob一致、bundle独立恢复；先ci后增强--check实际通过（最初缺PostCSS前提遗漏已修正文档）。最终ZIP 1032692646字节、1328条目/1327内容文件，SHA256 99e644fc01f21836a6004ed2828e498510aea4e76e6adcce988456becbcdf991，CRC/每项SHA/迁移/源码/入口/外层副本独立复核通过；Edge离线124/124与ZIP抽取播放23/23，非历史全量回归/真人/真机。首次两处额外测试工具假设错误及修正如实留证，不改产品。本轮临时D盘.cache/submission-latest-20261115的精确清理被执行前策略拒绝，24116文件/111图、893614791字节仍留，不在交付目录内、未绕过；正式证据保留。后续收尾归档不伪装已在A的bundle内；本轮final待真实落盘，不push/上传/代交，三链/U01人类材料边界不变。

后续复用 `scripts/build-delivery-latest.py`（分阶段、禁止prepare覆盖）、`scripts/verify-latest-submission-artifacts.py` 与 `10-最新版更新说明/v3迁移映射.json`。源代码归档、后续材料修订和最终ZIP回执分时点，不做哈希自引用。避免只装Node即运行增强脚本、将首页内嵌练习误判为弹窗、把已关闭欢迎界面当必有元素。

### E040 正式提交版准备 2026-11-15

经用户确认，完整归档与v3不动，另建delivery/PathLab-AI-正式参赛文件-20261115；只设一个当前HTML入口，保留当前文档、源码与必要真实开发证据，不重复旧ZIP/旧演示/视频原件。介绍12页、技术16页由真实Word导出，28页Poppler与AI视觉核对、字体/文本边界/内嵌图字节通过；8项工具测试通过。产品HTML/Next源码未修改。真实Prompt见prompts/sessions/2026-11-15-formal-submission-packet与取舍咨询submission-history-scope；上轮末答复已补。本阶段准备提交后冻结源码与bundle，最终包/浏览器/不改旧目录核验尚待实际执行，见docs/formal-submission-verification.md。不是全产品回归、人工/真机、外部模型联调或条款符合性验收，不push。C01/C02/C03共享开发原文与U01真实纠正边界不变。

### E040 正式提交版完成 2026-11-15

经作者确认采用“正式提交版＋完整归档版”分离，不将全部历史成品重复塞入评审包。正式目录为`delivery/PathLab-AI-正式参赛文件-20261115`，从`00-打开最新参赛材料.html`进入；只选定当前HTML、12页介绍与16页技术PDF及可编辑Word、源码、真实Prompt/纠正证据、七张原始拍屏、11张正式截图和三份H264视频。完整归档版1342文件、v3的622文件均逐路径/大小/SHA核对不变；原件和旧版本仍在归档母版。

源码冻结基线A为`955df39c5db78bf07614486018d6b52b6ea07b69`：653个文件逐Git blob一致，完整main bundle独立clone核对75次历史。后续验收/文档收尾单独提交B，不反写A、bundle或伪造提交时序。A内浏览器工具为先前101项；实际109项最终工具另置正式包`09-核验与边界/本轮验收工具`。

最终ZIP为131747543字节（约131.75 MB）、775条目/774清单内容文件，SHA256 `64fbca276df0b35e7e8d10d11d426a2627b440c1ba07d1aa8496acf235207d25`；独立清单/SHA/CRC/来源/旧包不变核验5084项通过，包外`最终校验回执.json`与根目录证据回执一致，避免自哈希循环。相对完整归档ZIP1032692646字节减少约87.24%。产品HTML仍为`7bd7f222529701b1912be5f30f4ea097d8f2205521e6e900d829cd97c03c917a`，Next源码未改。

Windows Edge157.0.4341.46 headless离线四模拟宽度1440/768/390/320的正式解压包专项109/109通过，包含八站、五步练习、引擎回放、L01 BFS真实反思/F1引用与三视频短时解码；HTML/文档/媒体和已测初包原件一致。28页经真实Word导出、Poppler渲染及AI查看七张联系表，字体/文本边界/嵌图字节通过；8项工具单测通过。不是历史全量产品回归、真人/真机、完整视频主观审看或教学效果实测，不相加历史测试数字。

清理仅对本轮新临时目录`.cache/formal-submission-20261115`尝试一次精确原生PowerShell删除，进程启动前被工具策略拒绝；1493文件/154张临时或解压副本图/240383334字节仍留D盘，未重试或换方式绕过，不在交付包内。旧被拒目录不动，真实证据不删。

Prompt见`prompts/sessions/2026-11-15-formal-submission-packet.{md,jsonl}`，当前3条实际可见原文/角色/阶段/文本SHA已与只读源逐条核对，真实末答复须落盘后下一轮补；完整迁移7条与取舍咨询2条的末答复已核对补齐。C01/C02/C03真实实现、共享原文与Git证据保留，不冒充三次独立人类报Bug；U01真实纠正不变，v5建议和预期分数不是已实现成果。未push、上传、代交或改权限。视频当前243.1秒/960×544，两段聊天回看不等于实时开发协同；作者仍须核对赛事最新条款、素材授权/隐私和真人学习验收。

可复用：`scripts/build-formal-submission.py`分阶段冻结与白名单选材，`scripts/verify-formal-submission-artifacts.py`独立核对；先区分评审入口和归档证据，旧成品仅在必要对照时选入，不把保留历史等同重复提交全部版本。完整说明见`docs/formal-submission-verification.md`与`docs/evidence/formal-submission-final-20261115.json`。收尾提交B哈希在真实git log与最终答复中给出，不产生哈希自引用。

## E041：指定正式参赛文件已发布到 GitHub（2026-11-15）

作者明确选定 `delivery/PathLab-AI-正式参赛文件-20261115`；本轮发布该原ZIP及原SHA/最终回执，不上传完整归档或v3，不修改作品、旧目录和原包。先将原有14个领先提交从远端102902c正常fast-forward至568eac8，保持全部真实历史。新Release `formal-submission-20261115`固定标签于包内冻结源码A `955df39c5db78bf07614486018d6b52b6ea07b69`（653文件/75历史），后续发布核验记录不倒填入A/bundle。

公开地址：https://github.com/ljqzs08/PathLab-AI/releases/tag/formal-submission-20261115 。GitHub自动改写中文附件名后，仅更名本轮资产的下载元数据为清晰英文名，资产ID/大小/digest与本地原件不变。无凭证全量下载核对三个附件字节；正式ZIP131747543字节、775条目/774内容，SHA256 `64fbca276df0b35e7e8d10d11d426a2627b440c1ba07d1aa8496acf235207d25`，全CRC/每项SHA通过。仓库仍Public、Release为latest；旧v2/v3/Prompt标签不改。发布前195个待推送历史blob的凭证模式扫描无所列命中，9项只读合成工具检查通过，不冒充安全审计或产品回归。

README新增唯一正式材料下载入口并纠正当前HTML指向，不将工程版旧生成物冒充指定增强主件。上轮E040真实末答复补为4条/finalCaptured=true；本轮请求与目录澄清分别留证于 `prompts/sessions/2026-11-15-formal-submission-github`、`formal-submission-github-scope`，当前末答复仍需落盘后补。C01/C02/C03共享原文和U01真实纠正边界不变，不因发布补造人类报Bug/学习效果/真机/模型联调或条款验收。

核验工具首次仓库API尾斜杠404和资产名集合失败均真实记录后修正，不修改产品、不放宽包字节断言。新匿名下载缓存仅一次精确PowerShell清理被工具进程前拒绝，3文件/132512208字节留D盘；不重试、不绕过，旧拒绝目录不动。见 `docs/verification-formal-github-publication.md`、`docs/evidence/github-formal-publication-20261115.json`。本轮发布记录随后形成本地正常提交并推送，不产生哈希自引用；不是网站部署或赛事平台正式提交。

E041发布记录真实提交为 `0a9d1673fb3b7254f9799cadd6d50fc61d5ef4c4`，已正常推送；其19个修改文件的公开Git blob/README、三附件、latest与旧标签经匿名API收尾核对。额外Release说明原始文本比较的CRLF差异已明确仅归一文案行尾后核对，不涉及ZIP或源码字节；见 `docs/evidence/github-formal-closeout-20261115.json`。此回执后置，不反写已有包或哈希时序。

## E042：GitHub 单一正式入口与历史标识整理（2026-11-15，已发布）

作者确认采用“单一当前正式入口＋可追溯历史”。导航提交 `bd2a63e3a5e65ee2a8a04a6be7ae63fa938d8d99` 已正常推送 main；README、根入口、截图各目录说明、工程指南、版本历史与 Prompt 索引已同步。仓库 About/主页/topics 与四个 Release 说明已发布；正式包继续 Latest，v2/v3 标为历史版本，早期 Prompt 标为历史证据，旧说明正文保留。

匿名核对导航提交311/311通过：33个文件 Git blob、README原字节、About、四个Release及附件身份、Latest和四个原标签对象一致，权限未改；9项合成工具检查通过。真实首轮API配额403与随后本地缺原标签的失败回执保留；配额恢复后仅fetch两个既有原标签（不创建/改写远程），完整重验通过。正式ZIP仍为131747543字节、SHA256 `64fbca276df0b35e7e8d10d11d426a2627b440c1ba07d1aa8496acf235207d25`；作品HTML/Next源码/旧附件不改，不重压、不重新下载完整附件、不重跑产品或真人/真机验收。已登录Edge只读刷新观察到新首页、目录用途和About，不将其冒充匿名访问证据。

E041澄清轮6条/旧版咨询2条真实末答复已补；本轮快照5条，内部交接已排除，末答复仍待实际落盘后补。C01/C02/C03共享原文与U01边界不变；GitHub发布不是网站部署或赛事代交。用户原图作为证据保留，无新增下载/检查图缓存，旧被拒清理目录不动。偏好与流程：只推荐当前版，不删演进；复用 `docs/github-navigation.json` 与 `scripts/verify-github-navigation.py`，不为刷新日期修改原证据。发布后的真实验收回执与说明另作收尾提交，不反写冻结源码/原包。详见 `docs/verification-github-navigation.md`、`docs/evidence/github-navigation-public-20261115.json`。

## E043：方向 5 国赛改版清单与 UI 设计样稿（2026-12-07）

- 作者请求汇总问题、优化操作、逐页 UI。交付 `output/report/PathLab-AI-国赛改版执行稿-20261207.html`，含 **10 项 P0、2 项 P1、11 个页面或模块**、样式及交互状态、排期与可验证的验收门槛。优先「预测 + 理由 → 对照真实选择 → 只改一个门格 → 陌生图首答」，完整八站原样保留；双轨为后续。独立 HTML 为内用执行稿和设计样稿，不是正式产品改版，也不将样稿固定结果冒充实时算法。未改正式产品、源码、旧报告或参赛包，不 push、代交或改权限。
- 规则只读核验：官网赛道 `10039` 公共详情；日期依据组委会 2026-12-03 较新公告 `10105`（北京时间 2026-12-07 18:00 开放，2026-12-27 15:00 截止报名缴费和提交）。设计标准与时间规划不等于获奖承诺或个人资格确认。对标原页、已有建议及本地核验链接列在执行稿中；旧报告与正式包链接用于作者 D 盘追溯，不将它们重新纳入 Git。
- 本轮验证者：AI。用 Node v24 `node.exe --disable-warning=ExperimentalWarning --input-type=module -` 导入现有 `runAstar` / `runBfs`，读回样稿固定的 3 个候选快照和 1 个门格变体，对照真实候选、选中节点、已展开格、路径及确定性。闭门／开门真实最短路 8 → 4，起点估计均为 4。另以现有 `playwright-core` 调起 Windows Edge 158.0.4370.61，`file://` 断网模拟 1440/768/390/320 宽度，走通正确选项但错误理由、错选、反例、开/关门、陌生图首答和重启；校验键盘、桌面拖拽、模拟触屏、明暗主题、所测语义色对比、无横滚、无自动网络请求及 JS 报错。检查后补齐起终点图例、避免提前揭晓开门结论、稳定开关门地图位置，并重验通过。检查图只在内存，无新 D 盘临时检查图或缓存条目；旧被拒删除的缓存未动。
- 静态复核：9 个锚点、5 个本地引用、无外部加载资源；两份指定正式 HTML（入口／产品）及三份旧报告的 SHA-256 保持原值。未进行正式产品全量回归、真人/真机、实际读屏、真实设备性能、提交合规或教学效果验收。
- Prompt：`prompts/sessions/2026-12-07-national-track5-ui-plan.{md,jsonl}` 已核对角色、真实源行和原文 SHA；当轮末答复待落盘。上一轮 `2026-12-07-national-track5-interaction-benchmark` 的真实末答复已补，另保留本地快照。本次是设计/交付规划，不增加 C01/C02/C03 人类引导修复链或更改 U01。此记录随本地 `docs(e043): specify national-track UI redesign and prototype` 提交，真实哈希见 Git 与最终答复，后续归档可引用，不做自引用或改写历史。

## E044：按作者批注纳入大地图竞速、动态 Logo 与三秒开场（2026-12-07）

- 根据作者在 E043 答复中的批注「这里也加上吧」，在同一份 `output/report/PathLab-AI-国赛改版执行稿-20261207.html` 补齐三项展示与可操作样稿，清单为 10 项 P0、4 项 P1。主课区域和脚本逐字不变。正式参赛入口与产品 HTML、三份旧报告 SHA-256 不变；未改 Next 源码、正式 ZIP 或 GitHub。只验收设计样稿，不等于已完成产品改版、真人学习或真机测试。
- 20×20 双轨从原 `runBfs` / `runAstar` 提取 `node_expanded` 事件与最短路线，用共同展开轮次而非墙钟计时；到达一侧冻结。绕行图 BFS 299 格 / A* 70 格，最短路同为 23 步；单通道双方 23 格、23 步。点按、键盘、进度拖动、暂停和窄屏放大能独立查看。Logo 从搜索波纹到路径箭头，开场收尾或交互时单次播放，减少动态时保持静态。首页默认三秒开场可即时跳过、Esc、重看；直达锚点和减少动态模式不自动拦截，后者手动查看静态终局。
- AI 验证：Node v24 直接导入原引擎，重复运行并逐项对照两张内嵌地图的真实事件、计数、路径及终点停止口径。Playwright/Windows Edge 158.0.4370.61 断网 `file://` 1440/768/390/320 四模拟宽度验证自动结束、Esc/触屏跳过、恢复焦点、单步/暂停/拖进度、冻结、并列、单侧放大与主题，1440/390 同时走通原四阶段样稿。另验证减少动态、直达锚点和无脚本静态说明；无页面错误、自动网络请求或存档写入。首轮焦点断言早于原生 `close` 事件，后续等待实际焦点恢复再断言通过。三张检查图仅在内存查看，未落盘；无新增缓存条目，运行中旧浏览器诊断日志有追加，未删除既有缓存。
- 本轮批注真实原文 `prompts/sessions/2026-12-07-national-track5-showcase-request.{md,jsonl}`，原文、角色、源行与哈希核对；末答复待落盘。E043 原快照已补实际末答复（2 条）。展示样稿不计作新的 C01/C02/C03 人工修复链，U01 边界不变。只做本地提交，不外发；提交哈希以 Git 与最终答复为准，不写自引用。

## E045：国赛 N1 网站诊断合并报告（2026-12-08）

- 范围是网站与教学体验，不重评参赛材料或估算总分。将作者指定的《产品体验诊断与改造建议》和同日 N1 只读评审合为 `output/report/PathLab-AI-国赛N1网站问题合并诊断-20261208.html`，独立离线可读。合并为 4 项 P0、4 项 P1 和 1 项工程校验，逐项标明观察、改法、验收与来源。校正原诊断的首屏主按钮、选中态语义、练习舱题量和引擎同源表述；区分重练与首答。新增一张经两套实现核对的 5×5 三分流题型示意，不写入成品。
- AI 验证：以 Python 标准库 `HTMLParser` 核对 HTML 树、9 个问题条目、11 个页内链接、3 个存在的本地来源、1 个官方来源引用、无自动外部依赖；比对原报告与 N1 成品的 SHA-256 均未改变。`node --disable-warning=ExperimentalWarning --input-type=module -` 从报告实际 25 格和候选表反算：N1 内置 A* 与工程 `astar.ts` 同轮先查 C，下一轮 B 的 g 从 5 降到 3，两版 A*/BFS 均得 6 步；首轮验证脚本误引不存在的 `index.ts`，改为直接导入现有 `astar.ts`、`bfs.ts` 后通过，无产品代码改动。
- 以现有 Playwright 调起 Windows Edge 158.0.4370.61 断网 `file://` 检查 1440×960、768×900、390×844、320×720：无横向溢出、自动 HTTP 请求及 JS 错误；键盘跳正文、目录锚点和返回顶部工作。视觉检查桌面、手机和样例图，修正移动端标题末字孤行后复验。三张本轮检查图和临时浏览器日志已删除；不改既有缓存。这里只验收报告布局与示例，不冒充产品全量回归、真机、读屏或真人教学效果。报告最终 SHA-256 `e3ec40f359333cb6e3e6eb40c0a61e8d995908361a5488de7250e7a347495565`。
- Prompt：`prompts/sessions/2026-12-08-national-n1-website-review.{md,jsonl}` 保存上轮请求；`2026-12-08-national-n1-website-review-scope.{md,jsonl}` 补齐国赛澄清及真实末答复；本轮 `2026-12-08-national-n1-merged-website-report.{md,jsonl}` 保存实际请求，末答复待落盘后补。共 4 条已核对源行、角色及文本哈希。C01/C02/C03 与 U01 证据边界不变，本轮不新增教学功能或人工引导修复，不推送、不发布；本地提交哈希由 Git 记录，不写入本提交形成自引用。

## E046：国赛 N1 诊断收敛为电脑端（2026-12-08）

- 按作者最新限定，仅整理 PC 网站问题，不重评其他终端或参赛材料。新建离线 `output/report/PathLab-AI-国赛N1电脑端问题诊断-20261208.html`，保留原产品诊断、E045 合并诊断及 N1 成品，三份输入 SHA-256 均不变。报告含三项 P0、四项 P1、PC 验收清单和 E045 已双引擎核对的同一张 5×5 样例；没有改产品、Next 源码、课程成绩、存档或交付包。
- AI 只读复测：Playwright 调起 Windows Edge 158.0.4370.61，断网 `file://`，1440×960 和 1366×768。首页主按钮均能定位到首题，地图、理由、提交可同屏操作；页眉快捷按钮落点是首页顶部，1366×768 时理由和提交在视口外，从「认识 A*」跨站返回也复现。默认竞速模态取焦点，Esc 可退出，减少动态不自动开场。验证候选的地图／卡片 `aria-pressed` 同步、键盘选择、桌面拖门和键盘开关门、两张竞速图读数；无自动 HTTP 请求或页面 JS 错误。这是桌面模拟专项抽查，不是全量回归、实际读屏或真人学习验收。
- 新问题：在 1366×768 展开「复现本轮」并锁定预测、尚未开门时，证据卡与重跑已经给出开门 4 步和估计不变，而主区域仍显示闭门 8 步。建议以本轮首次开门作揭晓门槛；后续再处理陌生图无提示首答与更具体的错因。已复核 N1 末题可碰巧选对及「从头体验」保留旧首答，尚未实施修复。
- 报告验证：Python `HTMLParser` 检查结构、7 个问题条目、10 个页内链接和 3 个本地来源，25 格与旧样例一致，无外部加载依赖。用同两个 Edge 桌面视口验证报告无溢出、键盘跳正文、目录和返回顶部；目视检查总览、优先改动和样例后，删除本轮的三张检查图与诊断日志，不动旧缓存。最终报告 SHA-256 `cd55d2bbc0b4aee47c74ca7fb1a2e073335f4bdc2855e7c7b3e8a44920a8e7e9`。
- Prompt：`prompts/sessions/2026-12-08-national-n1-pc-only-review.{md,jsonl}` 为本轮真实请求，末答复待落盘后补。E045 提交 `ae449cf` 对应的 `2026-12-08-national-n1-merged-website-report.{md,jsonl}` 已补真实末答复；两轮共 3 条原文逐条核对角色、源行和文本 SHA。仅诊断，不增加 C01/C02/C03 的人工引导链，不改变 U01 边界，不推送、不发布；本地提交哈希以 Git 为准。

## E047 · 2026-12-12 国赛 N1 改进版 PC 只读评审

- E046 提交 3afc9ee，上一轮 pc-only-review 快照补齐末答复。本轮 prompts/sessions/2026-12-12-n1-national-review.{md,jsonl} 共 3 条，末答复待落盘，附件非快照原图。评审见 output/report/PathLab-N1-国赛冲刺评审-20261212.md。
- AI 读取官方赛道及公告接口、四个对标原站；Playwright Edge 离线 1366×768 完成主线，重现开门前重跑泄题。Node 取内联引擎 selfCheck 6 项通过，逐墙对照并复算 transfer 双门。未改作品，未做全量回归或真人验证。C01/C02/C03 沿用共享证据，U01 不变；本轮不是人工纠错链。仅本地文档提交，哈希以 git log 为准。

## E048 · 2026-12-12 国赛 PC 体验优化：原件基线与失败复现

- 上轮 E047 文档提交 `2073901`。本轮以真实纳入日期保存既有 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html` 及 `output/backups/PathLab-N1-1208-before-PC-20261212.html`，SHA-256 同为 `6a8e9efe8a101fc4f647d5853c7c49ec689cef359ec028414fe354f6b0e2327f`；非 12 月 8 日开发历史。Claude 交接仅作上下文，未据其批量整理其他文件。
- 依据 `prompts/sessions/2026-12-12-national-pc-lab.{md,jsonl}` 的实际优化请求。补齐 E047 末答复和 claude-handoff-context 末答复；本轮末答复待落盘。AI 在 Windows Edge 离线 1366×768 复现：跳过开场后提交按钮顶部 y=833.0625；锁定猜测未开门，重跑输出「关 8 步 / 开 4 步 / 起点估计 4→4」。这是 AI 复现，不冒充独立用户报 Bug。此步只保留基线，尚未修复。

## E049 · 2026-12-12 一格之差：PC 交互和迁移验证

- 原件与基线 `071fcc5`（E048），原文件字节另存 `output/backups/PathLab-N1-1208-before-PC-20261212.html`。排除原有 Git 进程占用并检查空锁已过期后移至本轮临时目录。只就地改 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html` 的 pl-national-style、pl-national-data 和 pl-national-script 三段。最终 SHA-256 `1499c6e8cee3b9ceac5eae8d81e886108d574f25b79465036effecd5028ca515`。不改 React 应用、媒体、其他版本和旧材料；非 Next 构建产物。
- C02：开场改为手动；地图、两段路径和色带联动，闭门重跑仅计算已知事实，键盘/点击/拖动均可开门。双门实验每次只开一格，先猜路线和展开，按实际展开序列找首次分歧，双地图同步拖动，提供候选对照。20×20 竞速增加可选预测和侧边控制。C03：独立新图两道，核对两个合计、选格、理由；提示、重练、原首答分开，换人需确认且不改课程存档。C01：算法规则延续，记录候选父链，对照工程引擎。三链沿用既有共享历史，不是三次独立用户报错，U01 不变。
- AI 执行 `node --experimental-strip-types scripts/verify-national-pc.mjs`（Node 24.19.0、Edge 159.0.4402.55，离线）。备份哈希与三段之外字节相同，8 项内联核验及 11 张地图对工程 A*/BFS 的路径、展开顺序和 A* 候选逐帧一致。1366×768、1440×960（减少动态）、1093×614 三视口专项通过，含闭门重跑、双门第 8 次分歧、两题首答/提示/换人、存档隔离、竞速、开场、主题和八站切换。1920×1080 仅首屏和选择检查。1366×768 提交键顶部 833.1→573.3，底部 617.3。AI 查看首屏、反馈、双图、竞速及夜间等检查图。非八站全量回归、真人教学、真机或赛事验收。
- 首次专项断言通过后临时目录因 Edge 留 cv_debug.log 导致 ENOTEMPTY；测试工具限定处理自身临时日志，重跑完整退出码 0。另对 `.cache/n1pc-1212` 和 `.nx-pc-4YN4Tp` 的精确清理命令在执行前被工具策略拒绝，未绕过；共 27 个临时文件，含 14 张检查图，2849085 字节，未纳入提交。
- 本轮 `prompts/sessions/2026-12-12-national-pc-lab.{md,jsonl}` 已核对 3 条可见消息哈希，末答复待实际落盘。仅本地提交，哈希见 Git，无推送、发布、外发或代交。

## E050 · 2026-12-12 一格之差：从片头进入第一题

- 上轮作品提交 `5755607`；原件另存 `output/backups/PathLab-N1-E049-before-opening-20261212.html`，与 E049 的 SHA-256 一致。用户原文和本轮说明 `prompts/sessions/2026-12-12-pathlab-intro.{md,jsonl}`，末答复待落盘；已补上轮 national-pc-lab 末答复。非三条独立人工纠错链，U01 不变。
- 仅改当前国赛候选 HTML 的增强层和 `scripts/verify-national-pc.mjs`。原首页加载未出现自动开场，原手动短片主题是 20×20 竞速。现在用第一题真实地图和两条候选父链绘制开场，不显示优先答案。约 3.8 秒后网格落回第一题，支持跳过、Esc、手动回放，减少动态不抢焦点，跳站不重播。原竞速预览迁到竞速控制区。
- AI 以 Windows Edge 159.0.4402.55 离线运行 `node --experimental-strip-types scripts/verify-national-pc.mjs`，自动结束和对齐目标、点击跳过、Esc、减动、回放焦点、站点直达与返回均通过；E049 引擎、保护字节和原专项继续通过。查看片头地图、标题与收束帧，预览目录自动清理。非真人测试；仅本地提交，不发布。

## E051 · 反例工坊、双门回放与练习衔接

- E050 提交 `4eb192b`。接续 `prompts/sessions/2026-12-12-pathlab-intro.{md,jsonl}`，本轮可见原文和两次说明已记录；随后用户扩展到八站，故该段无单独末答复。仅当前国赛单文件的国赛增强层、`scripts/verify-national-pc.mjs` 和文档。反例工坊可独立进入或从两题结果进入，保持小课输入，每次拆一堵墙，用真实 BFS 核对 A* 路长。双门回放在首次分歧主动暂停；独立挑战依据错误推荐复习，八站快捷入口直达课程目录。
- AI 以 `node --experimental-strip-types scripts/verify-national-pc.mjs` 在 Edge 离线验证：25 图含 7×7 原图和 13 个单墙实验，A* 与 BFS 对照工程路径、展开序列，A* 全候选帧一致；仅 (5 行 3 列)、(6 行 2 列) 两处同时缩短路线和增加展开。交互验证覆盖正反例、重看、切换原图、换人清除、小课返回、首次分歧停帧和原 PC 专项。查看工坊、八站目录和入门页画面。检查图自动清理。C01/C02/C03 属同一实际请求，非独立人类报错；U01 不变。未发布。

## E052 · 2026-12-12 八站教学和交互统一

- E051 真实提交 `0a7ff5c`。依据 `prompts/sessions/2026-12-12-pathlab-all-stations.{md,jsonl}`（追加要求前 2 条）与 `prompts/sessions/2026-12-12-pathlab-scope.{md,jsonl}`（克制创意，3 条，末答复待落盘）。五条已核对文本 SHA。与 E050–E051 同次工作，由用户追加范围；不是新造的三条报错链。C01 算法与同口径指标、C02 交互回放、C03 诊断复习的共享历史和 U01 身份不变。
- 原位更新 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html` 的国赛增强层。八站增加简短目标和当前任务定位：入门读图、生活配对里程条、图解遮住讲解自测、视频回退/调速/章节联动/暂停试算、前后测定位未答题、闯关相邻格和步数、任务工作台按已揭示阶段导航、自由实验固定本轮与改图后对照。统一课程目录和日夜主题，末站能回到目录，练习舱增加进度条，辅助复盘可主动套用当前主题；不自动发送、不改变原评分或存档规则。
- AI 在 Edge 中逐页复现数字差异：第一站第 8 页原表用 BFS 选中数 30（含终点）和 A* 展开数 8 比较；第五站同图 BFS 展开 29、A* 展开 8。现于第 8 页结果已展示时按可见地图重算，均按展开计；选中终点后停止不展开。重播两次与第五站对照通过。纠正把估计当实际距离及把展开顺序当行走顺序的说法。
- 验证：`node --experimental-strip-types scripts/verify-national-pc.mjs`（AI，Node 24.19.0、Windows Edge 159.0.4402.55，离线）。通过 8 项内联自检、25 图工程双算法路径和展开顺序及 A* 候选帧、三段外字节一致。1366×768、1440×960（减少动态）、1093×614 的片头/反例/两题/竞速/八站专项通过，包括视频真实短时播放和跳转、练习舱、手动复盘主题、不提前显示实验结果、无页面脚本报错及未见 HTTP 请求；1920×1080 只检首屏选择及跳过。初学 9 页和第 5 站结果口径专项在 1440 测试。AI 查看临时页面截图，相关会话临时目录自动移除，不操作旧缓存。不是全量历史回归、全片审看、真人学习效果或赛事验收。
- 最终文件 SHA-256 `5abef82fb55602b293feb6f1026b9cb9ec781b10985df1ee5fb220ea37e8ee7f`。修改仅适用此离线单文件，不能把原 Next 构建当作国赛复现；保留 E049 备份。未推送、代交或改权限；本地提交以 Git 日志为准。

## E053 · 2026-12-12 最后一格：以自己的路线完成教学实验

- 上轮 `a3085bb`。原件逐字节备份 `output/backups/PathLab-N1-E052-before-finale-20261212.html`（SHA-256 `5abef82fb55602b293feb6f1026b9cb9ec781b10985df1ee5fb220ea37e8ee7f`）。目标 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html` 新 SHA-256 `a17d5c753cca71befef116a80ffedd7bd1c7f37f54710faf6478e7ecedcda267`。只改国赛脚本和样式，不更换八站的原有评分、存档、视频、React 或其他交付版本。
- 设计参考（本轮从原作者公开站点只读核对）：[Nicky Case · The Evolution of Trust](https://ncase.me/trust/words.html) 的自由实验后回到一个核心问题；[Parable of the Polygons](https://ncase.me/polygons/) 以沙盒引向简短总结；[Red Blob Games · Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html) 的搜索过程与路线对照；[Bret Victor · Explorable Explanations](https://worrydream.com/ExplorableExplanations/) 的可操作解释。以本项目原始地图和算法事件原创实现，不包含这些站点的代码、图片或在线依赖。
- 终章只在独立挑战、反例工坊、自由实验、练习舱自测或互动入门课学后报告有结果时开放，不自动弹出。自由实验读取已提交的格子和结果并核对；改图后需重新提交，关闭返回原操作。查找展开集合中不属于本次最终路线的格，支持提示、无额外格、不可达分支、切换 BFS/A*、移动星标及主动保存 2120×1000 PNG；不记录分数、账号或笔记。地图的展开序号、路线和标记均来自页面引擎，不以分数替代教学效果。
- AI 验证：Node 24.19.0 执行 `node --experimental-strip-types scripts/verify-national-pc.mjs`，Windows Edge 159.0.4402.55 离线。1366×768、1440×960（减少动态）、1093×614 交互专项，1920×1080 首屏与跳过；保留 8 项内联核对、25 图工程引擎对照、旧八站主操作、受保护区字节和存档隔离检查。新增五个入口、提示/误选、移动星标、换算法、重试/退出、改图后隐藏、无额外格和封死起点的不可达、实际 PNG 文件头与尺寸等检查。查看了反例地图、终章题面、揭晓、自由实验和 PNG 样张，本轮检查目录自动移除，旧目录未动。不是全量历史回归或真人验收。
- `prompts/sessions/2026-12-12-pathlab-finale.{md,jsonl}` 本轮 3 条可见原文，末答复待落盘；前轮 pathlab-scope 已补齐。C01 复用真实引擎、C02 轨迹显影、C03 用格子证据复盘；同轮演进不是三次独立用户报错，U01 不变。本地提交，未推送、发布或代交。

## E054 · 2026-12-13 项目规则与进度索引维护（非产品迭代）

- `AGENTS.md` 改为按任务指向规格、交接、演进和正式入口。原“工作区与真实性”至“托管、公开与收尾”的规则区块（5,650 字节）逐字节保留。旧版全文可从 E053 提交 `e888752` 查阅。`docs/progress-status.md` 在原记录前增加国赛候选与既有正式版的区别，不改历史回执。
- AI 核对：对照同盘备份检查规则区块和历史正文；原索引中的 27 个演进编号均有对应标题。用 `git show`、`Get-FileHash` 和 `git diff --check` 检查版本、候选文件摘要及文档差异。交接原稿和两版 HTML 未改；未重跑产品测试或进行人工验收。
- 本轮是项目外发起的规则维护。项目快照导出器仅接受本仓库会话，未将跨项目对话导入 `prompts/sessions/`，本轮无项目内 Prompt 快照。C01、C02、C03 和 U01 证据不变，不计为功能链或用户报错。仅本地维护，提交以 Git 历史为准。

## E055 · 2026-12-13 一格之差：倒回起点，分清查地图和走路线

- 前一轮规则提交 `fe99640`，作品基线为 E053 `e888752`。原件 `output/backups/PathLab-N1-E053-before-learning-20261213.html` 与基线逐字节相同（SHA-256 `a17d5c753cca71befef116a80ffedd7bd1c7f37f54710faf6478e7ecedcda267`）。仍修改 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html`，不另建网站或替换正式版。此步 SHA-256 `53225c7eac9dbb308ab74815ca9694faef20118bbf671091bfb7eefeb6e6d877`。
- 依据 `prompts/sessions/2026-12-13-n1-learning.{md,jsonl}`。AI 发现开场停在已展开 4 格的画面，初学者缺少两格的来历。保留片头及原预测流程，可选倒带：先在同图试四个方向，再逐帧看清单如何变化、对照到 A 的 1 步与 3 步走法，最后用已知路径回到原选择。选格时先拆横竖估计，提交后才比合计。增加「最后经过 A 吗」：本次 A* 先查 A 却经 B，BFS 路线经 A 和 B，同为 8 步。不替换八站评分、存档和终章。
- 参考 [Red Blob Games · Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html) 的前沿与来路、[VisuAlgo · SSSP](https://visualgo.net/en/sssp) 的分步回看。使用项目自己的地图、引擎和界面，未接入站外依赖。上一轮 pathlab-finale 快照已补齐 4 条，本轮当前 3 条，按原始行核对角色、阶段、文字和 SHA；本轮末答复待实际落盘。
- AI 执行 `node --experimental-strip-types scripts/verify-national-pc.mjs`，Node 24.19.0、Windows Edge 159.0.4402.55 离线。8 项内联自检、25 图工程引擎路径/展开/候选帧和三块外字节保护通过。1366×768、1440×960（减少动态）、1093×614、1920×1080 首屏与倒带：四方向反馈、每帧清单与最近展开、1/3 步、返回保留原选择、无提前揭晓、未写存档，提交键底部为 617.3 / 672.5 / 573.4 / 679.8。前三种另测两条路线与回看、双门、两题、反例、竞速、八站及终章专项，无页面错误或 HTTP 请求。AI 检视检查图后调整了数字与连线的重叠。不是全量回归或真人学习效果验收。
- C01 复用内核，C02 真实帧与来路，C03 预测后用实际路线核对。延续共享记录，不新增独立人类报错或改写 U01。本地提交，不推送或发布。

## E056 · 2026-12-13 估计加倍：少查 7 格，为什么多走 2 步？

- E055 提交 `368bb0eb05578d7cd16697407416c9548d036955`。同一轮 `prompts/sessions/2026-12-13-n1-learning.{md,jsonl}` 已刷新为 4 条可见消息，角色、原文、阶段和 SHA 逐条核对，最终答复须待真实落盘再补。目标仍为 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html`，本次 SHA-256 `39cb01b8ba4a5be5d68ca91ce3fddd5e7fc159a8ee479a0bb9725bcd06aff902`。
- 增加可选「进阶 · 估计加倍」，从首页或两题小结进入。新图按四向单位代价计算，0× 直接使用 BFS，1× 为原 A*，2× 只把排序改成 g + 2h（保留同分先 h 再入列顺序、不重开已展开格的约定）；没有给原题套用新权重。图上点击门只变一格。三档关门的「路线步数 / 展开格数」为 10/37、10/21、12/14，开门为 8/32、8/8、8/8。少查不等于耗时更短；2× 在此例错过最短路，并非每次都会绕路。
- 真实回放：关门时前 7 次选择相同，第 8 次标准 A* 选甲（1+7=8），2× 改选乙（7+2×3=13，甲为 15）。开门后两档的第 8 次都选门。表格与格子双向选择，实线取该帧父链，虚线按横竖距离；推理按需展开。概念核对：[UC Berkeley CS188 的一致性与最优性](https://inst.eecs.berkeley.edu/~cs188/archive/su25/assets/lectures/cs188-su25-lec03.pdf#page=63)、[Amit Patel 的启发估计讨论](https://theory.stanford.edu/~amitp/GameProgramming/Heuristics.html)。未接入第三方运行资源。
- AI 执行 `node --experimental-strip-types scripts/verify-national-pc.mjs`，Node 24.19.0 / Windows Edge 159.0.4402.55 离线。首轮 1093×614 对说明末段的断言早于原生 details 的 toggle；另测点击后底部 y=748.7、事件滚动后 y=600.7。改为等待说明进入弹窗可视区再断言，不由测试代替页面滚动。完整复跑退出 0：8 项自检，27 图原 BFS/A* 路径和展开顺序及 A* 各决策帧对照，两状态的 2× 路径合法性、排序、实际分歧及全部候选 g/h。1366×768、1440×960（减动）、1093×614 含三档路线、门、表图互选、返回焦点、成绩隔离与既有八站/终章专项，1920×1080 含片头及倒带。AI 查看亮暗主题、反例表、推理和窄屏检查图，修正路线遮挡字标及选中行框。
- 补充单次 AI 检查：独立 Node 整数格号 + 线性最小值扫描，复算关门/开门 2× 的路径与展开顺序均一致；对比 E053 备份，三块外字节和既有 cases/race/studio 数据不变。Edge 1920×1080 另以键盘走查实验、格名、门与 Esc，回到原倒带帧后提交并切换路线。非完整历史复测、真人读屏或真人教学验收。C01 为权重对照，C02 为分歧选择与路线，C03 为启发估计边界，仍共享原文，非三次独立用户报错；U01 不变。本地提交，未推送、发布或代交。
- 提交后索引：E056 本地功能提交 `7e82c5e0ed9e70dd77ec96d18b14af3612cafb33`。[首个分歧帧](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/output/report/PathLab-N1-E056-first-split-20261213.png) 是 AI 用 Edge 离线 1366×768、减少动态、关门、选择乙时的界面原图（SHA-256 `a30e7d06b04584265bdba7717c6e4d95ddc8e570605764913a0f9eb8ccff9e0b`），不是用户实测或评审凭证。`docs/progress-status.md` 同步了复现路径。本次索引归档不另计新功能链。

## E057 · 2026-12-13 精简国赛版页脚，只留品牌和一句话

- 依据 `prompts/sessions/2026-12-13-n1-footer.{md,jsonl}` 两条可见消息和本轮两张用户截图；上一轮 `2026-12-13-n1-learning` 已补齐 5 条含真实末答复。逐条对照源记录行、角色、阶段、文本和 SHA-256；本轮末答复待真实落盘后补。引用的本机路径仅为本地原始记录，未做公开脱敏、未经许可不外发。
- 原件保留在 E056（`7e82c5e`，索引 `e947911`）的 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html`。改前复查，首页末尾是开发清单，页脚有署名、功能版本及日期三段。仅改该单文件的国赛样式与挂载逻辑：开发清单及旧功能版本不参与布局、打印或可访问树；取消额外的 PC 日期标签。沿用开场的路径图形，原句「PathLab AI / 让每一步，都有理由。」不变。原 React 包和实际辅助复盘入口不删，不改八站或正式版。修改后 SHA-256 `11b001b6c68dd370a251d46f802c8c2941eb419be4db94c63d962b4954844708`。
- AI 执行 `node --experimental-strip-types scripts/verify-national-pc.mjs`（新增页脚断言），Node 24.19.0 / Edge 159.0.4402.55 离线通过。1366×768、1440×960（减动）、1093×614 的首页、八站切换及回首页均只显示原句和单个装饰图标；1920×1080 查首屏、倒带和页脚。既有受保护字节、8 项自检、27 图 BFS/A* 对照、权重反例与交互专项通过。另以 Playwright 离线检查日夜显示、打印样式、辅助复盘入口与返回按钮；1366 宽时旧清单占高 271.5→0 像素，未留空框。非真人、实际读屏、物理打印或教学验收。
- 本轮是用户指定的视觉减法，不是算法修复。C01 算法、C02 交互、C03 复盘沿用已有共享证据，U01 不变，未新增独立人类报错。仅本地提交，未发布或推送。
- E057 本地实现提交 `213da4aa50260caf5d33b14018074426a8d0e861`。附件按原顺序只读复制并比对字节：[图一：去掉清单和尾注](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/prompts/sessions/2026-12-13-n1-footer-1.png)、[图二：保留署名](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/prompts/sessions/2026-12-13-n1-footer-2.png)。[更新后的署名](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/output/report/PathLab-N1-E057-footer-20261213.png) 为 AI 离线 Edge 1366×768、像素比 1.5 的页脚左侧截图，非用户验收。

## E058 · 2026-12-15 N2 八站路线：从一个入口出发

- E057 功能 `213da4a`、索引 `a13be2a`。读取本地交接及 E047 后续记录，基线为 `国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html`（SHA-256 `11b001b6c68dd370a251d46f802c8c2941eb419be4db94c63d962b4954844708`）。按用户附的 Codex 版方案在 `国赛/PathLab_AI_v4_国赛版_N2_20261215.html` 的 `</body>` 前插入独立样式和脚本；N1、既有正式入口与应用未改。用户提供的两份需求原文件保留在原位，不夹带入提交。Prompt：`prompts/sessions/2026-12-15-n2-journey.{md,jsonl}`（当前 2 条，末答待落盘）。此前咨询快照 `2026-12-15-ai-innovation-rubric` 已在原工作区补至末答，未纳入本功能提交。
- 实查 N1：顶部工具实有 5 个，初次开场 `nx-opening` 计时 3270 + 530 ms；3 秒是 `nx-preview` 竞速速览 `nx-intro`。保留原层不重写。新建等距路线岛，复用内嵌奶娃，保留原品牌与导航绑定，合并首页路线入口，实验与工具默认折叠。`pathlab.journey.v1` 独立于原记录，跳站不算完成。此提交仅到入口与状态，确认和发证在后续步骤。
- AI 执行（D 盘一次性脚本）：`python -B .plj-e058/build.py`、`node .plj-e058/nav.cjs`。空层存档及旧首站加载通过；Edge 159.0.4402.55 离线 file 模式，1440×960、1366×768、390×844 首页各 4 个可点击项、无横向溢出，展开实验、夜航、辅助复盘、词典、练习舱、路线与目录跳站、未完成仍指向首站通过。未测真人使用。C01 不变，C02 入口调整，C03 保持旧反馈与访问记录分离。仅本地提交。

## E059 · 2026-12-15 八站分步、奶娃复盘与图标工具

- E058 `179a9f215cdd376ccc0854a050781431c34046f8`。同一 N2 文件，仅改新增层。首轮 `prompts/sessions/2026-12-15-n2-journey.{md,jsonl}` 补至 3 条，用户在实施中追加简化功能按钮的要求，未产生独立末答；`prompts/sessions/2026-12-15-n2-tools.{md,jsonl}` 收录追加原话、截图引用和可见回应，末答待落盘。快照未嵌入截图本体；仅去除快照元数据的行尾空格。原图显示月亮和「夜航模式」。
- AI 实查：第 1 站有 9 页与答题门槛，第 5 站有 7 章，第 6 站原生关卡另有解锁逻辑，不能把上层每步直接替换为单关。按 5/3/4/3/5/3/3/3 步分组，复用原按钮与禁用条件，保留题目、输入与反馈，双向切换视频和填表，确认复盘才点亮。首页保留一个文字主行动；辅助操作换成有名称、支持悬停和键盘提示的 SVG 按钮，夜航 / 晨光用月亮 / 太阳，不隐藏题目内容。证书展示、导出和动效在下一步。
- AI 执行 `node .plj-e058/journey.cjs`、`node .plj-e058/sizes.cjs`、`node .plj-e058/nav.cjs`（临时脚本，离线 Edge）。从首页实际点击至八站确认，逐站上一步与下一步，验证第 1 站九页、导航配对与小镇、四图选择、视频定位/调速/暂停/回看/进入填表、入门前测选项与后测报告、游戏走格与撤销、工作台选择任务进入预测、自由地图预测与固定对照、8 次点亮顺序，未见页面错误或外部请求；未声称三关通关或四任务全测。1440×960、1366×768、390×844 首页和八站入口无横向溢出，步骤操作在视口内。AI 观察后删除重复主题入口，重测工具和路线。
- C01 复用原算法；C02 分步切换与提示；C03 新增静态复盘和本人确认，不是自动能力评分。共享历史及 U01 不变，不把用户的图标偏好改记为学习 Bug；不推送。

## E060 · 2026-12-15 八站结业、离线导出与动效初版

- 上一步 `1cd2f7cae05ca1e1752b5776bd56718403df9666`。续 `prompts/sessions/2026-12-15-n2-journey`、`2026-12-15-n2-tools`。用户在本轮中继续反馈证书风格，`prompts/sessions/2026-12-15-n2-finale.{md,jsonl}` 收录原话与可见回复，前两段没有单独末答，当前末答待落盘。先记录真实的素面版本，再做插画和提前预告。
- N2 新增锁定清单、结业日期与随机四位十六进制尾号、选填姓名、手绘 PNG、横向打印和 5 束共 400 粒的三种烟花。正文按附带 D2 参数用原生 CSS/JS 实现入场、聚光、轻提示、步骤淡切、正确反馈火花等，未安装依赖。减少动态不创建烟花画布。奶娃提示保留在更多图标内。
- AI 执行 `node .plj-e058/cert.cjs`（真实提前访问锁定，另用隔离的 7 站存档夹具测试证书边界）、`node .plj-e058/journey.cjs`（实际走完八站确认）、`node .plj-e058/moving.cjs`。Edge 离线：锁定列出 8/7 站、签名重载、编号保持、Esc 回焦、导出 PNG 2048×1448、单页 A4 横向 PDF 和图像检查、烟花重播/自停及减少动态通过。实测原开场自动关闭/跳过、品牌动画 1.1s、竞速速览、估计加倍、答对 6 条短线、提示与词典，观察到同时最多一个弹窗，无页面错误 / HTTP 请求。不是实体打印或真人验收。C01 不动，C02 动效提示，C03 仅确认学习路线，未认证成绩。仅本地提交。

## E061 · 2026-12-15 晨光插画证书与结业预告

- E060 `fca3dad202e3a84b917eec1b7ffb85a2ba08a1ba` 为本轮素面证书对照。依据 `prompts/sessions/2026-12-15-n2-finale.{md,jsonl}` 的真实追加意见（非用户报错），同一 N2 新层内重绘晨光校园：自绘樱花、钟楼、湖面、纸飞机、八个路灯、毕业奶娃和终点旗。固定画面种子，屏显、PNG 和打印共用底图。首屏告知解锁条件，目录展示缺失站与局部插画；结业时逐站亮灯、盖章、烟花，可重播。未借用站外角色或图片，主题是本地学习见证，不是资格或成绩。
- AI 执行 `node .plj-e058/homecheck.cjs`、`node .plj-e058/unlock.cjs`、`node .plj-e058/cert.cjs`、`pdftoppm -png -scale-to 860 -singlefile .plj-e058/print.pdf .plj-e058/printed`。1366×768 首屏仍 4 操作；锁定清单和 390 宽预告、减少动态、九处星光时序（8 路点与旗帜）、重播和停止、姓名和编号、导出 PNG 与单页横向 PDF 通过。AI 检图发现末列站名压在学士帽上，缩窄网格、调整旗帜和人物，复验画面分离。使用独立测试存档与虚拟姓名，未覆盖任何学习者记录。C01/C02 原算法题面未改，C03 学习确认不变。只保留本地提交。

## E062 · 2026-12-15 在 N2 原生实现四种视觉反馈

- 入口和状态 `179a9f215cdd376ccc0854a050781431c34046f8` → 分步与工具 `1cd2f7cae05ca1e1752b5776bd56718403df9666` → 结业初版 `fca3dad202e3a84b917eec1b7ffb85a2ba08a1ba` → 原创插画与激励预告 `db20c8fcf5cae6b11d890720ce6988ddf5c3fe01`。本段用户追加原文为 `prompts/sessions/2026-12-15-n2-optics.{md,jsonl}`，3 条可见消息；上一段为 `2026-12-15-n2-finale`，无独立末答，本次最终回复待落盘。两段连接的 URL 分别核对为 Glass Surface、Neon Logo；另参考 Holo Card、Split Flap Text。只在 N2 独立层手写离线效果，不加载外部 React、字体或网络资源。
- 全息：证书预告、路线卡、证书边缘；玻璃：图标工具组、步骤栏、证书操作；光效：品牌与小岛路线；翻牌：真实进度、站次与步骤。AI 发现标题自动聚焦误停证书倾斜，收窄到姓名输入，复测取得非零 3D 矩阵。最初测试在关闭开场的同帧移动鼠标，关闭事件重置光效，改为等标题入场完成再测。原层和正式版不动。
- AI 执行 `node scripts/verify-national-journey.mjs`（新增可复跑脚本）、`python -B .plj-e058/asserts.py` 及 D 盘临时 `sizes.cjs`、`nav.cjs`、`shine.cjs`、`fallback.cjs`。静态旧文件逐字节还原、8 项自检、真实逐站操作与复盘确认、未集齐锁定、姓名/编号/存档与内存回退、PNG 和打印模拟、动效和减少动态通过。三尺寸检查未发现横向溢出；在已测路径未见浏览器报错、HTTP(S) 请求或多弹窗。`docs/evidence/n2-20261215/{optics-demo,graduation-demo}.webp` 为 AI 操作 Edge 的帧采样演示，非真人/赛事验收。C01 不改内核，C02 交互反馈，C03 复盘确认与激励；三链仍共用既有来源，未修改 U01。仅本地提交。
- E062 实现、AI 检查脚本与两段动图提交 `75e186467ab47b860d926279057c50dbe1d0de69`。交付 N2 SHA-256 `33638e760ce386e86897430bc5f12fa183340baee90fa94bc9993b7a2e41790c`；[检查记录、使用方式、动效来源和证据入口](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/docs/verification-national-n2-20261215.md)。归档不代表推送、正式发布或真人验收。

## E063 · 2026-12-15 把结业奖励提前打开：样张不等于发证

- 上轮 `8388e67` 后，用户以奖励卡和主标题两张截图追加要求。`prompts/sessions/2026-12-15-n2-optics.{md,jsonl}` 上轮末答已补入（4 条），`prompts/sessions/2026-12-15-n2-preview.{md,jsonl}` 当前 2 条，含用户原文、图片引用和可见回应，不内嵌图片，末答待落盘。仍在 `国赛/PathLab_AI_v4_国赛版_N2_20261215.html` 原位改新增层，基线 SHA-256 `33638e760ce386e86897430bc5f12fa183340baee90fa94bc9993b7a2e41790c`。
- 先加测试，AI 执行 `node scripts/verify-national-journey.mjs` 确认旧奖励块不是按钮（0 !== 1）。首页原四入口改为 1 主 + 3 工具 + 1 张可点预告票，锁定列表内也可预览。样张与真实证书共用插画和灯光，增添花瓣与站点依次亮起；样张无编号、日期、姓名输入、保存及打印入口，不经过签发分支。可关闭、重播、回到首个未确认站。满八站后直接打开个人学习证书，不是职业资格。
- AI 检图发现 flex 布局下样张条目自动编号均为 0，换用真实站序并增加 1–8 伪元素断言。上述脚本复跑通过：新用户键盘预览、重播、Esc 回焦、浏览器存档原文不变，已完成 2 站提示还差 6 站、回第 3 站，八站后同一入口开启原证书，PNG、打印模拟、静态降级、旧层逐字节与自检均通过。另测锁定列表预览只有一窗并回焦。C01 复用；C02 新增预告交互；C03 预览与本人确认隔离。非真人验收，未推送。

## E064 · 2026-12-15 一字一站：从标题试走整条路线

- E063 `1414b8ff97d1aa55b1a4230d850877cf6b0f1e71`。本轮 `prompts/sessions/2026-12-15-n2-preview.{md,jsonl}` 补至 3 条，正文摘要校验通过，末答待实际写入。新增 `docs/evidence/n2-20261215/home-preview.webp`：AI 在 1366×768 Edge 上采集标题、路线和零进度样张 98 帧，缩至 960×540，末帧延长，非真人使用记录。原 N2 文件原位更新，未替换正式版。
- 标题“让每一步，都有理由。”的八字映射八站，逗号停在第 4 站、句号指向 G；字形、星点、岛上连线和站牌联动，指针离开即恢复。副标题、预告票、按钮和路线标题逐字反馈；图标、弹窗、卡片、任务选择、地图和答题反馈做局部动效。只拆新层短文本，保留题干、算法和视频。支持减少动态，临时预览不写入站点状态。
- AI 检图发现通用 SVG use 动画误移树木；在 `scripts/verify-national-journey.mjs` 增加位置断言，复现失败后限定到星光并去掉位移。`node scripts/verify-national-journey.mjs` 复跑通过：标题十个字符与对应站号/终点、树木坐标、移出清理、存档、零进度及 2/8 预览、真实八次确认、完整证书、导出、打印模拟、三视口首屏、旧层及内核 8 项自检。临时 `node .plj-e063/record.cjs` 另验三个尺寸下样张无水平溢出。未见页面错误和 HTTP(S) 请求；未经真人、实机读屏或实体打印验收。C01 内核保持；C02 路线联动；C03 预告不计成绩。U01 与原链证据边界不变，未推送。
- E064 提交 `8c80a501f64a773b095e4ffe8ad62acea6387293`，N2 SHA-256 `d4fb240f845ee72aec33d528c167732feee4ff25410ff8e1f82f7772ca0ba790`。更新 [检查记录和最新动图索引](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/docs/verification-national-n2-20261215.md)，E062 的原始四入口与旧哈希作为历史保留。

## E065 · 2026-12-15 跳过不算完成，八站补齐才签发

- 上轮索引 `a7c15f8`，N2 基线 `8c80a50`。用户截图指定移除「完整 HTML 单文件版…」说明条，并要求一键重头再来、每关能跳过且八关全完成才发证。`prompts/sessions/2026-12-15-n2-preview.{md,jsonl}` 已补入上轮末答（4 条）；本轮 `prompts/sessions/2026-12-15-n2-skip.{md,jsonl}` 当前 3 条，原文 SHA 校验通过，仅记录图片引用，末答待落盘。未改正式版或 N1。
- `国赛/PathLab_AI_v4_国赛版_N2_20261215.html` 新层在启动时移除提示条和关联入口。顶栏从头再来复位本轮路线、证书及步骤，不清空原应用练习、主题或已导出文件，当前页面可撤销最近一次重开。八站底栏跳过只前进，`skipped` 不写完成时间；`current` 用于继续学习，不再决定发证。保留原来站末明确确认的完成规则。第八站有缺站只展示清单，最后补齐任一站都能签发；复习跳过不冲销先前完成。样张仍可提前预览。
- AI 执行 `node scripts/verify-national-journey.mjs`：旧版先在说明条断言失败（1 !== 0），修改后 Edge 159.0.4402.55 离线通过：八关全跳仍 0/8，重载记住跳过后的下一站，跳过第 6 站→完成 7/8 两站→只缺第 6 站→补齐后签发；另走顺序完成全链。验证重开返回首站第一页、重开后仅有样张、撤销可恢复编号、完成站跳过复习不掉进度。内核自检 8/8、N1 逐字节保护、PNG 与打印模拟通过，未见页面错误或 HTTP(S) 请求。临时 `node .plj-e065/ui.cjs` 核对 1440×960、1366×768、390×844、360×800 的首站底栏与顶栏位置，目录撤销可用。非真人、真机或实体打印验收。C01 内核不变；C02 跳关与重开；C03 补学、发证门槛；原有共享证据及 U01 不变。未推送。
- E065 本地提交 `9b35fd22ee9eb488c9777ca865be3a0a6873edc2`，N2 SHA-256 `75ded88cdf5ab3dabaee37d5b739f70669bfdcc622929bb4eebbf4feac7f1369`；[当前使用方式与复跑记录](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/docs/verification-national-n2-20261215.md)。

## E066 · 2026-12-15 首页右上角日夜切换

- E065 归档 `ec10630`，作品基线 `9b35fd2`。用户指定首页「从头再来」旁新增白天/夜航切换，其他不变。上轮 `prompts/sessions/2026-12-15-n2-skip.{md,jsonl}` 末答已补至 4 条；本轮 `prompts/sessions/2026-12-15-n2-home-theme.{md,jsonl}` 当前 2 条，含原话、截图引用和可见回应，原文 SHA 校验通过，末答待落盘。
- 仅在 `国赛/PathLab_AI_v4_国赛版_N2_20261215.html` 新层首页顶栏增加 `#plj-home-theme`。沿用原主题代理和 `pathlab-theme`，与课内按钮同步。参考 [React Bits · Shape Blur](https://www.reactbits.dev/animations/shape-blur) 的随指针局部轮廓虚焦，原生 CSS 互补遮罩和 540 ms 滑动虚实过渡，不下载外部组件，不引入依赖。窄屏下收为单图标；减少动态时瞬切。首屏 6→7 个操作，课程、重开、跳关与证书逻辑未改。
- AI 执行 `node scripts/verify-national-journey.mjs`。先在旧版复现首页无按钮，再发现首版高度与相邻按钮未对齐、320 宽越界，固定轨道行高并适配窄屏。修复后 Edge 159.0.4402.55 离线通过：320/360/390/1366/1440 宽顶栏、鼠标虚焦、空格、减少动态、重载、课内切换同步、学习存档不变；跳关补学、重开撤销、证书、PNG/打印模拟、N1 原层逐字节及 8 项内核自检通过，未观察到网页错误、HTTP(S) 请求或弹窗重叠。`docs/evidence/n2-20261215/home-theme.webp` 是 AI 离线采样的局部动图（71 张截图按实际时间编码，同帧合并），非真人或实体设备验收。C01/C02/C03 仅回归，未新增核心链、用户报错或改变 U01。未推送。
- E066 本地实现 `0fc2a070a5152342039933535ced9b86366ca2ab`，N2 SHA-256 `c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`；[操作与验证](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/docs/verification-national-n2-20261215.md)。

## E067 · 2026-12-15 N2 技术文档：用两组对照检验意图、架构与可复现性

- E066 功能 `0fc2a07`、索引 `fe1aa6c`。本次仅撰写国赛候选 N2 技术文档，未改 N1、N2、Next 工程、正式入口或参赛包。主交付 `国赛/PathLab_AI_v4_国赛版_N2_技术文档.pdf`；唯一排版源 `国赛/techdoc_20261215/src/doc.html`，同目录树保留本地素材、复算和印制脚本、输出与检查记录。PDF 28 页 A4，3,026,201 B，SHA-256 `f1517661866d4efde9dd1bb5d48fb323fa9716b2f0fb6b730f4a35d35b3a1018`；与 `out/techdoc.pdf` 逐字节相同。
- 真实可见消息 `prompts/sessions/2026-12-15-n2-techdoc{,-scope,-focus}.{md,jsonl}`：原始文档请求、截图补充 PDF 不超过 30 页且重点说明三项内容、追加评委直观阅读要求，依次为 2、2、3 条；前两段在执行中被追加，未产生单独末答，最后一段末答待落盘。`-scope` 只保存截图引用，不含图像本体；最初附带的文档提示词仍为本地用户原件。不冒充原生导出；仅去除 Markdown 展示行尾空格，含末尾空格的用户原文以 JSONL 及其 SHA-256 为准，文本摘要逐条通过。E066 `2026-12-15-n2-home-theme` 补齐真实末答至 3 条。已有其他轮的未提交改动不纳入本轮。
- 根据截图把三项核心内容集中于第 5–18 页，页眉可跳转；第 3 页开门与补学对照，第 13 页按实际选格轨迹重画，第 16 页给出加权反例；八张站卡放在第 22–25 页供复查。核实而非照抄：完整插入段 130,280 字符 / 136,618 B（只计两段正文为 130,201 字符）；按标签、换行在内的整行分区计算。92.83% 是媒体与运行包合计；页面有 URL 字面量，不能以零 URL 证明离线。N2 只直接写路线键，旧主题按钮仍会写主题键。工作台四关与国赛五张图是不同数据集。
- AI 执行（仓库根）：`python -B 国赛/techdoc_20261215/src/check.py` 两次同输出。N1 / N2 指纹匹配，原字节前段及尾段和六个受保护块相同；Python 堆优先队列独立复算五图、开门、两图竞速。关门 8 步 → 开门 4 步、起点估计均 4。另测 lens 关门图，权重 1 → 2，展开 21 → 14，路线 10 → 12。结果 `src/facts-check.txt`。N2 SHA-256 `c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`。
- AI 执行 `node scripts/verify-national-journey.mjs`（Edge 159.0.4402.55，Node 24.19.0、Playwright 1.64.1）退出 0，42.15 秒；8/8 自检、全跳、补第六站签发、顺序八站、重开撤销、预览、主题、减少动态、PNG 与打印模拟等通过，未观察到 HTTP(S)、页面或控制台错误及叠窗。另基于同脚本的补学分支做离线截图，保留首页、样张、待补与签发画面；签发示例来自隔离上下文，不是个人成绩。记录 `out/journey-test.txt`。
- AI 印制（在 `国赛/techdoc_20261215` 下）：`node src/print.cjs` 调用离线 Edge，`python -B src/finish.py` 用本机已有 pypdf 6.21.4 生成并检查 PDF（含中文字重、书签和跳转），用 Poppler `pdftoppm -png -r 110 out/techdoc.pdf preview/full` 逐页渲染并 AI 检图。试排时修正封面旗帜压标、部分页底超界、宋体加描边导致复制重字以及图内标签间距。克隆原始打印件时 pypdf 提示对象计数超过源 trailer 大小，成品严格重开并核对 xref 最大编号 + 1 = Size = 3154。28 页无内容溢出，pdfplumber 未发现越界文字，目录 10/10、118 个页内链接目标、9 个 Type0 字体子集嵌入、30 个图号（含 8 张站卡）、16 张表、关键词与三份源文件哈希回读通过。布局记录 `out/layout.json`。清理合并命令未执行，核对两个固定临时目录及其文件后以绝对路径清除本轮校样与缓存，复查均不存在。
- C01 复算，C02 回归，C03 核对完成与证书口径；非新增核心功能链、独立人类报错或真人学习效果证据。原脚本固定 `D:\竞赛` 并依赖本机已装浏览器与应用依赖。非真机、跨浏览器、实体打印或比赛提交验收；未对外发送、发布、推送。文档提交哈希在随后索引归档记录。
- E067 本地文档与复核证据提交 `3af7fd33412ecbfd96d3995d8f776a80370280af`。成品与构建副本同一 Git 对象；原站输入、正式参赛入口及其他历史工作区改动未纳入。

## E068 · 2026-12-16 N2 技术文档：单一网站、同页架构与独立复核

- 接续 E067 文档 `3af7fd3`、索引 `f122db6`。按实际用户要求与 v2 写作材料，以指定 N2 HTML 为唯一产品主体。原路径 [技术文档](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/PathLab_AI_v4_国赛版_N2_技术文档.pdf) 已更新；修改前将原 PDF 复制到 `国赛/techdoc_20261216/_backup_before_v2.pdf`，与 E067 SHA-256 一致，仅作本地回退。原网站、前一份排版工程、用户提供的提示词和参赛入口均未改动。
- 真实可见 Prompt：`prompts/sessions/2026-12-16-n2-techdoc.{md,jsonl}`，当前 4 条，含用户指令、截图引用和可见回复，未包含图片本体，不是工具全量导出；末答待落盘。补齐 `2026-12-15-n2-techdoc-focus` 至 4 条含末答；逐条核对 JSONL 文本 SHA-256，Markdown 仅去除展示行尾空白。
- 版面源、素材、验证与输出均在 `国赛/techdoc_20261216/`。保留封面插画、排版系统、双站卡、页眉导航及相同网站指纹下采集的 AI 截图。第 2–29 页页眉均为「PathLab AI · 技术文档 · N2」；移除对其他网站版本的叙述、校验和依赖。第 9–23 页连续 15 页阐明意图翻译、五层与三桥、11 条约束及 R0–R5 验证。文档提示词的禁词与前后测必备词有冲突，采用可核对的“答对题数变化 = y − x”并保持禁词零命中；提交与共用快照按事实区分。
- AI 在仓库根执行 `python -B 国赛/techdoc_20261216/src/check_n2.py`，另在文档目录复跑 `python -B src/check_n2.py`，两次输出一致（`src/facts-check.txt`）。校验单一 HTML 指纹 `c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`；5 图 + 1 开门 + 2 竞速与加权反例独立复算通过。AI 执行 `node 国赛/techdoc_20261216/src/verify_n2.cjs`，仅加载 N2，不运行跨版本检查；Edge 159.0.4402.55 离线 47.40 s、exit 0、内核 8/8，五档顶栏、三档首页、顺学、跳关补学、重启撤销、样张、证书、减少动态、导出和打印模拟通过；未见 HTTP(S) 请求、页面或控制台错误或弹窗重叠。见 `out/verify_n2.txt`。
- AI 在文档目录执行 `node src/print.cjs`、`python -B src/build_check.py`（本机 pypdf、pdfplumber 与 lxml 排版工具），`pdftoppm -r 110 -png out/techdoc.pdf preview/full` 后逐页检图。试排修正第 3、20、25 页下边界，校正目录标题匹配方式并统一附录 B 的章节名。pypdf 克隆时出现源对象计数提示，最终严格读回核对 `/Size` 与 xref 最大编号 + 1 均为 3801。29 页 A4，目录 10/10，203 个内部链接目标、9 个字体子集、31 图、19 表、8 张站卡通过，禁词 0 命中，页内无越界。成品 3,254,504 B，SHA-256 `f1f07d54d0a333dad6eb18c60252b8170238110c68ab4807f07d77453ac68d0b`；详见 `out/layout.json` 与 `out/qa.txt`。本次缓存、预览图和临时脚本已清理。
- C01 内核复算，C02 交互回归，C03 复核跳过、补学和签发条件。无新增产品功能或独立人类报错链；不是真人学习、真机读屏、跨浏览器、实体打印或最终参赛验收。仅本地提交，不推送。其余工作区改动未纳入。
- E068 技术文档、N2 单文件复核脚本与证据提交 `f307580394569c8c9302a56c1ea621f06bd5a884`；交付文件与构建副本同一 Git 对象。

## E069 · 2026-12-16 八站实景导览：从页面问题到可复核的操作结果

- 接续 E068 `f307580`、`a3e7afa`。作者要求给八站补真实网站截图、理顺文档、让不熟悉算法的评委也能读懂。真实可见消息 `prompts/sessions/2026-12-16-n2-station-guide.{md,jsonl}` 已核验 4 条，末答待落盘；上一轮 `2026-12-16-n2-techdoc` 已补齐 5 条含末答。按真实消息提取，非工具全量导出；仅去掉 Markdown 行尾空格，原文和摘要在 JSONL 中核对。
- 成品 [技术文档](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/PathLab_AI_v4_国赛版_N2_技术文档.pdf) 与 `国赛/techdoc_20261216/out/techdoc.pdf` 同字节：30 页 A4、5,279,557 B、SHA-256 `96aa8e6bd22ee253ed91ded6880b881b397d5dfde25a9e88d7b46922ff2bd8ec`。E068 PDF 更新前在同一文档目录备份为 `_backup_before_station_guide.pdf`，仅本地回退。网站 SHA-256 仍为 `c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`，未改变应用、其他网站或正式入口。
- `src/doc.html` 将两站一页调整为第 4–11 页一站一页。第 2 页可从站名、问题和页码直接进入对应截图，各站按“先看哪里、动手试试、读懂结果”讲解实数。第 10 页额外展示同次预测提交后的反馈。三项技术重点安排在第 12–26 页，共 15 页；合并阅读索引、创新与界面材料、术语图例及卷末信息，避免突破 30 页。保留章节跳转与仅 N2 的页眉和内容。
- AI 执行（以下目录 `国赛/techdoc_20261216`）：`node src/capture_stations.cjs` 用 Edge 159.0.4402.55、独立离线环境、减少动态与 1.5 倍像素倍率逐站真实点击、填表、预测、比较和回放。初次试采发现游戏地图障碍不在预想位置，改走可通行的下侧 8 步；自由实验的步数节点是说明文字，改点真实单步按钮，断言 9/9 回放完成。最终 8 站 + 1 个反馈局部通过，未见页面报错或 HTTP(S) 请求；[截图清单](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261216/out/station-shots.json) 保留站号、步骤、视口、裁剪范围、SHA-256 和核对文本。第 8 站擦掉 (4,0) 一格墙后，路线从 20 步变为 8 步，BFS 展开 56→32，A* 展开 35→8。实测为 AI 演示，不是参赛者成绩。
- AI 执行 `node src/print.cjs --proof` 后修正图文页和附录末尾越界；`node src/print.cjs`、`python -B src/build_check.py`、`pdftoppm -r 110 -png out/techdoc.pdf preview/page` 后逐页检图，回读确认 9 张新截屏像素与源图相同、306 个内部链接目标有效、31 图、19 表、9 字体子集、禁词 0、无正文越界。pypdf 克隆时报告对象数超过源 trailer 的提示，成品严格重开确认 Size 与最大编号加一均为 4055。见 `out/layout.json` 和 `out/qa.txt`。本轮试采、检查图与缓存已清理，不删源图与备份。
- C01：`python -B src/check_n2.py` 复算结果与 `src/facts-check.txt` 一致。C02：实走八站及选格和回放。C03：抽查真实预测反馈与单格对照，不是新增独立用户报错链。文档中的完整路线行为回归仍引用同指纹 E068 的 `out/verify_n2.txt`，本次未重跑该全套或做真人、真机、实体打印测试。只做本地提交，未推送或对外提交。
- E069 八站图解、原始截图与验证记录提交 `e3f36b925a6f0e25becfbc9e9d2469114260e42d`。交付 PDF 与构建副本同一 Git 对象。

## E070 · 2026-12-17 N2 技术文档：三项技术重点与可复跑反例

- 接续 E069 `e3f36b9`、`19566ef`。作者要求强调上下文与 Prompt、生成代码的架构与约束、可复现性论证，提供技术栈建议截图，并保留八站。真实可见消息 `prompts/sessions/2026-12-17-n2-core-review.{md,jsonl}` 共 4 条，含截图引用而非图像本体，末答待落盘。上一轮 `2026-12-16-n2-station-guide` 补到 5 条含末答。JSONL 逐条核验文本 SHA-256；Markdown 仅去行尾空格，非工具全量导出。
- [成品 PDF](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/PathLab_AI_v4_国赛版_N2_技术文档.pdf) 30 页 A4，5,291,142 B，SHA-256 `e9f93c4cb835d4da3eeb2805d404d579fe396d9d92b32d32e1dbfe2078c5eeae`。更新前在 `国赛/techdoc_20261216/_backup_before_core_20261217.pdf` 留本地备份，与 E069 同指纹。网站 `c92ef5b6…ff3ad`、Next 工程、正式入口及其他历史改动未变。
- 同一排版源 `国赛/techdoc_20261216/src/doc.html`：封面、目录、速览可直达 12、18、23 页。15 页核心采用分章色、加粗大标题、进度与案例交叉链接；第 15、20、27 页串起口语、执行条件与补学画面。核对 N2 第 2101、2144 行、`PathLab-AI/package.json`、`src/standalone.tsx`、`src/app/page.tsx`，说明 React + 原生 JavaScript/CSS、Next.js 工程入口、Node.js/Playwright 与 Python 复核工具的不同职责，不把推荐清单当安装清单。
- AI 执行（下列命令在 `国赛/techdoc_20261216`）：`node src/verify_n2.cjs`，Edge 159.0.4402.55 离线，44.32 s、exit 0。网站内核 8/8，重开撤销、全跳、缺第六站补学和顺学签发、样张隔离、日夜主题、减少动态、PNG 与打印模拟等通过；无意外 HTTP(S)、报错或弹窗叠加。新增负对照只在内存副本把开门预期 4 改为 5，计算仍为 4，仅该项不符；未改动输入复测 8/8。`python -B src/check_n2.py` 两次结果一致，独立复算 5 选格、1 开门、2 竞速与加权算例；第 8 次选格首次分歧，候选相同，普通 A* 选 (0,4)，加权选 (4,4)。见 `src/facts-check.txt`、`out/verify_n2.txt`。
- `node src/print.cjs --proof` 试排后 `node src/print.cjs`、`python -B src/build_check.py`、`pdftoppm -r 110 -png out/techdoc.pdf preview/page`，AI 逐页检图。30 页、332 个内部链接、31 图、19 表、9 嵌入字体、9 张站图像素一致，三章标题字号、技术职责、对照输出与禁词通过。第 4–11 页和第 27–30 页除页脚日期外文本不变。pypdf 克隆时提示对象计数高于打印源 trailer，成品严格重开核对 Size 与最大编号加一同为 4118。记录 `out/layout.json`、`out/qa.txt`。本轮检查图和临时目录已清理。
- C01 内核与加权分歧复算，C02 离线交互回归，C03 核验预览、跳过、补学和发证条件；不新增产品功能或人类报错链。未做人类学习实验、真机和实体打印验收，未推送或发布。
- E070 重点三章、独立复算和对照验证提交 `619161aecbccda0d052d5547f43206a82f6c6f3e`。交付与构建 PDF 同一 Git 对象。

## E071 · 2026-12-17 国赛 N2：README、轻量包与含演示视频的完整包

- 接续 E070 `9d5f915`。按作者本轮请求在 [README](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/README.md) 首屏列出两个本地 ZIP 和解压入口。以 8 步的两种搜索和自由实验擦墙对照串起 10 分钟复核路径，另附实景八站、依赖、环境模板和检查边界。第 4 站教学片原本内嵌，两包均保留；差别是独立的 6 分钟演示与工程材料。纠正参考稿中两个容易误读的点：`pathlab.journey.v1` 是路线层的键，不是全站所有存储；工程构建不等于重建 N2。未改作品、PDF、视频、Next 工程或既有正式入口。
- 本地文档及指纹提交 `9716d003b87dcaa9287834396bc7566333911008`。真实 [Prompt](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/prompts/sessions/2026-12-17-n2-readme-packages.md) 与同名 JSONL 由 `scripts/Export-PromptSnapshot.ps1` 按唯一前缀提取，4 条可见文字，末答待下一轮补齐；Markdown 只去除空元数据行的行尾空格。上一轮 `2026-12-17-national-prompt-history` 只刷新本地快照至 5 条含末答，不夹带提交。两轮逐条校对文本 SHA-256。
- Python `zipfile` 按选定文件打包到 `国赛/releases/`，标记 UTF-8 中文文件名。A `PathLab-AI-N2-minimal-html-20261215.zip`：5,116,368 字节，3 项（单文件、同名校验、30 秒上手）；B `PathLab-AI-N2-full-20261215.zip`：282,876,939 字节，129 项（含 `00-打开作品.html`、包内版 README、同一作品、PDF、视频、10 张配图、源码、测试基准、锁文件、复算脚本及 128 个文件的校验清单）。包内指南直接链接已解压的原件，不让 ZIP 间接引用自身哈希。完整指纹保存在 [SHA256SUMS.txt](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/releases/SHA256SUMS.txt)，ZIP 与原始 MP4 仅本地保留，不加入 Git。按白名单排除私有配置、个人 Prompt、缓存、依赖目录和其他作品版本。
- AI 执行：用 `Get-FileHash .\*.zip -Algorithm SHA256`、Python `ZipFile.testzip()`、逐项 SHA-256 与实际解压核对两包。三份 HTML 字节一致（`c92ef5b6…ff3ad`）；pypdf 严格重开确认 PDF 30 页。复核 9 张站图的指纹和 1 张首页图、12 项直接依赖与锁、8 个模板变量。Markdown 本地渲染和离线入口各检查 10 张图，根页 73 个链接及图像目标、包内入口 71 个均有效；在桌面 Edge 模拟 1366、1024、390 宽检查页面边界，点入口进入课程并播放演示、跳转到 215 秒。FFmpeg 读取实际流后对包内 MP4 完整解码音视频，360 秒、1080p30、H.264 High / AAC 立体声，未替换原件。未进行逐帧隐私审核。
- 工程预装首次 `run check` 168/171：打包筛选漏了 `docs/evidence/stage-2-bfs.json`、`stage-3-comparison.json` 且包内 README 尚未就位。补入两份原始基准和真实 PowerShell 命令后复测。独立解压成品 B，在已备 npm 缓存、无 `node_modules` 和私有环境文件的副本执行 `.\scripts\Invoke-ProjectNpm.ps1 ci`（离线 13.17 s，ESLint 9 弃用警告）、`.\scripts\Invoke-ProjectNpm.ps1 run check`（10.11 s，类型、静态检查与 171/171 测试通过）。仓库 `PathLab-AI/` 下另跑 `node --experimental-strip-types --test tests/contracts.test.mjs` 22/22，通过 README 真实命令检查。仅检查 dev 参数，后台服务启动核验受限，未验收开发服务器 HTTP。
- C01：包内 `python -B 国赛/techdoc_20261216/src/check_n2.py` 输出与 `facts-check.txt` 逐行一致。C02：A 解压后离线点 S、G、猜步，实走八站入口与第 4 站媒体；B 解压后 `node 国赛/techdoc_20261216/src/verify_n2.cjs` 在 Edge 159.0.4402.55 离线通过（44.57 s），跳过、补学、签发和 8/8 自检通过，内存改错预期能检出 1 项异常，恢复 8/8。C03：最初抽查在对照文字更新前读取，调整测试为等待真实结果；仅擦 `(4,0)` 复现路线 20→8、BFS 56→32、A* 35→8。以上是 AI 复核，未增加独立用户报错链或真人学习验收，原链共享证据边界不变。
- 只读核对公开 Release 列表未发现 N2 对应资产。未推送、上传或变更权限，不把本地链接作为评审可访问的证明；发布前另核素材和隐私、上传经确认的附件并替换/验证公网链接。临时图片、构建副本、解压验证目录、测试依赖与缓存文件均已清理；本轮 `.cache/readme-n2-1217/` 空目录受清理策略限制保留。未处理其他历史变动。

## E072 · 2026-12-17 国赛 Git 提交日志总结与逐条核对

- 交付：[评审总结](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/Git提交日志总结_20261217.md)与[逐条明细](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/Git提交日志明细_20261217.md)。以作者提供的 Git 说明和要求截图为依据，固定到 `a89ecb152a9145f0662294f4d13aba1c3b34c369`。该提交纳入了统计到 `603383b` 的前一份 121 条总结，本次覆盖 122 条，不把本轮归档算入自身。未改旧稿或历史提交。
- 核对差异：首次出现 `PathLab-AI/src/` 是第 6 条，第 4 条是规格验证索引；57 个标题提到 E 号，51 个使用 `(eNNN)`。`f30a831` 只改发布记录，README 在 `b0f096e` 更新。明细的中文说明和关联栏是阅读索引，保留原题及例外，不把文档或一次授权拆算为多次人类引导。
- AI 执行：`git fsck --full --no-dangling --no-progress a89ecb1` 退出 0；从 `git log --reverse --topo-order --root --numstat -M50%` 取数，另用 `git log --shortstat` 和 Python 逐条核对哈希、日期、标题及文件数，122/122 一致。核对 4 个标签、60 个选列快照名、N2 页面 9 次改动、正式 HTML、N2 HTML、技术 PDF 和两个本地 ZIP 的 SHA-256。`ConvertFrom-Markdown` 解析两份交付物，18 张表、73 处链接，含 16 次章节跳转、14 个不同目标，均可定位。
- 统计时本地 `origin/main` 为 `c9be8fa`，`git rev-list --left-right --count c9be8fa...a89ecb1` 为 0 / 42。未读取实时远端、推送、更改权限或替评审确认访问；未动既有 N1 未暂存删除、网站、交付包及其他历史改动。C01、C02、C03 沿用原实现与验证记录，共享轮不重复计数，U01 独立。本轮没有重跑产品或新增人工验收。
- 真实快照：`prompts/sessions/2026-12-17-national-git-history.{md,jsonl}`。`scripts/Export-PromptSnapshot.ps1` 按附件标题开头的唯一前缀提取 4 条可见消息；末答待下一轮实际落盘再补。E071 的 `2026-12-17-n2-readme-packages` 已在本地补到 5 条含末答，既有 4 条逐条未变。两轮均复算正文 SHA-256；Markdown 只整理空元数据行尾空格和换行。本轮含本机附件路径的原始导出及上轮补件均仅本地保留，本提交只收录下列脱敏摘录。

**本轮可见文字摘录（按源行排序）**　以下保留作者请求正文和已落盘的三条 AI 进展原话。省去文件包装、设备路径、附件标记和图片，不是原生全量导出。附件为根目录 `Git提交历史总结与顶级提示词_20261217.md` 与 Git 托管及提交要求截图。

> **用户 · L10**　专家，按照提示词和图片的要求帮我把git提交日志总结，放在国赛文件里面，
>
> **AI · L25**　我会按截图里的评审要求核对真实 Git 历史，把阶段总结、逐条提交清单和抽查方法放进 `D:\竞赛\国赛`。附件里的统计截止到较早的提交，我会重新计算，并把本地记录和评审实际能访问的范围分开说明。
>
> **AI · L135**　核对后发现，附件有两处需要更正：应用源码首次出现于第 6 条提交，不是第 4 条；57 条标题提到演进编号，其中 51 条使用了 `(eNNN)` 格式。我会在总结里区分这两种统计，并用“跳过第 6 站后能否领证”串起需求、实现和验证，方便评审抽查。
>
> **AI · L253**　两份文档已放进 `国赛`。我逐条比对了 122 条记录的哈希、日期、原始标题和文件数，也检查了 73 个链接。核对时还发现，N1 改进版在 Git 里有记录，但工作区显示为未暂存删除；我会保留这个状态，只提交本次文档和留证。

## E073 · 2026-12-17 国赛 N2 材料总装、评审副本与独立复核

- 以 `68733768cd782dd70075dbddb7939f2a471756f8`（123 条、截至 E072）为整理基线。按用户提供的目录图和总装要求，在 `国赛/国赛提交包-20261217/` 新建 01–09、提交压缩包、入口、说明和校验资料。导航与复核脚本提交 `d644be0d391036d08d50a5ca7cc217d78ce7ae7a`；仅 N2 为当前作品，`00-正式参赛入口.md`、根 README、原 HTML / PDF / MP4 / 两个 ZIP、原始 Prompt 和技术文档目录未改。`.gitignore` 只为本包排除重复源文件、原始会话拍屏、历史副本与大件；本地完整目录和 Git 索引不是同一交付视图，不能只靠当前 Git 文件还原整包。
- 本机 373 个文件；`提交压缩包/PathLab-AI-N2-评审材料-20261217.zip` 为 25,359,125 B / 210 项，SHA-256 `6d8d9ffb1fbfca2f276c4cfcf6a80176151f18304e69488756bcb5ac935d1f9e`。本机 07 内一份独立演示，评审 ZIP 需另配 MP4，不嵌套旧 ZIP、内部原始对话和历史大件。原始包相对位置 `../releases/`。发布和评审权限未核，未 push、未发布、未代交。
- AI 执行：`python -B 09-核验与边界/verify.py` 在新包和独立解压目录均通过，清单与摘要逐项匹配、22 份阅读文档的目标分别 590 / 588。临时 `node .n2-assembly-20261217/layout.cjs` 在 Edge 离线查看 7 页 × 5 个视口，N2 实际可进入；Python `ZipFile.testzip()` 和逐项解压字节比对通过。pypdf 严格重开 30 页 A4，FFmpeg 全音视频解码 exit 0，360 s、1080p30、10800 帧。视频 ≥2 分钟真实协同、隐私、授权、官网要求和真人真机验收仍待核。见 [最终校验回执](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/国赛提交包-20261217/最终校验回执.json) 与 [文件清单](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/国赛提交包-20261217/manifest.json)。
- 隔离工程 `npm ci --offline --ignore-scripts`，`./scripts/Invoke-ProjectNpm.ps1 run check` 初版因本次只提取工程时漏放父目录 README 而 170/171，补入包内适配版后 171/171，应用目录 `node --experimental-strip-types --test tests/contracts.test.mjs` 22/22 为子集，未改工程或测试。`python -B 04-源码与演进/复现脚本/check_n2.py` 两次与原脚本及独立解压副本结果相同；`node 04-源码与演进/复现脚本/verify_n2.cjs` 39.82 s，内核 8/8，改开门预期 4→5 仅 1 项异常，恢复 8/8。C01 复算，C02 交互回归，C03 跳过、补学和签发回归，非新增网站功能或独立作者报错。未将访问、自报完成当作掌握。
- 旧 `scripts/verify-national-journey.mjs` 缺 N1 改进版工作树底稿；从 Git 只读核对，原未暂存删除保留。插入量实为 136,618 B，移除后逐字节还原，六块相同；J1 不可一键重建。`node 国赛/Prompt历史快照_20261217/92-核验/verify-prompt-history.mjs --negative-control` 前 8 项过，第 9 项缺件退出 1。按 SHA 找回 15 张移位照片的现址，2 份提示词原件缺失。独立比对 43 条引文及一字负对照成功，H1/H2/H3 不等于三次作者报错；D1、X1、U01 不重复计数。4 轮独立末答和 14 张指定拍屏仍待补。详见 [缺项与下一步](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/国赛提交包-20261217/09-核验与边界/缺项清单.md)。
- `scripts/Export-PromptSnapshot.ps1` 真实提取 `prompts/sessions/2026-12-17-n2-assembly.{md,jsonl}`，4 条正文散列已复核；本次末答待实际落盘后补。上一轮 E072 另提 `2026-12-17-national-git-history-supplement.{md,jsonl}`，5 条含末答，前 4 条正文与原轮逐一相同，旧快照不覆盖。两份原始记录仅本地留存；以下摘录保留本轮用户正文和 AI 可见进展，省去附件包装、盘符和设备路径，非全量原生导出。

> **用户 · L10**　专家，包括按照这个提示词和图片的内容，把我国赛N2版本所有的文件全部整理到一个文件夹中，
>
> **AI · L40**　我会在 `国赛\国赛提交包-20261217` 新建整理包，保留原件。刚核到仓库已经推进到 E072，比提示词记录的 E071 更新；我会按实际提交补齐索引，并把历史版本和当前 N2 入口分开。
>
> **AI · L138**　N2 原件和两个旧 ZIP 里的网页逐字节一致，PDF 是 30 页，6 分钟视频也已完整解码。另发现原 Prompt 校验脚本在第 9 项报错：15 张照片已在新位置按哈希找回，但还缺两份提示词原件。我会把这两项缺口和 14 张待补拍屏分开列出，不沿用旧的“11/11 通过”。
>
> **AI · L309**　整理包已经能从首页打开 N2。隔离工程第一次测试跑出 170/171，原因是整理时漏放了测试依赖的 README。我已按包内路径补齐，原测试未改，复跑 171/171 通过。接下来会把评审 ZIP 解压到独立目录，检查它离开原仓库后还能否使用。

## E074 · 2026-12-17 N2 核心参赛副本、作品介绍与协同复现

- 按用户连续纠正：保留核心有用材料，删除的是新参赛副本中不需要的工程和调试内容，不删内部底稿。新目录 `国赛/N2核心参赛材料-20261217/`：入口、根 README、01–07，共 21 项。ZIP `国赛/releases/PathLab-AI-N2-核心参赛包-20261217.zip`，182,232,984 B，SHA-256 `f48354516b9e468099eb0e4a08e64b38b7e7aa79db2f1dd0e8d3c7f6828c4c16`；含 MP4 一份，无内嵌 ZIP。视频和 ZIP 只在本机，直接取 Git 不含视频。HTML、技术 PDF、十张图片均与已跟踪原件为同一对象。完整网站源码即单文件；只多带一份直接复算脚本。未复制 Next 工程、测试夹具、调试构建脚本、历史大件、审核表或个人底稿。
- [作品介绍](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/N2核心参赛材料-20261217/01-作品介绍/PathLab-AI-N2-作品介绍.pdf) 与包外排版源 `国赛/N2作品介绍源稿-20261217/` 提交 `762be5ff84f9db7d63f5af6781dc27f288daf4c6`；核心导航、对话与复现指南提交 `c1c7eaff2e0a7d89387087a70cc1691fa982e58f`。以用户给的旧 12 页介绍为结构参考，N2 重写。AI 离线执行 `node 国赛/N2作品介绍源稿-20261217/print.cjs --proof` 与正式输出；pypdf 严格重开 12 页 A4、13 张实景、67 个内部跳转。PDFium 逐页渲染同校样，无页面溢出；第 9 页依据实际地图复算两条路径。原技术 PDF 仍为 30 页 / 332 个内部跳转。
- 2.1：[7 轮网站输入与 15 条回复](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/N2核心参赛材料-20261217/05-开发证据/Prompt历史快照.html)。原选编四个断点并非四个已存在却未复制的末答：同一会话的 journey、tools、finale、optics 连续追加，L1012 统一答复；另一个文档会话的 techdoc、scope、focus 在 L574 统一答复，文档链不计入三条。预览、跳过、主题分别有 L1262、L1415、L1535。原记录不改。作者限定、设计返工、E036 真实教学纠正与 AI 自测分开。14 个拍屏槽位为内部计划而非截图规则的独立硬指标；未造图。旧版 2 个额外提示词按工作区、1485 个 Git blob 和 22 个 ZIP 的尺寸索引均未检出，不声称修复旧校验器。旧包另有三个内部提示词副本不在当前目录，原文件摘要均匹配，未回填或覆盖。新包独立校验 22 条均逐条匹配，负对照替换一字会拒绝。
- 2.2：README 给出 10 分钟路径和可选工程环境，核过 12 项直接依赖及锁文件、8 个模板变量，未读取私有配置。C01 复算五选格、开门、两竞速、加权反例，与原结果逐行一致。C02 复测预测、界面和单格对照。C03 复测全跳、漏第六站补学、签发与撤销；没有把自报进度视为掌握。AI 执行 `node .n2-core-1217/capture.cjs`，沿用技术文档验证器，仅调整路径与采帧，Edge 159，45.49 s，内核 8/8、负对照检出 1 项、恢复 8/8。`node .n2-core-1217/check.cjs` 在独立解压目录测试四个阅读页五档视口，点开 N2、实际预测、单格对照 20→8 / 56→32 / 35→8。临时脚本清理，保留[结果](evidence/n2-review-20261217/离线复测.txt)。
- 2.3：原 MP4 04:00 至片尾包含标题与片尾，不以时长推定净内容。保留原片。参赛副本在 05:56–06:56 加入跳过/发证复现，取作者 L1269、AI L1281、提交 9b35fd2 的代码、五张现场离线复测图、AI L1365，以及本地合成的无语音配乐；树木位移讨论标为复演。FFmpeg `-xerror -i <MP4> -map 0:v:0 -map 0:a:0 -f null -` 退出 0，420 秒、12600 帧、1080p30/H.264 High/AAC。章节 04:00 起；抽查画面，不代替逐帧隐私审核、本人听审或官方时长判定。
- [内部回执](evidence/n2-review-20261217/复核.json)，仓库根 `python -B scripts/verify-n2-core-20261217.py`（需 pypdf）：白名单 21 项、91 个本地导航/图像目标、9 次真实网页提交、逐条来源和 ZIP CRC/字节一致。未改既有正式入口、作品或旧材料，未查远端、未推送、未改权限、未代交；评审访问和素材授权待本人核对。
- 前一轮 `2026-12-17-n2-assembly` 已补至 L436 共 5 条含末答。连续输入通过 `scripts/Export-PromptSnapshot.ps1` 以真实前缀留存到 `prompts/sessions/2026-12-17-n2-{core-package,overview,review-scope,core-only,rubric-confirm}.{md,jsonl}`。本轮统一末答待下一轮落盘后补。下方为当前可见文本摘录，不含附件包装、批注载荷、路径或图片，非工具全量导出。原始导出仅留本地。

> **用户 · L443**　专家，我觉得参赛包里面的内容有一些东西，根本没有必要提交，帮我重新整理优化，看懂要求与规则还要考察点，同时这个风险帮我补充填补，参赛包里你只需要整理核心并且有用的东西
>
> **用户 · L459**　然后帮我为我最新N2版本HTML网站做一个类似于这样的介绍文档，当然必须完美完整
>
> **AI · L464**　我会把评审包和内部归档分开处理，再对照你给的旧版 PDF，给 N2 单独做一份作品介绍。截图要求的是三条可追溯的核心迭代链，并没有规定必须交 14 张拍屏。我会先核对连续对话和真实修复记录，能用原始证据补齐的就补齐，不把 AI 自测写成你报的 Bug。
>
> **用户 · L512**　评审包和内部归档可以分开处理，但我是觉得参赛包里面切没必要提交的东西就不必展示
>
> **AI · L517**　明白。评审打开文件夹就能看到作品、介绍、技术文档、视频、README 和开发证据，不再经过一个材料导航站。评分对照、缺项清单、历史底稿、校验回执和编辑源稿都留在内部，介绍文档也只讲 N2 的使用和价值。
>
> **用户 · L528**　不是这些东西你可以全部保留，我是觉得有一些无用的代码等各种内容就没有必要在参赛包里存在
>
> **AI · L533**　明白，保留有用的导航、介绍、截图、源码和开发证据。精简的重点是把重复工程、过期脚本、测试夹具、缓存和内部检查文件从参赛副本里拿掉，不删原件，也不改 N2 网站本身。
>
> **用户 · L549**　对的把所有核心重要等部分保留，你要看懂提交作品要求以及评审标准
>
> **AI · L594**　我在核对视频时发现一处实质风险：片头把 04:00–06:00 标为 AI 协同，但约 04:02 才进入对话，05:56 已经是片尾，中间还穿插了功能画面。我会保留原片，在参赛副本里补一段真实的 Prompt、代码修改和复测演示，并标明这是根据开发记录做的复现。
>
> **AI · L802**　N2 作品介绍已做成 12 页 PDF，包含八站实景和两组可复算的对照实验。开发证据也核清了：此前标作缺末答的四次输入，分别能追到网站和文档的后续统一答复。参赛包会按真实对话顺序呈现网站三条迭代，不再把内部补拍清单当成提交要求。

## E075 · 2026-12-18 N2 仓库整理、复现与 GitHub 交付

- 基线 `25d1aa8`（128 次提交），当时 GitHub `main` 为 `c9be8fa`，本地领先 48 次。保留原提交与日期；E074 以前的归档链接指向[当时的文件树](https://github.com/ljqzs08/PathLab-AI/tree/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72)。N2 网页保留原路径与 9 次提交，字节未改。旧工程导出物、N1、重复评审副本、旧打包/排版工具及历史素材退出当前索引，不清除历史、素材或本机证据。工程本体、测试及其读取的两个 JSON 都保留。原有未提交快照未并入。
- 对话：本地 `prompts/sessions/2026-12-18-n2-github.{md,jsonl}`，用 `scripts/Export-PromptSnapshot.ps1` 取当前会话真实可见文字。以下原文仅去除附件包装、设备路径和首尾空白；图片和工具载荷不在文字导出内。上一轮 `2026-12-17-n2-rubric-confirm` 补齐末答共 4 条。本轮最后答复须待落盘后补。

> **用户 · L10**　请作为代码与仓库整理专家，检查并整理 N2 的参赛材料及其 Git 相关内容，按规范提交到我 GitHub 账户 https\://github.com/ljqzs08。全面优化 PathLab_AI 仓库：在不破坏核心功能的前提下，清理无用代码、缓存文件、临时文件及冗余解释/说明文件，保留核心功能、关键代码、必要配置和重要文档；调整目录结构与文件命名，使仓库更清晰、精简、易维护。README 参考 https\://github.com/ultralytics/ultralytics 的视觉与信息组织风格，保持并强化项目原有逻辑思路，突出项目定位、核心亮点、功能结构、成果展示与使用路径，确保重点得当、逻辑清晰、审美统一。
>
> **AI · L13**　我先核对 N2 实物、Git 历史和 GitHub 上的目标仓库，再确定哪些内容可以移出评审入口、哪些必须保留。整理后会从干净检出验证复现路径，并在推送前检查历史里是否有不宜公开的内容。
>
> **AI · L163**　已确认目标是你现有的公开仓库 `ljqzs08/PathLab-AI`，本地比远端多 48 次提交，能保留原历史直接快进。旧 README 链接的是本机压缩包，还把演示写成了 6 分钟；核验通过的 N2 核心包实际有 21 个文件，演示为 7 分钟。我会把完整包放到 GitHub Release，仓库首页直接提供单文件体验、两份 PDF 和开发证据。
>
> **AI · L407**　清理后的独立副本已通过 171 项工程测试和 N2 八站离线回归。我还实际擦掉了第 8 站的那格墙，确认路线从 20 步变成 8 步。旧备份、重复材料和调试脚本已从当前版本移出，原文件和历史提交仍可追溯。README 会用这组实测结果解释“少查”和“少走”的区别。

- 参赛包：AI 执行 `python -B scripts/verify-n2-core-20261217.py`（E074 本地完整档案，需 pypdf）。ZIP 21 件与本地逐字节一致，CRC、91 个目标、7 次输入和 15 条回复及摘要通过，负对照拒绝改字；PDF 12 / 30 页、67 / 332 个内链，逐页渲染缩略图检查。FFmpeg `-xerror -i <MP4> -map 0:v:0 -map 0:a:0 -f null -` 退出 0，时长 420 秒、1080p；抽帧不是逐帧审查或真人听审。[可展开的三条网站迭代](../prompts/README.md)与[原工程链口径](progress-status.md)分列。
- 复现：Windows tar 解包中文名报错，改为 `git archive --format=zip` 和 Python `zipfile` 解压，在独立目录从锁文件与本地 npm 缓存安装，未复用 node_modules。AI 执行 `scripts/Invoke-ProjectNpm.ps1 ci --offline`（354 包；ESLint 9.39.5 有弃用提示）和 `run check`：类型、lint、171/171 测试通过。`python -B 国赛/techdoc_20261216/src/check_n2.py` 复算通过；`node 国赛/techdoc_20261216/src/verify_n2.cjs`：Edge 159 离线 44.00 s，八站顺行、全跳、跳 6 补学、重开撤销、预览、主题、导出均通过；8/8 → 故意错 1 项能检出 → 恢复 8/8，无意外 HTTP(S) 或浏览器报错。
- 八站图解：以 E074 采集脚本临时副本在干净目录实际操作。第 5 站首次只等待说明容器，文本尚未更新便断言失败；改为等待目标文字再执行相同断言，8 站与 1 个反馈细节全过。读取第 8 站操作前后各 63 格，差异只有 `(4,0)`；最短路 20→8，BFS 展开 56→32，A* 展开 35→8。只是 AI 操作，不代表真人验收或官网提交。
- 仓库整理提交 `243e816434c7dcf38cfad2b152b2c4ab091beaad`。README 改用可下载的单文件、完整包和独立视频，保留原作口号，首页插图来自 N2 实际页面；两张 9×7 地图依据浏览器读回的格子重绘并单独算路。引用 [N2 复现入口](../README.md#quickstart) 与[站点实测索引](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261216/out/station-shots.json)。GitHub Markdown API 渲染返回的正文用本地样式在 Edge 980 / 390 像素检查：5 图可读，3 表无横向溢出，2 处折叠；不视为真机验收。`git diff --cached --check`、本地链接和固定提交目标核对通过。主树 906 → 164 文件，139,861,979 → 31,197,706 字节（未压缩文件之和，非历史对象体积）。
- 本次发布范围只含原仓库 `ljqzs08/PathLab-AI`、N2 与校验附件；以远端 `main`、实际 Release 和附件验证为准。历史提交不重写，原有提交元数据和当时的设备路径痕迹仍可在历史版本看到。当前对话展示去除设备路径和附件载荷，私有配置、原始会话目录与本地缓存不列入当前交付树。
- 主页与实测图提交 `21cd42d96d0a85392801a30001b70b20a84840d9`，标记为 [n2-20261218](https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261218)。审核日志写入前的主树统计见上；发布标签实际为 164 项 / 31,198,825 字节。`git push` 快进至该版本后，匿名 GitHub API 逐项比对文件对象与大小、逐页比对 130 个提交 ID 和顺序。网页版本列表 9/9、README、两张插图、两份 PDF 和对话页面均匿名读回。Release 草稿使用临时下载路径，发布后另核对固定 URL；四件附件 SHA-256 与服务器摘要及匿名读回一致。HTML、校验表整份读取；视频和 ZIP 改为按范围完整读取、逐段比对再算全文件摘要，重复慢连接已停止。未更改仓库访问权限或旧标签，未代交赛事平台。

## E076 · 2026-12-18 网站历史保全与可复跑的来源核验

- 真实追加输入：`prompts/sessions/2026-12-18-n2-history`、`2026-12-18-n2-traceability` 的 Markdown / JSONL（本地原件）。连续追加不重复算独立最终答复，最后一轮末答待持久化后补。以下为当轮已落盘的可见文字。

> **用户 · L700**　但你要保证这个主要的Git历史和网站历史版本在
>
> **AI · L705**　都在。刚才是快进推送，没有压缩或改写历史；GitHub 上已经能查到 N2 的 9 次网页提交。我会再逐条比对整理前的 128 个提交和各版网页，补一个能直接找回旧版的索引，并在 D 盘项目里留一份可独立恢复的备份。
>
> **用户 · L730**　做到开发过程真实透明、Prompt历史完整、评委可一键复现、代码非拼接。就行，有迹可循
>
> **AI · L835**　我把 GitHub 上的提交逐条对过了，整理前的 128 个提交哈希和顺序都没变。还从原会话找回了 5 张指向具体界面的附图，并核对了全部 22 条可见消息。代码来源也能实证：基础工程重新构建后与历史版本逐字节一致；N2 是在 N1 上继续开发的，不能说成一次 Next.js 构建直接生成。这个区别我会写进评审入口。

- [历史索引](site-history.md)：整理前 `25d1aa8` 的 128 个提交都在 GitHub 返回的有序清单里。基础工程网页 9 版、增强网页 2 版、N1 改进 9 版、N2 9 版，对应 29 份不同内容。另把增强前原件及 2 份从未提交的本机原稿单列，本地 `archive/N2-history-20261218/PathLab-AI-web-history.zip` 逐项解压比对 32/32，后两份未推送。文档索引不把早期只含地址的入口算成完整网站。
- [对话与附图](../prompts/README.md)：对 12 月 15 日网站会话 L10–L1535，AI 按用户与可见回复过滤后与已导出文本逐字核对 22/22（7 次输入、15 条回复）。按原行号恢复 5 张实际输入 PNG，经检图均为课程局部。L10 附件按当时引用找到同名任务书，公布其设备路径脱敏本，说明没有当时独立的附件哈希。未补写人类报错或开发过程。
- AI 在隔离目录以锁文件安装后执行 `scripts/Invoke-ProjectNpm.ps1 run build:html`，输出 7,012,359 B，SHA-256 `93a7530112e522944472af81e716260b15eceb008fd37f84eb6da5046e0e553d`，等同 `33da034` 的工程产物。N2 内嵌主脚本另有 6 段教学文字差异；N1→N2 各版在保留 N1 原字节的同时引入课程层。不能把工程构建说成直接生成了 N2，也不能用字节比对替代版权判断。
- 新增 `python -B scripts/verify-n2-history.py`，检查 Git 祖先关系、逐版页面、22 条语料展示摘要、附件和地图计算。有重建产物与无重建产物两条路径都已测；仅在临时副本中更改对话一个片段、图片一个字节、成品一个字节，三次均拒绝；真实文件未改动。上述核验在原始聊天记录不可用的环境使用入库时冻结的摘要，不假装可访问私人原始会话。

## E077 · 2026-12-18 README 搜索对照图与可运行示例

- 用户只要求增加类似参考图表及代码，其余内容不变。当前轮 `prompts/sessions/2026-12-18-n2-readme-chart.{md,jsonl}`（真实可见消息提取，附件包装未外发，末答待下轮落盘）；前轮 `2026-12-18-n2-traceability` 已补到 3 条含末答。范围是展示，不是 C01–C03 新功能或人工报错。提交 `d3412e301e26d61c0da473e69e6fa3cc64a37863` 仅含 README 和 `docs/assets/n2/search-curve.png`；演进记录仍保留本机既有未提交项，没有夹带提交、推送或更改发布附件。
- AI 执行：第 1 站真实地图，Node 24.19 读取 `PRIMER_INPUT`、`runBfs`、`runAstar` 的选中和展开事件，逐项对比 N2 的原始内核路径和展开顺序。横轴为各自最短路步数；BFS 展开序列 0/1/5/10/14/17/20/24/29，A* 为 0–8。CLI 与 `node --experimental-strip-types curve.mjs` 从 Markdown 原样抽取到无依赖副本复跑，18 点吻合。Edge 离线以本地 Markdown 近似样式检查 980 和 390 像素宽度、图像与锚点；不是 GitHub 在线渲染验收。`python -B scripts/verify-n2-history.py`、`git diff --cached --check` 通过。去掉两个新增块后，原 README 9,855 字节与父提交相同。

## E078 · 2026-12-18 README 同步回放、预测题与两次提交的合并发布

- 本地 `prompts/sessions/2026-12-18-n2-readme-replay.{md,jsonl}` 取自真实可见消息；上轮 `2026-12-18-n2-readme-chart` 已补齐最终答复（3 条）。本轮末答待落盘后补。下列为已持久化可见文字，不含设备信息或工具记录。

> **用户 · L1212**　确认提交，你再帮我想想发挥你的创意创造还可以再丰富一下，一起提交
>
> **AI · L1217**　我会把上次的图表和代码一起推送，再补一个能直接看懂算法差异的动态演示。先用真实搜索记录生成，确认动画和第 1 站的数据一致，再检查 GitHub 上的显示效果。
>
> **AI · L1291**　我加了一个可以先猜再揭晓的小实验：两张地图的最短路都是 23 步，但在教学楼地图上，BFS 和 A* 分别展开 299 格和 70 格；换成没有岔路的走廊，两者都是 23 格。这样读者能直接看出，A* 什么时候能少查、什么时候没有优势。

- 按确认一并推送 E077 和本次展示增强，保留独立提交。README 的[同步回放](../docs/assets/n2/search-replay.gif)在每轮让两边各选一格，选中 G 后只显示路线；不是运行耗时。利用原「教学楼绕行」与「单通道」地图做[先猜再看](../docs/assets/n2/route-choice.png)，与[复算输出](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261216/src/facts-check.txt#L43-L46)一致。保留课程、原有导航和下载目标，不改 HTML、依赖、Release 或标签。
- AI 执行：Node 24.19 读取 `PRIMER_INPUT` 与 N2 `pl-national-data.race`，逐项比对 TypeScript 与发布版内核在 3 张图上的 BFS、A* 选择、展开与路线。Python/Pillow 对 31 帧 GIF 逐帧解码核对两侧已展开格、顺序及延时。第 1 站均为 8 步，展开 29 / 8 格；另两图同为 23 步，展开 299 / 70 与 23 / 23 格。不是学习成绩。
- 从 README 抽取两段代码，在只含领域源码和契约的隔离副本执行，18 个点均匹配。Edge 离线在 980 / 390 像素检查本地 Markdown 预览：8 图、44 个本地链接、页内跳转和折叠题开合通过。`python -B scripts/verify-n2-history.py` 通过；重跑只读核验不会发布新版本。

## E079 · 2026-12-19 《A*算法实验室》技术文档独立修订稿

- 本地文档与复核材料提交 `f28e2d7e44545a536d36666450af98aec7053185`。以指定的 `N2核心参赛材料-20261217/02-技术文档` 内 PDF 为底稿（SHA-256 `e9f93c4c…c5eeae`），与本地 E070 排版工程成品一致。另一份 Word 报告仅只读参考章节层次，未复制其中项目数据、图像或个人资料。未修改原参赛目录、既有技术文档、ZIP、离线网页、仓库入口或公开材料。另存 [《A*算法实验室》技术文档](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/A星算法实验室_技术文档_20261219.pdf)，4,940,400 字节，SHA-256 `c02a98a6129df1b37ef5e0c4c4a13927035be596f1a0da3667d83eb5abb43b66`。Windows 文件名用“星”，封面、PDF 标题与书签保留指定的 ASCII 星号。
- 真实 Prompt 通过 `scripts/Export-PromptSnapshot.ps1` 提取到 `prompts/sessions/2026-12-19-astar-report.{md,jsonl}`，本地仅保留 5 条可见消息，用户给出文件与附图引用，并要求更换主标题、充实算法简介、应用、教学意义、交互优势、网站介绍、创新和目录，保留核心定位。非工具全量导出，末答待落盘。E078 的 `2026-12-18-n2-readme-replay` 已补至 4 条含末答。按当前仓库隐私规则，未强制加入受忽略的会话文件。
- [排版源](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261219/src/doc.html) 统一技术表述、图表编号和章节关系。第 3–5 页先说明定位、A* 原理与应用、交互学习价值；第 6–13 页保留八站和操作结果；第 14–28 页聚焦意图控制、架构与可复现性；第 29–30 页说明创新、局限、文献和材料索引。第 27 页将参赛包内的复算路径与仓库内的浏览器脚本路径区分。核对两篇文章的题名与正式出版记录、课程教材小节和项目源码，未把算法本身作为原创成果。
- C01：AI 在完整材料根执行 `python -B 04-源码与演进/独立复算.py`，并在仓库执行 `python -B 国赛/techdoc_20261216/src/check_n2.py`，逐行输出一致，五图、开门、两张竞速图与加权反例通过。C02、C03：AI 执行 `node 国赛/techdoc_20261216/src/verify_n2.cjs`，Edge 159.0.4402.55 离线 44.48 秒，exit 0，内核 8/8；内存副本反向测试只识别一处预期偏差，原输入仍为 8/8；八站、预览、跳过补学、重开撤销、签发、导出和打印模拟通过，无意外请求或叠窗。记录见 `国赛/techdoc_20261219/out/independent.txt` 和 `behavior.txt`。沿用原功能证据，不是新增独立人类报错链或真人学习测评。
- AI 在 `国赛/techdoc_20261219/` 运行 `node src/print.cjs` 和 `python -B src/build_check.py`（本机 pypdf、pdfplumber、Pillow、lxml）。校正公式折行、24 页底部边界、目录自链接及图号与数字相邻时的检查口径。`pdftoppm -r 110 -png` 渲染逐页目检并核对调整页。[检查结果](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261219/out/qa.txt)：30 页 A4，28 项目录、283 条内部链接、35 个书签、31 幅图、19 张表、13 张实景图像素相符，含八站 9 张。6 个嵌入字体。pypdf 克隆时提示对象数高于打印源 trailer，最终严格回读确认 Size 与最大对象号加一均为 3514。中文路径下 pdfinfo 的字节数显示异常，已通过文件长度、哈希及同字节 ASCII 路径回读复核。原 21 个材料文件与归档 ZIP 逐一比对均一致。临时校样与本次缓存已核定范围；不推送、不重发包、不作真人、真机或实体打印验收声明。

## E080 · 2026-12-19 N2 本地参赛包：让评委先看到「A* 路径学习实验室」

- 用户指定 `国赛/N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html`。将原上眉放大为两行主标题，保留金色句号；上眉改为「算法怎样找到最短路？」。空格不占联动位。HTML 仅三行标题生成和一行注释不同；包内 README 与 `04-源码与演进/独立复算.py` 只同步 SHA-256、长度，不改验证条件。原 ZIP 中其余 18 项与本地逐字节相同，仓库的发布源、原 ZIP、远端均未修改。
- 参赛材料目录按既有规则不入 Git，保存[包内差异](assets/n2/home-copy-20261219.patch)。在原包的干净解压副本上可用 `git apply --no-index --directory=国赛/N2核心参赛材料-20261217 docs/assets/n2/home-copy-20261219.patch` 复现，已做正反向检查。网页 SHA-256 由 `c92ef5b6…e8ff3ad` 变为 `f82d52dfee95314605f2acc37dcb6ec3528535d4bb4fe72117dc8837ac2b9ab9`。
- AI 本机执行：包内 `python -B 04-源码与演进/独立复算.py` 通过；`node .n2-check-e080/suite/src/verify_n2.cjs`（原脚本临时副本，仅改对象路径与期望摘要），Edge 159 离线 40.81 s，内核 8/8、负对照、八站、跳过补学、签发与导出通过。C01 算法、C02 预测回放、C03 复盘沿用原证据，不是新增三条用户报错。
- 临时 `node .n2-check-e080/compare.cjs live` 按 17 个视口 × 明暗两主题对比：初测一组存在栅格取色差异，固定软件栅格化和稳定等待后 34/34 组在两处文字框外像素相同。`node .n2-check-e080/effects.cjs` 核对 10 个入场、10 处悬停、8 站反向映射。实景留存于本地 `output/report/N2-首页文案-20261219.png`。非真人验收。
- 本地 `prompts/sessions/2026-12-19-n2-home-copy.{md,jsonl}` 由 `scripts/Export-PromptSnapshot.ps1` 提取 3 条可见消息，附图仅有引用；用户在末答前追加了联动要求，前一条没有独立末答，不补造。E079 末答已补至 6 条。提交前 `main` 基于 `3857db7`，原索引 4 行未暂存变更保留。
- E080 本地提交 `aeb82bfad92217d9b4cf717ec1001ffdd8da7a83`，仅提交本地参赛包的可复现补丁与本轮索引，未推送。

## E081 · 2026-12-19 首页动效选样：星号出发，八字导览（非参赛定稿）

- 用户建议恢复「让每一步，都有理由。」与地图的联动，另给「A* 路径学习实验室」动效。本地 `prompts/sessions/2026-12-19-n2-home-motion.{md,jsonl}` 经 `scripts/Export-PromptSnapshot.ps1` 提取 2 条可见消息，末答待补。仅做可操作预览，不改 E080 参赛目录、原 ZIP 与发布版。
- `output/report/N2-首页双动效预览-20261219.html`（SHA-256 `a764beb0e7d0125a2bb59aec1f2f0b99c264f4c9e5e456301f4edafa0d46409c`）。先将 E080 网页复制为该文件，再 `git apply --no-index --directory=output/report docs/assets/n2/home-motion-preview-20261219.patch` 可复现，已实际应用、字节核对且反向预检通过。[差异](assets/n2/home-motion-preview-20261219.patch)只作用于预览副本。标题光点按实际行间距从星号走到句号；小字对应八站，指向标语时终止标题轨迹，不改学习进度。
- AI 在 Edge 离线执行临时脚本（`.n2-check-e080/`）：`node preview-test.cjs` 及 `node capture.cjs` 复测十处触发、八站反向联动、重放、减少动态效果和六种宽度的轨迹边界。模拟触屏复现松手时 135 ms 的离开计时覆盖 950 ms 触控计时；仅预览中分开处理，440 ms 复查标签可读。`node compare-motion.cjs` 对比 17 个视口 × 明暗两主题，静态减动下原小字区域外像素一致。`node clip.cjs` 采集操作画面、`python -B render.py` 制作并回读本地 `output/report/N2-首页双动效演示-20261219.gif`（97 帧，8.05 秒）；动图循环非网站自动循环。
- `node .n2-check-e080/suite/src/verify_motion.cjs` 仅重定向原测试的网页路径和期望摘要，实际预览 44.73 s 通过：内核 8/8、反向对照、八站和补学、证书与导出，无异常网络请求或叠窗。C01/C02/C03 仅回归既有功能，不是新增人工报错或真人、真机验收。保留原工作区改动和本地隐私快照，未推送。

## E082 · 2026-12-19 将确认的双动效应用到 N2 本地离线体验

- 用户确认采用 E081（`63c134a11eb2835a440d72a242738d7c98264c78`）。`scripts/Export-PromptSnapshot.ps1` 已补齐上一轮末答；本轮 `prompts/sessions/2026-12-19-n2-home-apply.{md,jsonl}` 含 2 条可见消息，末答待落盘。仅处理指定本地参赛目录；原 ZIP、仓库发布源、线上版本不变。
- `国赛/N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html` 与确认的离线预览逐字节相同，SHA-256 `a764beb0e7d0125a2bb59aec1f2f0b99c264f4c9e5e456301f4edafa0d46409c`。复现：在 E080 包基础上，把 [E081 补丁](assets/n2/home-motion-preview-20261219.patch)中的预览文件名替换为上述 `03-离线体验/` 相对路径，拼接[校验补丁](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/docs/assets/n2/home-motion-checks-20261219.patch)，以 UTF-8 输入 `git apply --no-index --directory=国赛/N2核心参赛材料-20261217 -`。已正向应用并反向预检。包内 README 与独立复算仅更新摘要、长度和标识数（新增 `plj-half`、`plj-name-trace`），其余 18 项与归档逐字节相同。
- AI 从 `00-打开最新参赛材料.html` 打开实际网页。临时 `node .n2-check-e082/entry.cjs` 在 Edge 1366×768 和 390×844 模拟触屏复测：标题入场、重放、标语优先、八站与终点、桌面反向联动、减少动态效果和进入首站通过，联动不写入进度。
- 包内 `python -B 04-源码与演进/独立复算.py` 通过；`node .n2-check-e082/suite/src/verify_applied.cjs`（既有验证脚本的临时副本，仅改网页路径与期望摘要）在 Edge 159 离线 40.19 s 通过，内核 8/8、负对照、八站、补学、证书与导出均正常，无异常网络请求、报错或叠窗。C01/C02/C03 回归原有功能，不新增人工报错或真人、真机验收。仅提交本轮校验补丁及记录，既有 5 行未暂存索引与其他工作区内容保留。

## E083 · 2026-12-19 N2 首页：保留星号寻路，给主标题逐字点按反馈

- 用户指明截图中的「A* 路径学习实验室。」。`scripts/Export-PromptSnapshot.ps1` 已补齐 E082 末答；`prompts/sessions/2026-12-19-n2-title-clicks.{md,jsonl}` 提取可见消息 2 条，附图仅有引用，末答待补。基线 `4f96efe4e8f03786f2970aaf4826d07b384208bf`。原索引 6 行未暂存变更保留。
- 旧版只重放同一条路径，AI 用 `node .n2-check-e083/check.cjs before` 复现：先点「路」再点「径」，路径仍在播放时没有独立反馈。保留 `titleTrail` 原有路线和悬停，新增十种局部笔画变换与 SVG 小图案，快速点按替换前一次图案。标语地图优先；不改课程、进度或其他视觉区域。对应[本地包补丁](assets/n2/title-clicks-20261219.patch)已通过 `git apply --no-index --directory=国赛/N2核心参赛材料-20261217` 应用、字节核对及反向预检；包内 `03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html` SHA-256 `fda87fffa64b3692dd4c7152fa0b64e4c0dcf1294af1d8061fe0e5098c9b964d`。README 和独立复算只同步哈希、长度与新增标识 `plj-name-hit`；其余 18 项与原 ZIP 相同。
- AI 在 Edge 159 离线执行临时 `.n2-check-e083/` 中 `node check.cjs live`：从材料入口打开，1366×768 鼠标、390×844 模拟触屏，十处、连续点击、地图优先、进度不变、减少动态效果、缩放和进站清理通过。`node proof.cjs compare` 比对 10 种尺寸与明暗主题，减动静态 20 组整屏像素一致；`node proof.cjs capture`、`python -B render.py` 采样实际点击并回读本地 `output/report/N2-主标题逐字动效-20261219.gif`（164 帧，10.46 秒）。非真人或真机验收。
- 包内 `python -B 04-源码与演进/独立复算.py` 及 `node .n2-check-e083/suite/src/verify_applied.cjs`（原浏览器检查仅重定向路径与期望摘要）通过，后者 44.72 s，内核 8/8、负对照、八站、跳过补学和证书导出通过，无意外请求或报错。C01/C02/C03 沿用原链回归；不是新的用户引导算法报错。未改仓库发布源、压缩包或线上版本。

## E084 · 2026-12-19 用户指出逐字点按仍没有图案：解除标题点击对入场动画的依赖

- `scripts/Export-PromptSnapshot.ps1` 已补齐 E083；本地 `prompts/sessions/2026-12-19-n2-check-open.{md,jsonl}` 与 `2026-12-19-n2-click-repair.{md,jsonl}` 各 3 条可见记录，前者因用户追问没有单独末答，后者末答待落盘。用户明确已用鼠标逐字点击，不能归因于没点。观察到内置浏览器标签指向指定文件，但无法读取该标签内的页面状态；下述是 AI 独立复测，未证明用户现场的唯一原因。
- `node .n2-check-e084/cases.cjs before` 在提取的真实标题组件上，正常鼠标可显示图案，但缺少入场完成标记、只收到 click、减动或无动画 API 时点击均无图案。将 `国赛/N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html` 的寻路与点击拆开：按下可启动路线，click 独立按字响应，不等副文案动画结束；图案移至标题层，增大并延长可见时间，鼠标显示手形。减动或无动画 API 时提供静态反馈，不改系统设置。未增加第二份网页。
- 在 E083（`0d55d330354afd30a4c91699c1925b04794de71e`）基础执行 `git apply --no-index --directory=国赛/N2核心参赛材料-20261217 docs/assets/n2/title-click-repair-20261219.patch` 可复现，[补丁](assets/n2/title-click-repair-20261219.patch)通过实际应用、字节核对与反向预检。新网页 SHA-256 `a0b1e0c081ce61dad112b525ac71d43fcf1548de9459aa4d0289940bfda91b0d`，包内 README 和复算只更新哈希及长度，未改发布源、ZIP 或线上版本。
- AI 在 Edge 159 离线运行临时 `node .n2-check-e084/cases.cjs live`（5/5），`node .n2-check-e084/suite/src/title_spec.cjs`（实际本地包，桌面、减动、模拟触屏各 10 个图案，360/930 ms 时纸飞机可见，连点不叠加，地图优先、进度与布局不变），保留本地 `output/report/N2-主标题点击修复实测-20261219.png`。包内 `python -B 04-源码与演进/独立复算.py` 和 `node .n2-check-e084/suite/src/verify_applied.cjs`（原脚本只替换路径与摘要，38.56 s）通过，内核 8/8、负对照、八站补学与证书导出正常。C01/C02/C03 沿用原链；本次是用户提出的首页交互纠正，不等于真人复验。保留原有 7 行未暂存索引。

## E085 · 2026-12-19 主标题逐字动效改为鼠标移入即播

- 用户澄清要悬停而非点击。`scripts/Export-PromptSnapshot.ps1` 已补齐 E084 的末答；本地 `prompts/sessions/2026-12-19-n2-title-hover.{md,jsonl}` 提取可见消息 2 条，末答待补。旧版 `node .n2-check-e085/hover.cjs before` 仅移到「习」时没有纸飞机，证实此前点击方案不符合新要求。
- 仅改本地包 `03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html` 主标题事件和鼠标指针，10 个字符各自响应 `pointerenter`，点击不再重播；触屏仅 `pointerdown` 响应。保留寻路线、标语联动和减动模式。包内 README 和独立复算只更新校验摘要与长度，网页 SHA-256 `57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f`。E084 基线 `9b3f5006951769394149d13016964f4f78f6ef50` 可通过 `git apply --no-index --directory=国赛/N2核心参赛材料-20261217 docs/assets/n2/title-hover-20261219.patch` 复现，[补丁](assets/n2/title-hover-20261219.patch)已正向应用、字节核对并反向预检。
- AI 在 Edge 159 离线测试，临时 `node .n2-check-e085/hover.cjs after` 和 `node .n2-check-e085/suite/src/hover_spec.cjs` 通过。实际包鼠标划过 10 字，按下 0 次、点击 0 次、独立图案 10 个；重入可重播、停留不循环、点击不重复。模拟触屏轻触 10 次对应 10 个图案，减动模式为静态反馈；地图优先、布局和学习进度均通过。包内 `python -B 04-源码与演进/独立复算.py` 和 `node .n2-check-e085/suite/src/verify_applied.cjs`（原检查仅调整路径与期望摘要，44.00 s）通过，内核 8/8、八站、补学与证书导出正常。C01/C02/C03 是既有功能回归，非真人验收。原 8 行未暂存索引保留；未更新 ZIP 或线上版本。

## E086 · 2026-12-19 离线 N2 本地包的文档基线与交互复测

- 本轮用户指定 `国赛/N2核心参赛材料-20261217/03-离线体验/PathLab_AI_v4_国赛版_N2_20261215.html`，不是 `国赛/` 下的同名网页。前者 7,476,567 B、5,836 行，SHA-256 `57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f`，后者摘要前缀 `c92ef5b6738ceedd`。对比发现两者路线层之前 7,328,910 字节完全相同。包内独立复算仍以 5712 为层尾，遗漏 122 行；本轮按实际结束标签 5834 计量为 147,641 B，未改包内脚本、网站或其余原件。
- 本地真实可见消息：`prompts/sessions/2026-12-19-n2-report-revision.{md,jsonl}` 为主请求，随后 `2026-12-19-n2-report-language.{md,jsonl}` 补充技术文风和项目定位。两条由 `scripts/Export-PromptSnapshot.ps1` 分别提取；首条至追加要求间没有独立末答，后者等最终回复落盘。既有 `2026-12-19-astar-site-audit`、`2026-12-19-astar-site-scope` 也已按原会话复查，未发现可补入的独立末答。原文快照按规则留在本机。
- AI 执行：材料根目录 `python -B 04-源码与演进/独立复算.py`；`国赛/techdoc_20261219_r2` 下 `node src/verify_n2.cjs`、`node src/capture_stations.cjs`、`node src/check_interfaces.cjs`。Edge 159.0.4402.55 离线，项目 Playwright 1.64.1。八站示例及第七站反馈 9 幅与原图逐字节一致，另采集首页、缺站、样张和签发共 4 幅。初次备份测试未展开折叠区，定位后补上“备份、恢复与数据边界”操作再测通过，不计作网站缺陷。输出见同目录 `assets/` 与 `out/`。
- C01 内核 8/8、错预期负对照仅 1 项不符、加权与双门复算；C02 同分选格、L02 预测和改图回放；C03 单格对照、断路判定及四种非法存档拒绝、取消和恢复。均为本版已有功能的 AI 抽查，非新算法、真人报错或人工验收。顺学、全跳过、补学签发、重开撤销、标题悬停、减动、模拟触摸、禁用存储和两类 PNG 导出通过。本轮未测试实体设备或全部题目。

## E087 · 2026-12-19 《A*算法实验室》技术文档修订二版与交接评审

- 承接 E086 本地复测提交 `2a9de518c9b392f1bd5fe5b93806eec1aa6671a5`，同一轮 `prompts/sessions/2026-12-19-n2-report-revision` 和 `2026-12-19-n2-report-language`，非 C01–C03 新迭代。原技术 PDF 只读，用户提供的其他项目报告只参考章节组织。保留零基础交互教学定位、八站实景与 15 页核心章节；将需求、运行时、教学记录与交付范围分开表述。核对 12 月 19 日首页指针规则，补充任务配置、状态与本地 JSON、双门与工坊反例、离线复测及部署排障。
- 新增 [30 页修订稿](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/A星算法实验室_技术文档_N2_E085_修订二版_20261219.pdf) 和 [4 页独立评审](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/A星算法实验室_技术文档评审与交接核对_N2_E085_20261219.pdf)。可编辑排版稿为 `国赛/techdoc_20261219_r2/src/doc.html` 与 `review.html`。技术稿可以和目标文件配合用于本地交接，不能据此声称既有参赛包、ZIP 或线上版本已经同步。02-技术文档内的 12 月 17 日 PDF、用户指定的 12 月 19 日原 PDF 和原复算脚本均保留。
- AI 在上述源稿目录执行 `node src/print.cjs`、`node src/print.cjs --review`、`python -B src/build_check.py`。初校调整正文第 17、20、24、30 页及评审第 2 页的正文超界。最终 34 页逐页渲染并检查；主稿 31 图、19 表、13 幅实景像素相符、281 处内部链接、35 个书签，评审 4 表、26 处内部链接、4 个书签。字体嵌入、边界、目录目标、交叉引用、成品对象及摘要核对通过。记录见 `out/qa.txt`、`out/doc-layout.json`、`out/review-layout.json`。
- 本地提交前核对范围，根仓库 `main` 上原有的 9 行未暂存日志和无关文件不纳入。未修改应用、对外发送、推送、重打包、替换发布附件或代交。缺少跨设备与真人验收；当前可见消息末答在本轮结束后待补。

## E088 · 2026-12-19 技术 PDF 删除封面、目录和页眉修订标记并按用户要求命名

- 用户在三张局部截图中指定删除封面右下角的说明和日期、目录修订标记、页眉 E085 · R2，随后追加文件名。`scripts/Export-PromptSnapshot.ps1` 已补齐 E087 的 `2026-12-19-n2-report-language` 末答；本次 `prompts/sessions/2026-12-19-n2-report-clean-labels` 和 `2026-12-19-n2-report-name` 分别保存原请求与命名要求（前者紧接追加要求，无独立末答，后者末答待落盘）。三幅用户截图另按原字节复制至首条快照同目录，仅本地保留。
- 交付 [A＊算法实验室_技术文档_N220261219.pdf](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/A＊算法实验室_技术文档_N220261219.pdf)，SHA-256 `17543009e2c3b40f26846a042d72f1787675b695bfcb66f2e22c5233072c5e92`。Windows 文件名不能使用半角星号，磁盘名以全角“＊”替代，PDF 标题元数据仍为 `A*算法实验室_技术文档_N220261219`。调整 `国赛/techdoc_20261219_r2/src/doc.html` 和 `src/build_check.py`；沿用 N2，正文版本证据、原有两份 PDF、网页和参赛包未改。
- AI 执行：在源稿目录使用 `node src/print.cjs`、`python -B src/build_check.py`，检查 30 页 A4、281 个内部链接、35 个书签、31 图、19 表和 13 张实景图。严格读回全部 3372 个 PDF 对象；用 PDFium 按 2 倍分辨率逐页比对原稿，第 2 页目录标题区以下及第 3–30 页页眉以下完全相同，封面只改两处标识。局部核对见 [版面留证](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261219_r2/out/label-check.png)。C01、C02、C03 沿用 E086 已有回归，本轮只改文档，不计新增功能或人工验收。原有 10 行未暂存演进记录不纳入本轮提交，未对外发布。

## E089 · 2026-12-19 N2 六分钟演示：替换拍屏与校正片头时间表

- `scripts/Export-PromptSnapshot.ps1` 补齐 E088 命名轮末答。新请求与追加要求分别见本地 `prompts/sessions/2026-12-19-n2-video-replace`（下一条用户追加，无独立末答，要求图同名 PNG）和 `2026-12-19-n2-video-agenda`（末答待补，`-preview.jpg` 为成片第 14 秒）。片头依据实际内容改为三行，片头片尾单列。
- 交付 `国赛/PathLab_AI_功能演示与AI协同_高清录屏版_20261219.mp4`，139333207 字节，SHA-256 `13b75aa95f4dc43f1944993066fa69da91599a24039dcd1eda3fa584013d066c`。实查拍屏出现在指定 6 分钟母版，三份新录屏合计超过 8 分钟。按原顺序在替换区调整节奏、压缩静止等待，使用原音轨和原绿金擦拭位置，重合成淡入淡出。未改源文件、现有包及线上版本。MP4 与私人快照依规则仅留本地。
- 时间表（整秒）：00:00–00:16 片头；00:16–03:45 功能演示；03:45–05:20 核心模块设计复现（先输入并发送 Prompt，保留 04:00 章节卡）；05:20–05:56 Bug 定位与修复方案复现；05:56–06:00 片尾。以 30 fps 零基帧、左闭右开计，排除片头片尾、章节卡及混合转场，协同录屏为 [6756,7183)、[7259,9581)、[9597,10681)，合计 3833 帧，约 127.77 秒。此处是历史协同复现，不等于现场开发或重新验证修复。
- AI 执行：Python 逐帧合成，FFmpeg `-xerror -i <成片> -map 0:v -map 0:a -f null -` 完整解码无错，1920×1080、H.264、30 fps、10800 帧、360.000 秒；`-map 0:a -c:a copy -f hash -hash sha256 -` 两片相同，AAC 摘要 `561def3c8a8951edf19e257259bbcb453340fc726c18586a89474d4f850d82bc`。检查时间表及转场抽帧；未改内容区段 [0,331)、[7197,7240)、[10710,10800) 的 SSIM 均高于 0.997，视频重编码不代表逐像素相同。未作人工放映验收。C01/C02/C03 沿用 E086 记录，本轮未改或复测工程，不计新增功能链。仅归档本条，不纳入原有未提交改动。

## E090 · 2026-12-19 高清录屏版补入“跳过与补学”一分钟实例

- 已用 `scripts/Export-PromptSnapshot.ps1` 补齐 E089 时间表轮的末答，本轮真实快照 `prompts/sessions/2026-12-19-n2-video-ending`（末答待补，同名 PNG 为用户参考，`-agenda.jpg`、`-pages.jpg` 为成片时间表及九页抽帧）。仅在本地交付 `国赛/PathLab_AI_功能演示与AI协同_高清录屏补充版_7分钟_20261219.mp4`，150692349 字节，SHA-256 `1c93f9feb1d41dfed9d1176635820b0c835e217f61aa3cf6c2029f13e7eefeb1`。两份原视频、参赛包和线上发布不变。
- 以 E089 高清版为画面底本，片头时间表增加第 04 行。取指定 N2 核心参赛包视频的 [05:56,06:56) 全部九页，原速呈现作者提问、AI 答复、代码及发证复测。第一条在 06:56 后的淡入含旧拍屏，改接高清版品牌片尾至 07:00。保留第一条的完整七分钟配乐，未重新编码音频。仅为历史案例补入，未重新执行课件测试。
- AI 执行：FFmpeg 分段拼接，`-xerror -i <成片> -map 0:v -map 0:a -f null -` 解码 12600 帧，420.000 秒、1920×1080、30 fps；AAC 码流 SHA-256 与第一条一致。`ssim` 对照高清版零基帧 [0,250) 与 [500,10456) 共 10206 帧，均为 1.0；对照第一条 [10680,12480) 全部 1800 帧均值 0.999066，抽查九页顺序、时间表和收尾。非用户人工验收。C01、C02、C03 沿用 E086 工程记录。仅提交本条，MP4、私人快照依忽略规则留本地，原有未暂存改动不纳入。

## E091 · 2026-12-19 依据本地 N2 网页更新十二页作品介绍

- 真实用户输入与可见答复从本轮记录提取到 `prompts/sessions/2026-12-19-n2-intro-refresh.{md,jsonl}`，末答待落盘。上轮 E090 的 `2026-12-19-n2-video-ending` 已补至含最终答复。项目文件只在本地处理。核对国赛目录内的 N2 网页，目标为核心参赛材料 `03-离线体验` 下的 7,476,567 字节文件，SHA-256 `57252aaf61f74e85e56f12a03b68b10ba88cc2745a6b89f6a2653377367fa55f`。
- 交付 [作品介绍](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/A＊算法实验室_作品介绍_N220261219.pdf)，并更新用户指定的 `国赛/N2核心参赛材料-20261217/01-作品介绍/PathLab-AI-N2-作品介绍.pdf`。两者相同，SHA-256 `c9fc6c353438a4f9e5b008f71b8ec03c45fe54f4eab0dd94eb64c68a2a64bd9c`。原介绍仍在 `国赛/作品介绍.pdf`，更新前后均与旧包内 PDF 及历史 Git 原件的 `365311647b777f7ab63ede8d59c24ba99fa6408d0921da0170e440bd75ee4706` 相同。编辑稿、脚本、增补实景和验证记录在 `国赛/intro_20261219/`。新版与技术文档同名体系，保留 12 页和第 9 页加权例题，修正补齐时立即签发的操作说明，新增夜航交互、双门对照和真实明信片。
- AI 执行：该目录下 `python -B check_site.py`、`node capture.cjs`、`node print.cjs`、`python -B verify.py`。Edge 159.0.4402.55 离线；八站各进站后操作。初测第 5 站反馈框先显示而解释文字未完成，脚本改为等待实际文本后保留原断言。一次截图字节差异未视作产品缺陷；最终 9 幅分站实景与 E086 原图逐字节相同。C01 内核 8/8、独立复算及第 9 页两张图各 49 格与路径比对；C02 L02 提交与回放；C03 单格对照、不可达、存档及补学等回归通过。另采集首页、夜航“学”与“理”两个不同交互并导出 2120×1000 PNG。均为既有功能复测，非真人成绩或新功能链。
- 初校调整第 6–8 页的图文边界，验证脚本按目录不自链修正目标集合。成品 12 页 A4、17 幅编号图，16 个栅格图源核对通过（含两处实际操作区裁剪），75 个内部跳转与 12 个书签均已检查，逐页渲染复核。包内首页链接实际解析到新版，材料仍为 21 项。未改网页、技术文档、原 ZIP、线上版本或账户。未夹带工作区既有 13 行日志与两份已删除的无关 PDF；原包目录按忽略规则仅留本机。

## E092 · 2026-12-19 本地视频自动配音与字幕工具

- Prompt：`prompts/sessions/2026-12-19-video-dub`，通过 `scripts/Export-PromptSnapshot.ps1` 提取，收尾答复待落盘。独立工具 `tools/video-dub/`，入口 `run.ps1` 和 `dub.py`，见 [中文用法与模块职责](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/tools/video-dub/README.md)。使用 CosyVoice 官方代码 `06becc8476ae40d1cb9afe8143e7311e650a301c`、Matcha-TTS `bd4d90d93214b37f7a159cf205ae85762c2c10aa`，只用预置音色。本地 CPU 模型、运行环境和 `results/` 示例不入 Git，未修改原视频或站点，未上传素材。
- 识别先按 Silero VAD 分段再以 faster-whisper 提取词时间、标点和停顿，CAMPPlus 按句聚类；另支持导入计时 JSON/SRT。可选 Marian 中英翻译，Instruct 逐句合成、移除首尾静音、分级变速与按采样点定位；提供原轨替换或压低叠加，SRT/VTT/ASS 及 MP4/MKV 软硬字幕。初测遇到预置中文语气被念出、合并语音段时首字跨句、中文路径下 SentencePiece 和英文 WeText 前端失败，已改用英文控制语、分段独立识别与相对路径及内置文本前端后复测。
- AI 执行：本机 Python 3.12 `-B setup_local.py --verify` 五组权重通过；`-B -m unittest -q test_pipeline` 9/9（含起始偏移、静音、重叠时间窗、变速及四种封装组合），Ruff 检查通过。`run.ps1` 实测 11 秒合成双人测试片，配合领域词检测出两句与 S1/S2 两角色，时间窗 0.876–3.396、5.324–7.584 秒，中文换声、软字幕成片和另一路讲稿中译英叠加、硬字幕成片均完整解码 11 秒，未越窗；另测英译中。既有 7 分钟演示片只读测试未检出可转写语句，未虚构旁白。仅按句对齐、语气为启发式；非视觉口型、多人重叠分离或人工验收，未在全新机器复装。C01/C02/C03 既有状态沿用 E091，非新增工程链。排除其他会话日志和无关 PDF 变动。

## E093 · 2026-12-19 七分钟演示片配音与同步中文字幕

- `scripts/Export-PromptSnapshot.ps1` 已补齐 E092，当前快照 `prompts/sessions/2026-12-19-n2-narration`（末答待补）。输入 `国赛/PathLab_AI_功能演示与AI协同_.mp4` 实测与 E090 的 SHA-256 相同；只读。按画面撰写 64 段讲解，明确协同部分为历史过程复现。交付 `国赛/PathLab_AI_功能演示与AI协同_中文配音字幕版.mp4`，110013972 字节，SHA-256 `5da4f88809199a84cd1c887019541ef053dbab2f524228d7e8944a965fca2b00`，另存 [独立字幕](https://github.com/ljqzs08/PathLab-AI/blob/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/PathLab_AI_功能演示与AI协同_中文配音字幕版.srt)。原片、现有压缩包和线上版本未覆盖或推送。
- AI 使用本地 CosyVoice 预置中文女声，逐段试配并用 Whisper 回转检查，个别用语及数值重录。最终使用 300M-SFT 和片尾 Instruct 试音；按停顿和字词时间拆分为 132 条字幕，调整视频课入点和自由实验室字幕避让。保留原配乐，旁白时动态压低，双遍响度处理。工作证据 `tools/video-dub/results/PathLab七分钟配音_1219/` 含 `aligned.json`、`narration.wav`、ASS、`验收总览.jpg` 和日志，随视频及私有快照仅本地保留。
- AI 执行：在该工作目录以 `python -B pack.py`、`mix.py`、`verify.py` 合成检查；全部 64 段均有字幕，132 条 SRT 无重叠、无越界，干声与混音逐段波形相关系数最低 0.8939。FFmpeg `-xerror` 完整解码及 `ebur128=peak=true`：1920×1080，30 fps，12600 帧，音画均 420 秒，48 kHz 双声道，-16.0 LUFS、峰值 -1.6 dBTP。抽帧复核不代替真人审听；C01、C02、C03 沿用 E091，未修改或复测站点。仅归档当前记录和字幕，排除无关工作区改动。

## E094 · 2026-12-19 N2 双版本评审包、开发证据与离线还原

- `scripts/Export-PromptSnapshot.ps1` 补齐 E093 配音和 E091 介绍两处末答。原请求、追加的 2.1–2.3 截图分别存于本地 `prompts/sessions/2026-12-19-n2-dual-package` 和 `2026-12-19-n2-dual-rubric`（各有 md、jsonl 与原图 PNG）。首轮被追加材料接续，后者末答待落盘。起始 `5de0e6c`、149 次可达提交。既有 16 行未暂存索引、6 项已删除文件及其他未跟踪内容不纳入提交。
- 仅整理指定本地 E085 网页、E088 技术 PDF、E091 介绍和 E093 配音片。模板的旧技术文档和视频不能沿用。`scripts/n2-review-20261219/` 构建两份可独立使用的 01–06 材料；07 成片及 SRT 仅带视频版有。汇总 HTML 按同一相对路径合并，18 个核对点分别只指向一个主材料。保留 15 张用户提供的历史照片、5 张提问附图、1 份任务书、14 张实景与 57 次输入 / 218 条可见消息；只取相关轮次，不冒充平台全量导出。C01 内核、C02 预测回放、C03 条件复盘的共享原轮与 AI 自测分开；另列离线 HTML、复盘入口和标题交互三处作者纠正，不将录像复演当作当日报错。
- AI 在 D 盘执行 `python -B scripts/n2-review-20261219/build.py --trial`，对试装副本执行 `verify.py` 的 audit、`node scripts/n2-review-20261219/smoke.cjs qa`、包内 `独立复算.py` 及 `还原源码.py --export HEAD`。检查两份 PDF 的 12 / 30 页、章节与网页 SHA；FFmpeg `-xerror` 解码实片 420 秒、1080p、12600 帧并抽帧对照字幕，04:00–06:56 为协同复现章节。ZIP 两版共 114 项，CRC、文件 SHA、跨版差异、对话哈希、15 张照片原字节与本地跳转通过。AI 在离线 Edge 159 的 1366 和 390 模拟窗口走通两版入口、历史和第一站，不替代人工体验、授权或赛事验收。
- 初查：旧复算助手把学习层尾行打印为 5712，按 E085 核对改为 5834，仅变更打包副本。Git 复放先遇到父仓库路径与自动换行干扰，隔离临时位置并指定 LF 后，29 份 Git 网页原件与 5 次补丁逐段核对，E066 可重建与 03 完全相同的 E085。还原工程运行 `Invoke-ProjectNpm.ps1 ci --offline` 与 `run check` 首轮 168/171，缺根 README 和两份算法基准数据；将三项加入还原白名单后重新导出、离线安装、类型、lint 与 171/171 测试通过。`verify_n2.cjs`、`check_interfaces.cjs`、`capture_stations.cjs` 在试装副本通过：内核 8/8、负对照 1 项异常后 8/8、补学、存档和八站实景。核验器的照片链接选择器、摘要类型也已按实际页面与工具修正。
- 12 月 19 日 18:49（UTC+8）匿名检查 [GitHub 回执](evidence/n2-review-20261219-access.json)：Public，main 为 `32e04c9`。包内含脱敏的完整提交日志与按 Git 对象去重的源码版本，原 Git 和有邮箱、历史对话的离线备份不作为公开附件。未推送、未上传、未代交，未修改用户网页、PDF 或视频原件。正式包将以本次工具提交为取数节点，避免自引用。

## E095 · 2026-12-19 以指定带视频目录为基线，整理仓库与重放验证

- 本轮 `prompts/sessions/2026-12-19-n2-github.{md,jsonl}` 来自真实可见消息，末答待持久化后补。已为本会话上轮 `2026-12-18-n2-readme-replay` 及双版本整理 `2026-12-19-n2-dual-rubric` 补录已持久化的最终答复。下列展示文字仅调整目录前缀、分隔符与换行，未收录工具载荷或内部信息。

> **用户 · L1377**　请以代码与仓库整理专家的身份，对 PathLab_AI 仓库（GitHub 账户：ljqzs08）进行一次完整的二次整改优化，并重新提交参赛材料。仓库主体内容与既有成果已基本就绪，本次只在此基础上优化、整理和重新提交，不得破坏原有核心功能，也不得随意改动已确认的基本内容。具体要求如下：交的是这份文件里的东西"国赛/N2核心参赛材料-20261219/PathLab_AI_v4_N2"
> 1\. 规范导航：在仓库根目录开头添加一份可点击跳转的导航表格，逐一对应“作品提交要求”的三项内容：2.1 代码仓库与演进记录、2.2 复现性声明与重现指南（README.md）、2.3 演示视频与技术文档；同时核查并整理 N2 参赛材料以及相关 Git 内容，按规范完成提交。
> 2\. 精简整理：在不影响核心功能的前提下，清理无用代码、缓存文件、临时文件以及冗余的解释类或说明类文件；保留核心功能、关键代码、必要配置与重要文档，并调整目录结构与文件命名，使仓库更清晰、精简、易维护。
> 3\. README 重写：参考 ultralytics/ultralytics 的视觉呈现与信息组织风格，延续并强化项目原有逻辑，重点突出项目定位、核心亮点、功能结构、成果展示与使用路径，保证重点得当、逻辑清晰、视觉与信息呈现统一。
> 4\. 历史保留：确保主 Git 历史记录与网站历史版本完整保留，不得丢失或重写已有提交。
> 5\. 演示优化：对算法动态竞速演示删除空白帧并整体加速，提升节奏紧凑度。
> 6\. 提交汇总：结合最新参赛材料完成提交与仓库整理，并输出变更概要与验证结果。
>
> **AI · L1382**　我会以你指定的 `20261219/PathLab_AI_v4_N2` 目录为唯一交付来源，先核对它和上次发布版的差异，再整理仓库、重写导航和 README、优化竞速演示。发布前会验证核心功能和历史，发布后从未登录视角检查下载。
>
> **AI · L1503**　已核对指定目录：它是含中文配音和字幕的 57 项版本，不是旁边的双版本 ZIP。网页虽然沿用 `20261215` 文件名，内容已经是 12 月 19 日的 E085。我会只打包这 57 项，保留原片和字幕同步；加速的是 README 里的竞速动图。另有 17 次本地提交尚未推送，我会一起保留。
>
> **AI · L1746**　完整包已经重新解压验证：57 项与指定目录逐字节一致，150 次提交对应的源码档案能还原出 E085 网页，171 项工程测试也已通过。竞速动图去掉了开头的空棋盘，保留全部选格和最终路线，一轮从 12.11 秒缩到 5.19 秒。接下来我会检查新版 README 的导航和实际下载路径。

- 取数点 `fd31443bacdaf7d4627d860d1aaa8f5383f575da`，此时 150 个提交，远端 `32e04c9`，本地领先 17 个。交付只包含 `国赛/N2核心参赛材料-20261219/PathLab_AI_v4_N2/`，未合并同级目录、总览或旧包。`PathLab_AI_v4_N2.zip` 145,364,417 B，SHA-256 `a29516554f64a0b5d98041fd8464ec77cd3d03d67286ceeffd5fe28a66e2c7de`。E085 网页恢复到原有 Git 路径，原有文件名保留；国赛目录只保留一份作品、两份 PDF 和 SRT。历史排版、视频制作与双版组装工具留在原提交及本机，未删本地原稿。历史失效链接改指当时 Git 对象，保留原始陈述。
- AI 执行：抽查原图、逐页渲染 PDF 缩略图，FFmpeg `-xerror` 全量解码，7 分钟 1080p、132 条 SRT。按指定副本独立运行原 E094 检查逻辑：57 项逐字节和 ZIP CRC、480 个页面链接、57 次输入 / 218 条可见文本与摘要、15 张照片、150 条 Git 记录及 272 个源码对象。包内还原 `--export HEAD` 得到 119 项，E066 + 五次增量逐步核对至 E085；GitHub 版按相同顺序排版，仅清理每行末尾空格。离线 Edge 1366 / 390 宽度验证带视频入口、对话展开、跳至 E085、视频和第 1 站。未改口播、字幕或视频时间轴。
- 在独立解压工程和 Git 暂存树导出副本分别执行 `scripts/Invoke-ProjectNpm.ps1 ci --offline` 和 `run check`，类型、lint、171/171 均通过。包内三项浏览器验证及仓库 `node scripts/verify-n2.cjs`、`node scripts/verify-interfaces.cjs` 通过；自检 8/8 → 检出 1 项故意改错的预期 → 恢复 8/8。`python -B scripts/verify-n2-history.py` 核验 128 条整理前提交、29 个网站版本、5 次增量、历史与本次对话快照、地图复算通过。以上非真人验收或官网代交。

- E095 整理提交 `bcccd837a00f1831de473c92d960d34835fd462c`。原始 150 次提交未改写；原文、附件、媒体与先前的本机未提交回执保持独立。

## E096 · 2026-12-19 评审导航与紧凑竞速回放

- 续同轮 `2026-12-19-n2-github`。README 标题下按 2.1、2.2、2.3 提供导航，使用 E085 真实首页与课堂截图。保留可运行示例、曲线、折叠预测和一格实验，补充实验明信片、配音视频与提交入口。`docs/assets/n2/search-replay.gif` 原来有一帧未展开棋盘，且以 2.85 秒静止结果开头；重新按选格顺序排列，从第 1 格开始，切掉空棋盘，缩短停顿，保留所有选择及最终路线。总计 31 帧 12.11 秒 → 30 帧 5.19 秒。未对独立 MP4 变速。
- AI 复核：Node 24.19 对比 E085 与 TypeScript 的 3 张地图、6 条搜索路径和逐次展开；从 README 抽取 CLI 与 JavaScript 实跑，曲线 18/18 点一致。Pillow 逐帧解码、比对原帧和两侧展开格罩，30/30 通过。GitHub Markdown API 输出以本地样式在 Edge 159 的 980 / 390 宽度检查，导航三项、9 图、3 个折叠区及 5 张表通过。首次预览检查误要求页末 2.3 必须滚到屏顶，调整为核对 URL、正确标题和末页可见性；另修正检查脚本中视口高度的读取方式。未修改产品代码。草稿中 5 个附件大小、SHA-256 与本机一致。发布状态单独以匿名回读为准。
