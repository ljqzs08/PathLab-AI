# 开发演进 · E018–042 · 复盘与早期交付

[E001–017](evolution-001-017.md) · [E018–042](evolution-018-042.md) · [E043–070](evolution-043-070.md) · [E071–078](evolution-071-078.md) · [E079 起](evolution-log.md) · [全部 Git 提交](https://github.com/ljqzs08/PathLab-AI/commits/main/)

> 历史记录按当时版本保留。「当前」指该阶段，路径以对应提交为准。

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
