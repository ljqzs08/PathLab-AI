# PathLab AI · 网站版本与源码沿革

[当前作品](../README.md) · [逐轮 Prompt](../prompts/README.md) · [全部 Git 提交](https://github.com/ljqzs08/PathLab-AI/commits/main/) · [整理前的完整文件树](https://github.com/ljqzs08/PathLab-AI/tree/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72)

截至 12 月 15 日，四条主要网页路径共 **29 份内容不同的单文件**。下表从真实提交反查，不把复制、打包、改说明或旧地址入口算成网站迭代。选「查看文件」后使用 **Download raw file**，保存为 `.html` 在电脑打开；GitHub 不会在文件页运行它。要还原当时的整个工程，打开对应的 Git 提交再选 **Browse files**，不必重置现有工作区。

## 12 月 19 日 · 从 E066 到 E085

当前[网页](../国赛/PathLab_AI_v4_国赛版_N2_20261215.html)保留原文件名。`E081` 是动效选样，`E082` 才把它用于作品，不重复计数。完整包与 Git 仓库都能按顺序复放这 5 次网页改动。

| 阶段 | 改动与提交 | 可核对的差异 |
| --- | --- | --- |
| E080 | [`aeb82bf`](https://github.com/ljqzs08/PathLab-AI/commit/aeb82bfad92217d9b4cf717ec1001ffdd8da7a83) 首页突出 A* 路径学习实验室 | [标题文案](assets/n2/home-copy-20261219.patch) |
| E082 | [`4f96efe`](https://github.com/ljqzs08/PathLab-AI/commit/4f96efe4e8f03786f2970aaf4826d07b384208bf) 采用 [`63c134a`](https://github.com/ljqzs08/PathLab-AI/commit/63c134a11eb2835a440d72a242738d7c98264c78) 的动效选样 | [星号与导览](assets/n2/home-motion-preview-20261219.patch) |
| E083 | [`0d55d33`](https://github.com/ljqzs08/PathLab-AI/commit/0d55d330354afd30a4c91699c1925b04794de71e) 逐字图案 | [交互增量](assets/n2/title-clicks-20261219.patch) |
| E084 | [`9b3f500`](https://github.com/ljqzs08/PathLab-AI/commit/9b3f5006951769394149d13016964f4f78f6ef50) 修正动效未触发 | [解除入场依赖](assets/n2/title-click-repair-20261219.patch) |
| E085 | [`210251f`](https://github.com/ljqzs08/PathLab-AI/commit/210251f221c80a54eef0691af34ead12fad68f2d) 鼠标划过即响应 | [悬停与触摸](assets/n2/title-hover-20261219.patch) |

## 先看版本之间的关系

- [v2](https://github.com/ljqzs08/PathLab-AI/releases/tag/v2.0.0) 和 [v3](https://github.com/ljqzs08/PathLab-AI/releases/tag/v3.0.0) 保留原附件。[2026-11-15 正式包](https://github.com/ljqzs08/PathLab-AI/releases/tag/formal-submission-20261115) 与 [12 月 18 日版](https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261218) 均为历史版本。[12 月 19 日版](https://github.com/ljqzs08/PathLab-AI/releases/tag/n2-20261219) 是当前交付。原网站改版前的[单独底稿](https://github.com/ljqzs08/PathLab-AI/blob/5ddf101641521710fe380a28bb8ca7f9b8917427/output/backups/PathLab_AI_v4_optimized_final.before-ui-20261115.html)不计入下表。
- 用锁文件重建基础工程，得到的 7,012,359 字节 HTML 与 `33da034` 完全相同。它不是整个 N2。对比两版内嵌的主运行脚本，差异是 6 段教学文字，涉及最短性前提、绕行和学习反馈。界面增强、国赛实验和八站进度另有对应代码与提交。
- 从 `179a9f2` 到 `0fc2a07`，每一版 N2 都保留 `213da4a` 的 N1 内容，新增的学习层在 `</body>` 前。第一个 N2 提交含完整 HTML，因为它从已有 N1 分出；下方命令会逐一比对这九个版本和 N1 的原始字节，验证这一继承关系。

## 自己核对

完整 Git 检出后，在根目录运行 `python -B scripts/verify-n2-history.py`（Git + Python 3.9 以上，无第三方 Python 包）。它从 Git 对象检查网页谱系、会话文本、附件与成品一致性，并调用独立复算。GitHub 自动生成的源码 ZIP 没有 `.git`，只体验课程请直接用 [N2 单文件](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab-AI-N2.html)。

若要另验源码构建，请在**干净副本**执行以下命令。核验器发现新生成的基础 HTML 时会与历史原件逐字节比对。构建不是体验 N2 的前置条件。

```powershell
.\scripts\Invoke-ProjectNpm.ps1 ci
.\scripts\Invoke-ProjectNpm.ps1 run build:html
python -B scripts/verify-n2-history.py
```

按提交与文件字节可以核查演进，不能据此证明每行代码的原创性或第三方素材的使用权。网站采用 React 等依赖；下表只描述本项目有实际证据的改动。

## 国赛 N2 · 9 版

| 日期 | 版本变更 | Git 提交 | 原版 HTML |
| --- | --- | --- | --- |
| 2026-12-15 | 八站路线与独立进度 | [`179a9f2`](https://github.com/ljqzs08/PathLab-AI/commit/179a9f215cdd376ccc0854a050781431c34046f8) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/179a9f215cdd376ccc0854a050781431c34046f8/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 站末确认与分步引导 | [`1cd2f7c`](https://github.com/ljqzs08/PathLab-AI/commit/1cd2f7cae05ca1e1752b5776bd56718403df9666) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/1cd2f7cae05ca1e1752b5776bd56718403df9666/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 证书和里程碑 | [`fca3dad`](https://github.com/ljqzs08/PathLab-AI/commit/fca3dad202e3a84b917eec1b7ffb85a2ba08a1ba) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/fca3dad202e3a84b917eec1b7ffb85a2ba08a1ba/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 插画与奖励预告 | [`db20c8f`](https://github.com/ljqzs08/PathLab-AI/commit/db20c8fcf5cae6b11d890720ce6988ddf5c3fe01) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/db20c8fcf5cae6b11d890720ce6988ddf5c3fe01/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 动效与减少动态适配 | [`75e1864`](https://github.com/ljqzs08/PathLab-AI/commit/75e186467ab47b860d926279057c50dbe1d0de69) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/75e186467ab47b860d926279057c50dbe1d0de69/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 只预览，不签发 | [`1414b8f`](https://github.com/ljqzs08/PathLab-AI/commit/1414b8ff97d1aa55b1a4230d850877cf6b0f1e71) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/1414b8ff97d1aa55b1a4230d850877cf6b0f1e71/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 标题联动与星光范围修正 | [`8c80a50`](https://github.com/ljqzs08/PathLab-AI/commit/8c80a501f64a773b095e4ffe8ad62acea6387293) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/8c80a501f64a773b095e4ffe8ad62acea6387293/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 跳过、补学和撤销 | [`9b35fd2`](https://github.com/ljqzs08/PathLab-AI/commit/9b35fd22ee9eb488c9777ca865be3a0a6873edc2) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/9b35fd22ee9eb488c9777ca865be3a0a6873edc2/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |
| 2026-12-15 | 首页日夜切换 | [`0fc2a07`](https://github.com/ljqzs08/PathLab-AI/commit/0fc2a070a5152342039933535ced9b86366ca2ab) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/0fc2a070a5152342039933535ced9b86366ca2ab/国赛/PathLab_AI_v4_国赛版_N2_20261215.html) |

## 国赛 N1 改进版 · 9 版

| 日期 | 版本变更 | Git 提交 | 原版 HTML |
| --- | --- | --- | --- |
| 2026-12-12 | N1 桌面基线 | [`071fcc5`](https://github.com/ljqzs08/PathLab-AI/commit/071fcc544e73e9dd83234f8b12da4ce3261ba4a5) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/071fcc544e73e9dd83234f8b12da4ce3261ba4a5/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-12 | 预测、双门回放与练习 | [`5755607`](https://github.com/ljqzs08/PathLab-AI/commit/5755607891c5dc81da1ae2b3f72006823f5f5b9b) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/5755607891c5dc81da1ae2b3f72006823f5f5b9b/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-12 | 开场首题 | [`4eb192b`](https://github.com/ljqzs08/PathLab-AI/commit/4eb192b75fa45639623b1f3233a7798e42e25b4a) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/4eb192b75fa45639623b1f3233a7798e42e25b4a/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-12 | 一格墙的反例实验 | [`0a7ff5c`](https://github.com/ljqzs08/PathLab-AI/commit/0a7ff5cc9df45b026f932b9995b9766ed1dc2324) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/0a7ff5cc9df45b026f932b9995b9766ed1dc2324/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-12 | 八站联动与计数对照 | [`a3085bb`](https://github.com/ljqzs08/PathLab-AI/commit/a3085bbeee71af220193f50cbc1f8551a575011b) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/a3085bbeee71af220193f50cbc1f8551a575011b/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-12 | 路线明信片 | [`e888752`](https://github.com/ljqzs08/PathLab-AI/commit/e888752eb722aee4299c2ae9b6a8d775fcad2f7e) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/e888752eb722aee4299c2ae9b6a8d775fcad2f7e/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-13 | 逐步回看与同长路线 | [`368bb0e`](https://github.com/ljqzs08/PathLab-AI/commit/368bb0eb05578d7cd16697407416c9548d036955) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/368bb0eb05578d7cd16697407416c9548d036955/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-13 | 启发式权重分歧 | [`7e82c5e`](https://github.com/ljqzs08/PathLab-AI/commit/7e82c5e0ed9e70dd77ec96d18b14af3612cafb33) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/7e82c5e0ed9e70dd77ec96d18b14af3612cafb33/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |
| 2026-12-13 | 精简首页与页脚 | [`213da4a`](https://github.com/ljqzs08/PathLab-AI/commit/213da4aa50260caf5d33b14018074426a8d0e861) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/213da4aa50260caf5d33b14018074426a8d0e861/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html) |

## 交互增强版 · 2 版

| 日期 | 版本变更 | Git 提交 | 原版 HTML |
| --- | --- | --- | --- |
| 2026-11-15 | 零基础交互与界面增强 | [`39e51b2`](https://github.com/ljqzs08/PathLab-AI/commit/39e51b2947b6fb91b6dd646dc6db64c8164a51d8) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/39e51b2947b6fb91b6dd646dc6db64c8164a51d8/PathLab_AI_v4_optimized_final.html) |
| 2026-11-15 | 修复手动复盘入口 | [`8c1e6c9`](https://github.com/ljqzs08/PathLab-AI/commit/8c1e6c9df3178ef42a65542d9a5efbebd9e7eed2) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/8c1e6c9df3178ef42a65542d9a5efbebd9e7eed2/PathLab_AI_v4_optimized_final.html) |

## 基础工程 · 9 版

| 日期 | 版本变更 | Git 提交 | 原版 HTML |
| --- | --- | --- | --- |
| 2026-10-17 | 完整离线网站，替代旧的地址入口 | [`4b11729`](https://github.com/ljqzs08/PathLab-AI/commit/4b117292176d36c9d6fe6b5edaea66131ec21a2b) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/4b117292176d36c9d6fe6b5edaea66131ec21a2b/PathLab-AI/PathLab%20AI.html) |
| 2026-10-17 | 地图预测与回放 | [`16138c2`](https://github.com/ljqzs08/PathLab-AI/commit/16138c27cbc9239d1818fce481ecfee634169ee1) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/16138c27cbc9239d1818fce481ecfee634169ee1/PathLab-AI/PathLab%20AI.html) |
| 2026-10-17 | 自由改图与双算法实验 | [`c51334d`](https://github.com/ljqzs08/PathLab-AI/commit/c51334d001fb7a5a3c67e0f072f09e4eff392a6a) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/c51334d001fb7a5a3c67e0f072f09e4eff392a6a/PathLab-AI/PathLab%20AI.html) |
| 2026-10-17 | 可选的服务端复盘 | [`d235a91`](https://github.com/ljqzs08/PathLab-AI/commit/d235a91514014c10ed4ef68733f8a6536080c0ee) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/d235a91514014c10ed4ef68733f8a6536080c0ee/PathLab-AI/PathLab%20AI.html) |
| 2026-10-17 | 无需密钥的手动复盘 | [`ce566d2`](https://github.com/ljqzs08/PathLab-AI/commit/ce566d2c877f11f1ae29a8fb7e7a98ff517c477a) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/ce566d2c877f11f1ae29a8fb7e7a98ff517c477a/PathLab-AI/PathLab%20AI.html) |
| 2026-11-10 | 零基础入门与数字解释 | [`87874dd`](https://github.com/ljqzs08/PathLab-AI/commit/87874dd0cb5c24b7ef0c29e4c174985dfd055d04) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/87874dd0cb5c24b7ef0c29e4c174985dfd055d04/PathLab-AI/PathLab%20AI.html) |
| 2026-11-11 | 学前学后对照与误区诊断 | [`5571d33`](https://github.com/ljqzs08/PathLab-AI/commit/5571d33cdb1479f15bfc7f6602a341b6eaf064f5) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/5571d33cdb1479f15bfc7f6602a341b6eaf064f5/PathLab-AI/PathLab%20AI.html) |
| 2026-11-14 | 八站课程、视频与游戏 | [`a2f6951`](https://github.com/ljqzs08/PathLab-AI/commit/a2f6951c9de0d907af949a345f4377af2f9eb2cb) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/a2f6951c9de0d907af949a345f4377af2f9eb2cb/PathLab-AI/PathLab%20AI.html) |
| 2026-11-14 | 先认识 A*，再使用 g、h、f | [`33da034`](https://github.com/ljqzs08/PathLab-AI/commit/33da034bcafc27868f658119bccc06f7979327e3) | [查看文件](https://github.com/ljqzs08/PathLab-AI/blob/33da034bcafc27868f658119bccc06f7979327e3/PathLab-AI/PathLab%20AI.html) |
