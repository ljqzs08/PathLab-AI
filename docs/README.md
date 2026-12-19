# 从课堂到源码 · E085

[10 分钟复现](../README.md#quickstart) · [技术文档](../国赛/技术文档.pdf) · [开发对话](../prompts/README.md) · [工程版](../PathLab-AI/README.md)

[单文件](../国赛/PathLab_AI_v4_国赛版_N2_20261215.html) 同时是可运行的作品和源码。大文件建议下载后用文本编辑器按函数名查找。行号对应 SHA-256 以 `57252aaf` 开头的提交版。

| 读代码时的问题 | 位置 | 怎样复核 |
| --- | --- | --- |
| 两种算法怎么选下一格？ | `runAstar` 2585，`runBfs` 2607 | [独立复算](../scripts/check-n2.py)，逐个核对已选节点与展开数 |
| 加大启发式权重会怎样？ | `selfCheck` 2649，`lensRun` 2670 | 第 8 次选择发生分歧，关门图路线从 10 变为 12 步 |
| 刷新、跳过、补学怎么处理？ | `readJourney` 4633，`advance` 5030，`showMissing` 5321 | [八站回归](../scripts/verify-n2.cjs)：漏第 6 站不签发，补齐后再签发 |
| 为什么不用点击就能预览？ | 标题 `pointerenter` 5734；站点联动 5777 | [接口回归](../scripts/verify-interfaces.cjs)：鼠标划过 10 个字符，学习进度不变 |

## 工程设计与历史基线

- [架构](architecture.md) · [产品规格](product-spec.md) · [验收约定](acceptance.md) · [关卡](levels.md) · [自由地图](playground-spec.md)
- [状态机](state-machine.md) · [事件](events.md) · [本机存储](storage.md) · [复盘契约](ai-contract.md) · [手动复盘](web-review-guide.md) · [可选服务端](deepseek-setup.md)
- [核验边界](progress-status.md) · [完整演进](evolution-log.md) · [版本索引](site-history.md) · [八站实测数据](evidence/n2-20261219/station-shots.json)

## 需要复查制作过程时

- [整理前的 150 次提交](https://github.com/ljqzs08/PathLab-AI/tree/fd31443bacdaf7d4627d860d1aaa8f5383f575da)：含 [技术文档排版源稿](https://github.com/ljqzs08/PathLab-AI/tree/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/techdoc_20261219_r2)、[介绍源稿](https://github.com/ljqzs08/PathLab-AI/tree/fd31443bacdaf7d4627d860d1aaa8f5383f575da/国赛/intro_20261219)、[配音工具](https://github.com/ljqzs08/PathLab-AI/tree/fd31443bacdaf7d4627d860d1aaa8f5383f575da/tools/video-dub)和[双版本打包工具](https://github.com/ljqzs08/PathLab-AI/tree/fd31443bacdaf7d4627d860d1aaa8f5383f575da/scripts/n2-review-20261219)。这些历史工具需要当时的本地资料，不是当前的启动依赖。
- 直接验证交付物请用 [README 命令](../README.md#verify)。包内 `04-源码与演进/还原源码.py` 可从随附的去重源码档案还原；仓库校验器从 Git 对象核对历史。两条路径都以最终 HTML 字节一致为准。
