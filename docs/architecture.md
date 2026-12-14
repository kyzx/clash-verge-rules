# 规则如何到达每台设备

[有序源](../rules/source.json) → [生成器](../scripts/build.py) → 两份列表及客户端模板 → 候选验证和 CI → stable → 客户端原生刷新。

| 由谁维护 | 内容 |
| --- | --- |
| 公开仓库 | 公共域名、抽象策略、测试、生成器、模板、版本和说明 |
| 桌面客户端 | 订阅、实际代理组、扩展、规则提供器缓存、下载路径和刷新周期 |
| 移动客户端 | 本机配置副本、PROXY 映射、远程规则资源和更新方式 |

## 匹配顺序

v1.0.0 包含 2 条精确域名和 52 条域名后缀，连续使用 PROXY。后缀匹配根域及其子域。第一个全匹配规则决定剩余请求直连。桌面端用一个 `RULE-SET,central-v1,LOCAL_GROUP` 加 `MATCH,DIRECT` 保持这一顺序。原订阅仍能更新，位于兜底后的条目不会命中。

Shadowrocket 用 `FINAL,DIRECT` 兜底。模板在远程列表前为下载主机指定 PROXY，首版列表已覆盖该域名。以后移除相关后缀时应重新审查引导规则。桌面提供器通过本机已有代理组独立下载，避免首次拉取依赖尚未加载的列表。

## 正式下载地址

- Clash Verge Rev 使用 https://raw.githubusercontent.com/kyzx/clash-verge-rules/stable/dist/clash/proxy.list
- Shadowrocket 使用 https://raw.githubusercontent.com/kyzx/clash-verge-rules/stable/dist/shadowrocket/proxy.list

首版两份列表均为 54 行，SHA-256 为 `fc9d9bd48a67ff0b40ce91f6c8b1eb65f433918e3f75da9e4250caace508b295`。后续使用对应正式提交的[审核摘要](../tests/reviewed.sha256)和发布说明。固定标签用于追溯。客户端跟随 stable，缓存可能使不同设备在不同时间生效。

**列表刷新只更新域名内容。** 模板、策略映射、提供器名称、更新周期或规则块数量改变时，要逐端迁移。Git 拉取也不会自动修改客户端配置。
