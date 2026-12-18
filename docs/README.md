# 从课堂到源码

[体验 N2](../README.md#quickstart) · [技术文档](../国赛/技术文档.pdf) · [工程运行方式](../PathLab-AI/README.md) · [开发对话](../prompts/README.md)

## 在同一个 HTML 中找代码

下面的行号固定到网页提交 `0fc2a07`。GitHub 可能不渲染整个大文件，下载[单文件](../国赛/PathLab_AI_v4_国赛版_N2_20261215.html)后按函数名搜索即可。

| 问题 | 源码位置 | 复核方法 |
| --- | --- | --- |
| 最短路与展开数如何核对？ | [`selfCheck`、`lensRun`](https://github.com/ljqzs08/PathLab-AI/blob/0fc2a070a5152342039933535ced9b86366ca2ab/国赛/PathLab_AI_v4_国赛版_N2_20261215.html#L2649-L2678) | [读取网页地图独立计算](../国赛/techdoc_20261216/src/check_n2.py)，试算两种权重第 8 次选择的分歧 |
| 刷新怎样恢复进度？ | [`readJourney`](https://github.com/ljqzs08/PathLab-AI/blob/0fc2a070a5152342039933535ced9b86366ca2ab/国赛/PathLab_AI_v4_国赛版_N2_20261215.html#L4616-L4645) | 第 2 站刷新，核对当前站与已确认站数 |
| 跳过算不算完成？ | [`advance`、`changeRound`](https://github.com/ljqzs08/PathLab-AI/blob/0fc2a070a5152342039933535ced9b86366ca2ab/国赛/PathLab_AI_v4_国赛版_N2_20261215.html#L5013-L5058) | [跳过第 6 站再补学](../prompts/README.md#skip)，验证发证条件与重开撤销 |
| 预览会不会改记录？ | [离线交互验证](../国赛/techdoc_20261216/src/verify_n2.cjs) | 零进度预览，不签发；主题切换不应改变学习记录 |

## 工程设计与历史基线

- [架构](architecture.md) · [产品规格](product-spec.md) · [验收约定](acceptance.md) · [关卡](levels.md) · [自由地图](playground-spec.md)
- [状态机](state-machine.md) · [事件](events.md) · [本机存储](storage.md) · [复盘契约](ai-contract.md) · [手动复盘](web-review-guide.md) · [可选服务端](deepseek-setup.md)
- [进度与证据边界](progress-status.md) · [演进日志](evolution-log.md) · [八站截图索引](../国赛/techdoc_20261216/out/station-shots.json) · [核心包逐项校验](evidence/n2-review-20261217/复核.json)

上述工程规格按写作阶段保留。N2 的网页行为以本页链接的单文件为准，文档中的截图、测试样例和自动化证书不是个人成绩。

## 查旧版本，不必在主目录里找副本

[整理前的完整文件树](https://github.com/ljqzs08/PathLab-AI/tree/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72) 保留 E074 及以前的证据，包括 [PDF 排版与采集源稿](https://github.com/ljqzs08/PathLab-AI/tree/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/techdoc_20261216/src)、[作品介绍源稿](https://github.com/ljqzs08/PathLab-AI/tree/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/国赛/N2作品介绍源稿-20261217)、[原始校验器](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/scripts/verify-n2-core-20261217.py) 和 [旧版材料导航](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/archive/README.md)。旧校验器还依赖本地归档文件；只检出 Git 请用[当前复核命令](../README.md#verify)。

```powershell
git log --oneline -- 国赛/PathLab_AI_v4_国赛版_N2_20261215.html
git show 9b35fd2 --stat
git ls-tree --name-only 25d1aa8:国赛
```
