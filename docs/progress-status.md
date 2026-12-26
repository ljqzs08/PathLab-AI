# 国赛 N2 · 交付基线与证据边界

[参赛入口](../00-正式参赛入口.md) · [源代码定位](README.md) · [演进记录](evolution-log.md)

| 项目 | 基线 | 可核对内容 |
| --- | --- | --- |
| E085 网页 | [`210251f`](https://github.com/ljqzs08/PathLab-AI/commit/210251f221c80a54eef0691af34ead12fad68f2d) | [单文件](../国赛/PathLab_AI_v4_国赛版_N2_20261215.html)，7,476,567 字节。依次应用 5 个补丁可从 E066 重建。 |
| E104 / E109 文档 | [`e6c73bd`](https://github.com/ljqzs08/PathLab-AI/commit/e6c73bd41238ca3eb735b15bf0997bdd68583e18) / [源稿 `e891b77`](https://github.com/ljqzs08/PathLab-AI/commit/e891b7789899968f3629832ee682cd2e6c013d19) | [技术文档](../国赛/技术文档.pdf) 30 页，第 18 页说明开发记录与提交的对应关系，第 30 页列出复核文件；[作品介绍](../国赛/作品介绍.pdf) 14 页，含开门实验和 AI 辅助测试。 |
| E093 视频 | [`5de0e6c`](https://github.com/ljqzs08/PathLab-AI/commit/5de0e6ca273e0b93a8d09d5adef2fe0d9ca60fc3) | 7 分钟中文配音，132 条[字幕](../国赛/同步字幕.srt)。独立 MP4 通过 Release 分发。 |
| E105 带视频包 | [2026-12-25 校验表](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/SHA256SUMS.txt) | `PathLab_AI_v4_N2.zip` 共 57 项，145,370,512 字节。仅技术 PDF 更新，网页、视频和历史快照不变。 |
| E106 Release 同步包 | [n2-20261219](https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261219) | `PathLab_AI_v4_N2.zip` 共 57 项，145,353,350 字节；SHA-256 `832d81b2f6ea3f921c45f98f984d4b573b94b5bd55ab57ccfcc959c7190eed3b`。包内 Git 历史 161 条至 `e27fcae`，本地 ZIP 与 Release 资产已逐字节摘要一致。 |
| E107 同步记录 | [n2-20261219](https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261219) | 带视频包 57 项；最终同步将使包内 Git 历史与 GitHub main 同步至 165 条提交。ZIP、Release 说明与 SHA-256 校验表以远端回读为准。 |
| E110 作品介绍更新 | [带视频版](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab_AI_v4_N2.zip) | 2026-12-26，57 项，145,497,364 字节，SHA-256 `d6f1a1ba8e115b3694412cdce585f968a917199c29fc0973cf41fa761ab08295`。包内 Git 日志保留 `d9fd81c` 时的 165 条，后续文档迭代见 main。 |
| E094 评审副本 | [`fd31443`](https://github.com/ljqzs08/PathLab-AI/commit/fd31443bacdaf7d4627d860d1aaa8f5383f575da) | 材料制作时的 150 次提交、29 份网页和 5 次增量。后续仓库整理不倒填进冻结文件。 |

[开发记录](../prompts/README.md)区分作者纠正与 AI 自测。[C01 算法、C02 预测回放、C03 条件实验和复盘](../prompts/engineering.md#engine)的工程实现与验证可追溯，部分对话共享；另有单文件交付、辅助复盘和标题触发三条用户引导的纠正。

[浏览器行为](evidence/n2-20261219/behavior.txt)、[接口](evidence/n2-20261219/interfaces.txt)、[独立复算](evidence/n2-20261219/independent.txt)为包内 AI 自动化记录，不等于真人课堂、真实移动设备或赛事平台验收。结业表示八站确认，不代表掌握程度。
