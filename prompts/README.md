# 从提问到可验证的修改

[全部 57 次输入、218 条可见消息](records.md) · [15 张原始照片](#photos) · [版本索引](../docs/site-history.md) · [参赛包](https://github.com/ljqzs08/PathLab-AI/releases/download/n2-20261219/PathLab_AI_v4_N2.zip)

## 三次由作者引导的纠正

| 作者实际遇到的问题 | 修改与复测 | 提交 |
| --- | --- | --- |
| [离线交付](records.md#offline)：要的是完整网页，收到的却只是地址入口。 | 改为包含课程与运行时的独立 HTML。断网双击，确认可以进入课程，而不是访问本地服务器。 | [`5e369b5`](https://github.com/ljqzs08/PathLab-AI/commit/5e369b54349c5812b296c03f7800732d2bac1dd7) → [`4b11729`](https://github.com/ljqzs08/PathLab-AI/commit/4b117292176d36c9d6fe6b5edaea66131ec21a2b) |
| [辅助复盘](records.md#assist)：改为手动复盘后，独立文件里仍找不到入口。 | 增加常驻按钮，修正激活外链的时机。原轮回归从 312/316 到 316/316。 | [`ce566d2`](https://github.com/ljqzs08/PathLab-AI/commit/ce566d2c877f11f1ae29a8fb7e7a98ff517c477a) → [`8c1e6c9`](https://github.com/ljqzs08/PathLab-AI/commit/8c1e6c9df3178ef42a65542d9a5efbebd9e7eed2) |
| [标题联动](records.md#hover)：点击没有图案，作者又澄清希望「移过去」便触发。 | 先解除对入场动画完成信号的依赖，再改成鼠标移入、触摸按下。核对 [10 个字符的实测记录](../docs/evidence/n2-20261219/interfaces.txt)。 | [`0d55d33`](https://github.com/ljqzs08/PathLab-AI/commit/0d55d330354afd30a4c91699c1925b04794de71e) → [`9b3f500`](https://github.com/ljqzs08/PathLab-AI/commit/9b3f5006951769394149d13016964f4f78f6ef50) → [`210251f`](https://github.com/ljqzs08/PathLab-AI/commit/210251f221c80a54eef0691af34ead12fad68f2d) |

## 八站课程的决策记录

<a id="route"></a>

- **[分步学习](course.md#c1)**：四次连续追加共用 L1012 的阶段答复。首次任务引用的 [N1 基线](https://github.com/ljqzs08/PathLab-AI/blob/213da4aa50260caf5d33b14018074426a8d0e861/国赛/PathLab_AI_v4_国赛版_N1_改进版_20261208.html)、[同名任务书脱敏副本](attachments/n2-brief.txt) 和 [L298 工具栏](attachments/L298-2.png) 可逐项对照。任务书来自同名本地文件，原会话未独立记录其文件哈希。

<a id="preview"></a>

- **[证书预览与标题反馈](course.md#c2)**：[预告](attachments/L1019-2.png)和[标题](attachments/L1019-5.png)是当时的输入。预览与正式签发分开；树木误动由 AI 检图发现，视频里的讨论是复演。

<a id="skip"></a>

- **[跳过和补学](course.md#c3)**：L1269 指向[原说明条](attachments/L1269-2.png)。从 [全部跳过](../docs/evidence/n2-review-20261217/allskip.png) 到 [只漏第 6 站](../docs/evidence/n2-review-20261217/missing.png)，再 [补学](../docs/evidence/n2-review-20261217/fix6.png)、[签发](../docs/evidence/n2-review-20261217/issued.png)，对应 [`9b35fd2`](https://github.com/ljqzs08/PathLab-AI/commit/9b35fd22ee9eb488c9777ca865be3a0a6873edc2) 和演示 05:56–06:56。
- **[日夜切换](course.md#theme)**：对照 [L1422 的位置示意](attachments/L1422-2.png)。[基础工程 C01–C03](engineering.md#engine) 有共享开发轮，不能当作三次独立人类报错。

<a id="correction"></a>
<a id="photos"></a>

## 原始照片与来源

[01](photos/01.png) · [02](photos/02.png) · [03](photos/03.png) · [04](photos/04.png) · [05](photos/05.png) · [06](photos/06.png) · [07](photos/07.png) · [08](photos/08.png) · [09](photos/09.png) · [10](photos/10.png) · [11](photos/11.png) · [12](photos/12.png) · [13](photos/13.png) · [14](photos/14.png) · [15](photos/15.png)

照片与参赛包原图字节相同，是辅助材料，不把它们计作 15 个独立功能。完整包 `05-开发证据/Prompt历史快照.html` 提供分组展开、原文与脱敏文本摘要，以及到相应提交的跳转。GitHub 阅读版按原专题顺序保留角色和行号，只去除行尾空格。记录的阶段性数字和交付状态按发生时间理解。
