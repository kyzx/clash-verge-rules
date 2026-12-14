# 多设备代理规则同步

在一处维护域名列表，Clash Verge Rev 和 Shadowrocket 从 `stable` 拉取各自的规则。订阅、节点、策略组和备份留在设备上。仅使用规则时，无需安装 Git、Python 或额外的同步程序。

## 常用任务快捷入口

在 GitHub 打开下方任务，点击代码块右上角的复制按钮，再粘贴到 Codex。首次部署时可以直接打开一个空的本地项目。新增规则和发布版本需要先填写代码块中的【】。

| 复制提示词 | 使用场景 |
| --- | --- |
| [Windows 11 首次部署](prompts/windows.md) | 在本机接入 Clash Verge Rev，空项目也可使用 |
| [Mac 首次部署](prompts/macos.md) | 在本机接入 Clash Verge Rev，空项目也可使用 |
| [新电脑接续项目](prompts/handoff.md) | 只准备工作区，不改代理配置 |
| [新增代理规则](prompts/add-rule.md) | 粘贴后填写目标，仅准备候选变更 |
| [检查同步状态](prompts/check-sync.md) | 只读诊断，不主动刷新 |
| [发布新版本](prompts/release.md) | 粘贴后填写候选和版本，发送即授权发布指定变更 |

## 手动克隆项目

在 GitHub 的 **Code** 菜单复制本仓库的 HTTPS 克隆地址。Windows 在项目父目录打开 PowerShell，安装 Git 后执行以下命令。使用 LF 换行以便按字节校验生成文件。

```powershell
$repo = Read-Host '粘贴本仓库 HTTPS 克隆地址'
git clone --config core.autocrlf=false --branch stable $repo clash-verge-rules
cd clash-verge-rules
git status -sb
```

已有本地副本时，按[日常维护](docs/maintenance.md)同步。用 Codex 打开包含 [AGENTS.md](AGENTS.md) 的仓库根目录。

## 按任务查阅

| 任务 | 入口 |
| --- | --- |
| 理解规则顺序、同步范围和首版摘要 | [架构](docs/architecture.md) |
| 配置桌面客户端 | [Windows 11](docs/deployment/Windows.md) · [macOS](docs/deployment/macOS.md) |
| 配置手机和平板 | [iPhone 与 iPad](docs/deployment/Shadowrocket.md) |
| 新增域名、生成产物、换机接续 | [维护](docs/maintenance.md) |
| 检查 CI、发布和回退 | [发布](docs/release.md) |

**首次部署前先检查本机的特殊分流。** 桌面模板在共享规则后立即直连，排在它后面的规则将无法命中。
