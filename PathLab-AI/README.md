# PathLab AI · 工程版

**体验国赛 N2 请从 [仓库首页](../README.md) 开始。** 这里保留课程的 Next.js 工程、类型、契约、测试和锁文件。N2 在独立 HTML 中另有教学与八站交互层；`build:html` 只生成此工程的 `PathLab AI.html`，不会生成或覆盖 N2。

## 本地开发

使用 Node.js ≥ 22.13.0、npm 及 PowerShell，从**仓库根目录**运行。`ci` 会按锁文件重装当前副本的依赖，请在干净副本执行。包装脚本把缓存、临时文件限制在项目内，不自动安装浏览器。

```powershell
.\scripts\Invoke-ProjectNpm.ps1 ci
.\scripts\Invoke-ProjectNpm.ps1 run check
.\scripts\Invoke-ProjectNpm.ps1 run dev
```

开发服务默认绑定 `127.0.0.1:3000`。`check` 包括 Next 路由类型生成、TypeScript、ESLint 与 Node 测试。检查 N2 需要另行运行[独立复算和离线端到端验证](../README.md#verify)。

| 任务 | 入口 |
| --- | --- |
| 读算法和界面 | [领域层](src/domain/) · [应用源码](src/) · [数据契约](contracts/) · [固定样例](fixtures/) |
| 查依赖和测试 | [版本清单](package.json) · [依赖锁](package-lock.json) · [测试](tests/) |
| 核对功能边界 | [设计与证据索引](../docs/README.md) · [可选服务端环境变量](.env.example) |

本地教学默认不调用模型。启用可选服务端复盘前请阅读 [配置与数据边界](../docs/deepseek-setup.md)，不得把真实密钥写入 HTML、客户端变量、对话附件或 Git。
