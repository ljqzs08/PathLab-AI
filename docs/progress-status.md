# N2 版本与证据边界

**2026-12-18** · [国赛入口](../00-正式参赛入口.md) · [本轮复现](../README.md#verify) · [演进记录](evolution-log.md)

当前评审对象是 N2 单文件，源站最后一次功能修改为 [`0fc2a07`](https://github.com/ljqzs08/PathLab-AI/commit/0fc2a070a5152342039933535ced9b86366ca2ab)。2026-11-15 正式包、N1 以及 Next 工程生成的 HTML 均不是它。此前状态按 [E074 时的进度记录](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/docs/progress-status.md) 保留，不把旧测试数字当作本次测试。

## 网站与工程是两种索引

| 网站迭代 | 需求与变更 | 能复核什么 |
| --- | --- | --- |
| [E058–062](../prompts/README.md#route) | 分步、确认、证书与反馈 | 前四次输入共享一次阶段答复，保留作者返工要求和 AI 自测修正 |
| [E063–064](../prompts/README.md#preview) | 预览与标题联动 | 预览不签发，站序和树木位置由 AI 检图修正 |
| [E065](../prompts/README.md#skip) | 跳过、重开、补学 | 作者明确签发顺序，缺一站时不能领证 |

原工程功能链有代码、测试和对话来源：[C01 算法](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/prompts/submission/C01-algorithms.md)、[C02 预测与回放](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/prompts/submission/C02-prediction-replay.md)、[C03 条件实验与复盘](https://github.com/ljqzs08/PathLab-AI/blob/25d1aa858cc4dce4d90e1bf4f6455d9901c59a72/prompts/submission/C03-reflection.md)。其中部分开发使用同一段连续对话，不是三次独立的用户报错。另见[作者实际引导的纠正](../prompts/README.md#correction)。

由 AI 执行的复算和浏览器测试不替代真人验收。参赛包展示了三条 N2 迭代，不声称每条都有独立人工报错，也不代替赛事方对 Prompt 完整性、视频及素材使用权的判断。
