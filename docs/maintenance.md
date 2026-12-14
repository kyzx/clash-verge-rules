# 日常维护与换机接续

## 换电脑

新电脑按[首页](../README.md)克隆。已有副本时，先检查工作区和远端。工作区干净且分支未分叉时运行以下命令。若有改动或无法快进，保留现场，先核对差异。

```sh
git status -sb
git fetch origin --tags
git switch stable
git merge --ff-only origin/stable
git log -1 --oneline
```

继续未完成的工作时，先在原电脑将已审查、可公开的改动提交并推送到独立候选分支，在新电脑执行 `git fetch origin`，再用 `git switch --track origin/分支名` 首次检出。已存在的分支直接切换并快进。交接分支名、提交、已测项目和未决问题。未提交文件、本机授权、备份和聊天记录不随 Git 同步。

## 修改规则

1. 从最新 stable 创建独立分支，例如 `git switch -c rules/domain-update`。先检查 [source.json](../rules/source.json) 的已有精确域名和后缀覆盖范围。仅添加已审核可公开的域名。
2. 保留原顺序。在末尾 MATCH 之前使用 DOMAIN 或 DOMAIN-SUFFIX，策略为 PROXY，平台为 all，选项为空数组。精确匹配与后缀匹配应分别测试。当前生成器要求平台文件为空。新增直连例外、IP、进程规则或平台差异前，先设计顺序和兼容性，再同步扩展生成器与校验。
3. 更新 [routes.json](../tests/routes.json)，覆盖目标、子域、相似域名及直连对照。按下表生成，检查 `git diff -- rules tests dist`。核对两份列表、模板和实际规则范围。审查通过后才将列表 SHA-256 小写十六进制值单独一行写入 tests/reviewed.sha256，使用 ASCII 或 UTF-8 无 BOM。
4. 仅暂存本次审阅的文件。执行 `git diff --cached --check` 和校验。若 Windows 报字节差异，先确认是否发生 CRLF 转换，不要以重写摘要掩盖差异。CI 扫描已跟踪文件，不能替代人工隐私审查。
5. 在隔离环境测试真实命中，再走[发布流程](release.md)。仅改文档时跳过生成和摘要更新，仍需验证并检查链接。

| 操作 | macOS | Windows PowerShell |
| --- | --- | --- |
| 构建 | `python3 -B scripts/build.py` | `py -3 -X utf8 -B scripts/build.py` |
| 摘要 | `shasum -a 256 dist/*/proxy.list` | `Get-FileHash dist/*/proxy.list -Algorithm SHA256` |
| 校验 | `python3 -B scripts/validate.py` | `py -3 -X utf8 -B scripts/validate.py` |

脚本使用 Python 3 标准库和 Git。Windows 若未安装 py 启动器，可使用指向 Python 3 的 python 命令。校验依赖断言，保持默认非优化模式。
