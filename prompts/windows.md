# Windows 11 首次部署

在本机接入 Clash Verge Rev，空项目也可使用。复制下面整个代码块，粘贴到 Codex。

```text
我的目标是仅在这台 Windows 11 上部署共享代理规则。
请直接在当前电脑接续 GitHub 公开仓库 kyzx/clash-verge-rules。
先检查当前目录和子目录是否已有该仓库。没有时使用 Git 和 GitHub HTTPS 地址克隆 stable 到独立子目录 clash-verge-rules，克隆时设置 core.autocrlf=false。已有副本时保留本地改动，核对远端和最新 origin/stable，不强制重置。
请读取正式分支的 AGENTS.md、README.md、docs/architecture.md 和 docs/deployment/Windows.md，按文档实际操作。

1. 核对系统、Clash Verge Rev 和 Mihomo 版本、活动订阅及策略组。若已接入 central-v1，先比对和刷新，避免重复配置。
2. 修改前在仓库外私有目录备份配置和扩展，验证可恢复。检查真实分流和原有例外，若直连兜底会使重要规则失效，先报告冲突并保留现状。
3. 按正式模板合并订阅扩展，在本机映射 LOCAL_GROUP。保留订阅、节点、系统代理、DNS、TUN 和其他提供器。验证候选后重载，使用 86400 秒原生更新，不安装后台程序。
4. 手动刷新 central-v1，核对时间、条数及当前正式摘要。在 PowerShell 下核对缓存文件的 Get-FileHash SHA256 值。对照真实连接确认 ChatGPT、Google、YouTube 走目标组，百度直连。分别标明应用登录和每日自动刷新是否实测。
5. 改造失败则恢复备份并复测。用中文报告结果、备份位置和待验项。保密本机信息，不修改或推送中央规则。
```
