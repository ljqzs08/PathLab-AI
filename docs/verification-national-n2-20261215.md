# PathLab AI · 国赛 N2 候选版｜2026-12-15

[打开单文件](../国赛/PathLab_AI_v4_国赛版_N2_20261215.html) · [一字一站与结业预告](evidence/n2-20261215/home-preview.webp) · [E062 交互动图](evidence/n2-20261215/optics-demo.webp) · [结业动图](evidence/n2-20261215/graduation-demo.webp) · [复跑脚本](../scripts/verify-national-journey.mjs)

本页记录 AI 执行的验证。使用本地 Edge 打开 HTML 即可离线学习；不依赖脚本、动图或服务器。N2 不是正式入口替换、远程发布或参赛提交。前两版动图保留 E062 当时的界面；预告功能可看“一字一站与结业预告”。三段动图来自本机独立测试窗口的连续截图，按采样时间缩放编码，最后一帧延长以便阅读；不是原始录像或真人学习证据。结业演示在同一独立上下文内点击走完八站，填写“示例”，重新开证展示。没有在真实用户档案中填分或授奖。

## E066 · 首页日夜开关（当前）

在首页右上角「从头再来」右侧点击太阳/月亮开关，或聚焦后按空格。白天与夜航沿用课内主题设置，刷新保持。鼠标移动时只让附近的轮廓虚化，切换时滑块先虚后实，减少动态时直接切换。小屏使用紧凑版。首页现在有 7 个操作目标。[局部动图](evidence/n2-20261215/home-theme.webp) · [本轮 Prompt](../prompts/sessions/2026-12-15-n2-home-theme.md)（2 条，末答待落盘；E065 末答已补齐）。

AI 执行 `node scripts/verify-national-journey.mjs`：Edge 离线 5 种顶栏宽度、键盘与鼠标、重载和同步、学习记录不变、旧版受保护内容与八站回归通过。仅桌面模拟，非真人真机。提交 `0fc2a070a5152342039933535ced9b86366ca2ab`，N2 SHA-256 `c92ef5b6738ceedd734a868614bd44707cfbfdc7212bd1eafe122a226e8ff3ad`。

## E065 · 跳关、补学和从头再来

- 顶栏「从头再来」一键返回第 1 站第 1 页，重开八站路线和本轮证书。不会删掉原课程的答题记录、练习舱、主题或已保存的图片。误点可用提示中的「撤销」或目录中的「恢复上一轮路线」；上一轮只在本页内存中保留，刷新、关闭后不能撤销。已移除页面中的单文件提示条和「关于本文件」入口。首页现在有 6 个可操作目标，旧动图为当时版本。
- 八站底栏均有「跳过本关」。`pathlab.journey.v1` 中 `skipped` 表示未完成，保留原步骤、没有完成时间；`current` 记录继续入口。顺序学习时不折返，走到最后仍缺站只显示补学清单。补完最后一个缺站即可发证，不必重做第 8 站。复习已完成站时跳过不会扣除进度。原来的「我学完了」仍是本人确认，不是自动考核。提前看的是样张。
- AI 在 Edge 159.0.4402.55 离线执行 `node scripts/verify-national-journey.mjs`：连续跳完八站、跳过第 6 站再完成 7、8 并补齐第 6 站、按顺序确认全部八站、重开与恢复、正式证书和样张隔离、PNG 与单页横向 PDF 模拟通过。另抽查 1440、1366、390、360 宽首站操作位置。未进行真人、真机或实体打印验收。
- [本轮 Prompt](../prompts/sessions/2026-12-15-n2-skip.md) 提取 3 条，末答待实际写入；E064 末答已补齐。本地提交 `9b35fd22ee9eb488c9777ca865be3a0a6873edc2`。N2 共 7,461,351 字节，SHA-256 `75ded88cdf5ab3dabaee37d5b739f70669bfdcc622929bb4eebbf4feac7f1369`。N1 保持不变。

## E063 / E064 · 12 月 15 日更新

- 首页点击“提前看证书和结业动画”，或从锁定清单的插画进入。样张显示未签发标识、真实点亮数和剩余站数。可以马上看八盏灯、樱花、盖章、烟花，并返回第一站或继续首个未点亮站；无姓名输入、编号、保存或打印入口。8/8 时同一入口打开实际学习证书。首页现有 **5 个** 可操作目标：1 个主按钮、3 个图标、1 张可点预告票。
- 标题八个汉字对应八站，逗号停在第 4 站，句号到达终点 G。划过文字可在小岛上预览路线，离开即恢复，不改进度。较短的新层文案与按钮有局部逐字反馈，不拆分 React 课程原文。减少动态时不触发字符跳动、跟随路线与烟花。
- `node scripts/verify-national-journey.mjs` 在 E064 复验：十个字符、树木不漂移、星点释放、样张开启与关闭前后存档一致、还差 6 站时返回第 3 站、8 次真实按钮确认后可导出。390、1366、1440 宽度抽查预览无水平溢出。验收边界同下，不代表真人评价。
- 实现：E063 `1414b8ff97d1aa55b1a4230d850877cf6b0f1e71`、E064 `8c80a501f64a773b095e4ffe8ad62acea6387293`。[本轮提示和可见消息](../prompts/sessions/2026-12-15-n2-preview.md) 已提取 3 条；E062 末答已补齐，本轮末答待落盘。
- E064 交付 SHA-256 `d4fb240f845ee72aec33d528c167732feee4ff25410ff8e1f82f7772ca0ba790`，共 7,455,818 字节，较 N1 增加 126,892 字节。新增样式 4126–4548 行、脚本 4549–5601 行；原始 N1 逐字节相同。沿用 `pathlab.journey.v1`，未为预览新增存档键。

## E062 · 当时的体验与验收记录（后续变更以上方为准）

### 体验入口

- 左上品牌和插画路线会随鼠标发光；首页右上显示**实际确认数**。将指针移到证书预告和路线卡上，可以看到随角度变化的色带。
- 主按钮下方依次是路线、重播开场、进阶实验。站内右上角月亮或太阳切换主题；工具图标支持悬停、键盘焦点提示与可访问名称。主题和原始课程仍由旧层管理。
- 全站学习证书与游戏奖章分开。进入最后一步后，**只有点击奶娃复盘的完成按钮**才会点亮对应站。可先看别站；若提前结束第 8 站，只列出缺的站。全部点亮后可改名、保存、打印、重播。证书见证个人确认，不证明满分、独立解题或资格认证。
- 视觉参考（用户给出的第 2 个链接实际是两个地址）：[Holo Card](https://www.reactbits.dev/components/holo-card) 的随指针光谱和轻倾斜、[Glass Surface](https://www.reactbits.dev/components/glass-surface) 的磨砂与折射、[Neon Logo](https://www.reactbits.dev/animations/neon-logo) 的局部光晕、[Split Flap Text](https://www.reactbits.dev/text-animations/split-flap-text) 的上下叶片。按离线限制原生实现，并非打包外部组件。背景不支持局部折射的浏览器仍有半透明底色；倾斜不参与 PNG 或纸面输出。

## 输入、修改与存档

| 文件 | UTF-8 字节 | SHA-256 |
| --- | ---: | --- |
| N1 改进版 `20261208` | 7,328,926 | `11b001b6c68dd370a251d46f802c8c2941eb419be4db94c63d962b4954844708` |
| N2 `20261215` | 7,436,372 | `33638e760ce386e86897430bc5f12fa183340baee90fa94bc9993b7a2e41790c` |

仅在原 `</body>` 之前插入 `pl-journey-style`（4126–4457 行，40,925 字节）、`pl-journey-script`（4458–5385 行，66,519 字节）及两处分隔换行，共 107,446 字节。去除该增量后，文件与 N1 逐字节相同；旧主应用、数据、增强脚本、国赛层和原始内嵌媒体均未改写。原始文档建议的 Python 断言实际输出 `static asserts OK; new bytes: 102308`；该表达式对字符串取 `len`，输出名称虽为 bytes，数值实际是字符数。`data-testid` 134→144、`data-nx` 32→34、`data-pl-action` 12→12、`aria-label` 137→148。

新增层只写 `pathlab.journey.v1`：`v`、`name`、`current`（首个尚未确认站或 `done`）、`stations[id].{state,step,doneAt}`、`cert.{id,issuedAt}`、`createdAt`、`updatedAt`。旧键的写入仍由原始应用处理。新状态损坏或禁用本地存储时可以在内存学习；禁用后刷新不保证保留。原课程内部的答题、关卡解锁和翻页条件优先，不使用外层进度跳过锁定练习。`file://` 下浏览器或不同文件地址之间不保证共享存档。

## 验证与范围

在 `D:\竞赛` 执行 `node scripts/verify-national-journey.mjs`。本机使用 Node 24.19.0、项目既有 Playwright 与 Edge 159.0.4402.55。测试使用独立临时浏览器上下文，临时目录建于项目根下并在退出时清理。作为站点用户不需要这些工具。

| 检查 | AI 实测 |
| --- | --- |
| 旧层完整性、算法 | 通过。8/8 `selfCheck()`；主图 `seen=4`、`closedPath=8`、`openPath=4`，候选 A=[1,5]、B=[4,4]。不是本轮重测全量工程算法。 |
| 入口、开场 | 通过。首页 1 个主按钮与 3 个辅助图标；原 `nx-opening` 3270+530ms，可跳过和重播；3 秒计时是 `nx-preview` 触发的 `nx-intro` 速览，原品牌动画 1.1s。|
| 八站 | 通过所测路径：9 页新手课、三组导航配对和小镇、四图题、视频跳转/调速/切步暂停/例题、前测选择与后测报告、游戏走格撤销、工作台更换任务/开始预测、自由地图对比。每站前后步切换与复盘点亮，确认数 0→8。没有宣称所有题型、所有游戏关卡或四任务全通。|
| 状态与证书 | 通过。未完成时列出缺站，提前完成末站仍锁定；8/8 后标题聚焦，改名、Esc 回焦、重载、编号稳定；PNG 下载名 `PathLab-结业证书-YYYYMMDD.png`，2048×1448；PDF 打印模拟 1 页 A4 横版，已抽查渲染。|
| 动效 | 通过。实测亮标、地图光带、卡片与证书角度矩阵、玻璃滤镜、翻牌、答对火花；八个路灯与终点闪光、盖章、5 束烟花（环、柳、爆闪），4.3s 截止并移除烟花画布，可重播。减少动态时无烟花画布，证书底图仍由离线绘制程序生成。|
| 布局、网络与浏览器 | 1440×960、1366×768、390×844 视口抽查首页、八站入口和若干后续步骤，无横向溢出，底部控制可操作；已测路径无页面错误、控制台错误或 HTTP(S) 请求。未测真人、读屏器、实体打印、真实手机及所有浏览器兼容性。|

## 变更历史与证据

- E058 `179a9f2`、E059 `1cd2f7c`、E060 `fca3dad`、E061 `db20c8f`、E062 `75e186467ab47b860d926279057c50dbe1d0de69`。详见 [演进索引](evolution-log.md)。C01 复用自检；C02 分步、视觉导航与回放入口；C03 静态复盘与自主点亮。保留共享历史和 U01，未新增独立人类报错或编造复盘数据。
- Prompt 原文快照：[N2](../prompts/sessions/2026-12-15-n2-journey.md) → [图标](../prompts/sessions/2026-12-15-n2-tools.md) → [插画与预告](../prompts/sessions/2026-12-15-n2-finale.md) → [四种动效](../prompts/sessions/2026-12-15-n2-optics.md)。每份有配对 JSONL。前三段为连续追加，未单独形成最终答复；最后一段的末答已在 E063 补入。仅含实际可见文字及附件引用，不是内嵌附件或原生全量导出。

### 新层 ID（`plj-` 前缀）

`plj-certificate`、`plj-charge`、`plj-directory`、`plj-directory-title`、`plj-fir`、`plj-fireworks`、`plj-flag`、`plj-glint`、`plj-heading`、`plj-leaf`、`plj-left`、`plj-locked`、`plj-menu`、`plj-pine`、`plj-refract`、`plj-route`、`plj-start`、`plj-stone`、`plj-student`、`plj-suffix`、`plj-sun`、`plj-tree`、`plj-where`

### 新层 类（`plj-` 前缀）

`plj-academy`、`plj-art`、`plj-bubble`、`plj-card`、`plj-celebrating`、`plj-cert-controls`、`plj-change`、`plj-charged`、`plj-copy`、`plj-current`、`plj-dialog`、`plj-dock`、`plj-download`、`plj-end`、`plj-enter`、`plj-expanded`、`plj-eyebrow`、`plj-filters`、`plj-finish-trail`、`plj-flap`、`plj-flip`、`plj-glow`、`plj-grid`、`plj-guide`、`plj-here`、`plj-hero`、`plj-hint`、`plj-home`、`plj-icon`、`plj-island`、`plj-lab`、`plj-lab-head`、`plj-landing`、`plj-lead`、`plj-line`、`plj-link`、`plj-links`、`plj-list`、`plj-lit`、`plj-live`、`plj-menu`、`plj-mini`、`plj-motto`、`plj-name`、`plj-nav`、`plj-neon`、`plj-neon-road`、`plj-overview`、`plj-paper`、`plj-preview`、`plj-primary`、`plj-private`、`plj-prize-note`、`plj-progress`、`plj-pulse`、`plj-ready`、`plj-recipient`、`plj-reflect`、`plj-reset`、`plj-resume`、`plj-review`、`plj-reward`、`plj-roll`、`plj-route`、`plj-says`、`plj-scrolled`、`plj-sectionhead`、`plj-shimmer`、`plj-sky`、`plj-spark`、`plj-stage`、`plj-stamp`、`plj-step`、`plj-tally`、`plj-toast`、`plj-tools`、`plj-top`、`plj-track`、`plj-verbal`
