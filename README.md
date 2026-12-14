# 多设备代理规则同步

在一处维护域名列表，Clash Verge Rev 和 Shadowrocket 从 `stable` 拉取各自的规则。订阅、节点、策略组和备份留在设备上。仅使用规则时，无需安装 Git、Python 或额外的同步程序。

## 从另一台电脑继续

在 GitHub 的 **Code** 菜单复制本仓库的 HTTPS 克隆地址。Windows 在项目父目录打开 PowerShell，安装 Git 后执行以下命令。使用 LF 换行以便按字节校验生成文件。

```powershell
$repo = Read-Host '粘贴本仓库 HTTPS 克隆地址'
git clone --config core.autocrlf=false --branch stable $repo clash-verge-rules
cd clash-verge-rules
git status -sb
```

已有本地副本时，按[日常维护](docs/maintenance.md)同步。用 Codex 打开包含 [AGENTS.md](AGENTS.md) 的仓库根目录，然后发送以下任务。

> 请先阅读 AGENTS.md 和 docs/deployment/Windows.md，确认当前设备和正式分支。仅在这台 Windows 电脑上部署规则。先备份并检查原有例外，冲突时报告差异。完成手动刷新、摘要核对和真实分流测试，失败恢复备份。把结果留在仓库外，不修改中央规则。

## 按任务查阅

| 任务 | 入口 |
| --- | --- |
| 理解规则顺序、同步范围和首版摘要 | [架构](docs/architecture.md) |
| 配置桌面客户端 | [Windows 11](docs/deployment/Windows.md) · [macOS](docs/deployment/macOS.md) |
| 配置手机和平板 | [iPhone 与 iPad](docs/deployment/Shadowrocket.md) |
| 新增域名、生成产物、换机接续 | [维护](docs/maintenance.md) |
| 检查 CI、发布和回退 | [发布](docs/release.md) |

**首次部署前先检查本机的特殊分流。** 桌面模板在共享规则后立即直连，排在它后面的规则将无法命中。
