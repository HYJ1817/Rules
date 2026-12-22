# 维护说明

## 维护等级

| 等级 | 内容 | 复核触发 |
|---|---|---|
| 低 | Tailscale 通用域名/网段、固定的个人用途分组、五组服务快照 | 网络结构、服务域名或个人需求改变；服务快照按需人工复查刷新 |
| 中 | personal.list 中服务补丁、媒体增量、Emby 服务列表 | 新站点、域名轮换、连接异常 |
| 高 | Keep 界面字段、云盘响应改写、功能脚本 | App 升级、接口返回结构改变、QX 执行契约变化 |
| 上游负责 | 大型 blackmatrix7 合集、解析器、WeatherKit、BoxJS、Sub-Store、大型去广告合集、fw-modules | 上游发布；重大变化先审差异 |

低维护不等于不需要检查。域名规则只表达流量去向，不保证对应服务可用。

## 文件职责

personal.list：特别零散的规则合并在一处，使用注释分段。需要多个策略，不能用 force-policy 覆盖整个文件。

media-extra.list：只存现有模块没有完全承接的个人媒体范围。媒体统一 Emby。宽关键词可能覆盖模块之外的域名，因此不会仅凭有交集就删除。

emby.list：对旧仓忠实复制，保留 25 条 DOMAIN-SUFFIX 和 2 条 DOMAIN-KEYWORD。文件无策略列，配置阶段需资源解析器和目标策略。当前仓库的用途决定为 Emby，不能从原配置的 proxy 自动继承到新方案。

services-ai.list、services-tiktok.list、services-github.list、services-x.list、services-telegram.list：五组主固定服务快照，按既有相对顺序及实际策略列使用。TikTok 与 GitHub 独立文件可分别设 force-policy=TikTok/GitHub。services-apps.list 只保留为自动生成的混合策略兼容入口，不能加统一 force-policy，不与独立文件同时启用，不手工编辑。personal/media 与五组 services 的精确异策略冲突和有意交集顺序回归见 metadata/routing-exceptions.json。不要为减少引用而跨合集重排；更新与署名要求见 [services.md](services.md) 和 [licenses/README.md](../licenses/README.md)。

Keep、123 云盘和网易云三个重写片段都携带 hostname。Keep、123 云盘片段引用本仓脚本；网易云片段来自 MIT 备份并指向 `scripts/wyyad.js`，需要启用资源解析器处理其 host 拒绝规则。网易云上游备份更新时人工核对脚本校验、片段差异与MIT声明，再同步。

## 当前脚本边界

- 123pan-adblock.js 在当前响应体模式主要做 JSON 字段清理。内部路径/域名表不意味着配置已全局覆盖那些服务；通用 list 字段清理可能误伤内容，升级前需真实脱敏样本。
- 123pan-qx-enhanced.js 包含会员展示字段与部分回包替换；不代表取得服务端会员权益。异常 JSON、null、数组及目标 QX 返回契约尚未实机验证。
- tx-rex-bridge.js 继续在原项目维护，本仓不复制协议常量、游客会话、图片 key 或运行日志。
- 青春版云盘脚本及桥 .bak 不是本轮默认迁移资产，没有删除原文件。

## 重叠与不可用引用

1. 本地 Keep 8 条与独立 KeepAds 重叠；大合集已有 Keep 排除参数。配置阶段需要选择主来源，不能把本仓片段直接叠加启用后声称兼容。
2. Reheji 与 baby 都覆盖部分 RevenueCat 请求。标签 alisttool 不代表仅影响一个 App。
3. iTunes.js 拦截通用收据接口，不只影响标签所写应用；另一个 BuyiTunes 引用在导出中已停用。
4. 网易云 wyy.quanx.conf、rwmm.js 两项启用引用当次均为 404；微博引用也 404 但已停用。未把错误响应镜像为本仓脚本。
5. TestFlight sgmodule 内含 Surge cron；rewrite_remote 转换不负责安装该任务，不能视为 QX 已配置自动刷新。
6. 141 个二级脚本候选在审查时可下载，只证明链接可获取，不是设备实际运行数量或安全证明。

## 隐私和回滚

原导出、节点、订阅、证书口令、p12、token、运行 prefs、游客会话、带签名播放链接都不进入仓库。个人端点在 routing-map 只登记原行号与留本地原因，不输出匹配值。

后续更新先运行静态检查，再审 diff。跨来源、跨执行阶段或来源不明的条目不能只按文本排序去重。规则迁远程会改变本地/远程层级；应保留旧配置用于回滚，并在真机确认命中后再切换。
