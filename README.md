# Rules

个人 Quantumult X 分流与重写片段。将零散规则按用途归并，并按需保存少量固定服务快照，保留清晰的来源、许可、维护边界和隐私隔离。

完整私人配置、订阅、证书和节点不进入本仓。文件通过静态检查不等于 QX 真机已验证。

## 目录

| 路径 | 用途 | 维护方式 |
|---|---|---|
| [rules/personal.list](rules/personal.list) | AI/Grok/X、Binance/TED、Tailscale、屏蔽与直连补丁，共 35 条 | 混合策略，按需求维护，不加统一 force-policy |
| [rules/media-extra.list](rules/media-extra.list) | 站点轮换、PikPak/迅雷及媒体 CDN 增量，共 32 条 | 全部归 Emby；fw-modules 已覆盖部分不重复维护 |
| [rules/emby.list](rules/emby.list) | 从旧 Emby- 仓库逐字节复制的 27 条启用规则 | 保持原始两列 DOMAIN 格式；引用需资源解析器和目标策略 |
| [rules/services-ai.list](rules/services-ai.list) | OpenAI、Claude、Gemini 固定快照，共 51 条 | 全部 AI；手动复查更新 |
| [rules/services-tiktok.list](rules/services-tiktok.list) | TikTok 固定快照，共 35 条 | 全部 TikTok；可设 force-policy=TikTok |
| [rules/services-github.list](rules/services-github.list) | GitHub 固定快照，共 31 条 | 全部 GitHub；可设 force-policy=GitHub |
| [rules/services-x.list](rules/services-x.list) | Twitter 固定快照，33 条 | 全部 X/Facebook |
| [rules/services-telegram.list](rules/services-telegram.list) | Telegram 固定快照，40 条 | 全部 Telegram |
| [licenses/](licenses/) | 服务快照的上游许可、署名、修改及冲突说明 | 许可原文与来源边界 |
| [third-party/blackmatrix7/](third-party/blackmatrix7/) | 上游 README 与服务说明原文 | 保留转载、24 小时删除等原始声明 |
| [rewrites/keep-personal.snippet](rewrites/keep-personal.snippet) | 8 条 Keep 个人处理及必要 hostname | 与独立 KeepAds/大合集存在重叠，配置阶段选定主来源 |
| [rewrites/123pan-personal.snippet](rewrites/123pan-personal.snippet) | 11 条云盘响应展示与广告字段处理 | 高维护，脚本未改变逻辑，不代表服务端权益 |
| [rewrites/netease-personal.snippet](rewrites/netease-personal.snippet) | 网易云音乐去广告：上游 18 条 URL 规则加 1 条开屏补充、5 条 host 拒绝及 7 个 hostname | 来自 Yu9191 的新版 MIT 备份；脚本引用本仓 `scripts/wyyad.js`，引用需资源解析器 |
| [scripts/](scripts/) | 两个云盘脚本原样副本及网易云脚本 `wyyad.js` | SHA256 记录于 metadata/local-assets.json 与 metadata/netease-module.json |
| [metadata/](metadata/) | 逐条分流处置、来源、校验值及上游清单 | 不包含完整原配置或私密端点值 |
| [docs/maintenance.md](docs/maintenance.md) | 维护等级、上游职责及升级注意事项 | 按实际变化更新 |
| [docs/migration.md](docs/migration.md) | 首轮决定与后续配置切换检查表 | 按新决定补充 |
| [docs/services.md](docs/services.md) | 固定服务快照的生成、更新与许可核对 | 只在人工复查后更新 |

## 已确定的归组

- 媒体统一 Emby，取消媒体借用 YouTube 等旧特例。
- Binance、TED 使用 proxy；AI/Grok 使用 AI；X 使用 X/Facebook。
- 36 条原本地规则由现有 fw-modules 承接，其中包含取消特殊出口后的 3 条。
- 2 条原本地媒体规则由本仓迁入的 emby.list 承接。
- 清理 7 条同策略父子域覆盖；宽关键词范围不擅自收窄。
- 21 条个人基础设施或归属不明端点，以及 final，继续留设备本地。
- 旧 Emby- 仓库只迁移 emby.list；Claude、grok 文件未迁移。

私人地址不通过改名后塞入公共样例。此仓没有节点、机场订阅、证书、运行 token、prefs 备份或完整配置。

## 服务快照与许可

七项 blackmatrix7 服务列表已按固定提交 `0b6897dc17e0c513d25449c935a9694818e32f0c` 保存，分为 AI、TikTok、GitHub、X、Telegram 五组，共 190 条；不删减、不收窄匹配值，不跨合集调整先后。上游采用 GPL-2.0，但 README 另有“仅供学习研究”“24 小时内删除”等声明，可能与该许可冲突。本仓按用户选择附完整许可、上游声明、修改说明和数据来源记录后发布，不声称冲突已解决。详见 [licenses/README.md](licenses/README.md)、[sources.md](sources.md) 与 [docs/services.md](docs/services.md)。

网易云音乐去广告模块取自 Yu9191/NeteasemusicAd 的新版备份 `githubdulong/Script`，固定提交 `38901f5d3870594c3114e1bef249b71518e1b161`，MIT 许可，Copyright (c) 2026 Yu9191。脚本 `scripts/wyyad.js` 原样复制；配置整理为 `rewrites/netease-personal.snippet` 并把脚本链接改为本仓 Raw，2026-12-17 追加一条开屏/预取接口变体补充。许可、上游说明与校验值见 [licenses/README.md](licenses/README.md) 和 [metadata/netease-module.json](metadata/netease-module.json)。

## 可引用资源

以下只是资源地址清单，现有设备不会自动切换。

- [个人增量 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/personal.list)
- [媒体增量 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/media-extra.list)
- [Emby 原始规则 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/emby.list)
- [AI 服务快照 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-ai.list)
- [TikTok 快照 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-tiktok.list)
- [GitHub 快照 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-github.list)
- [X 快照 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-x.list)
- [Telegram 快照 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-telegram.list)
- [Keep 片段 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rewrites/keep-personal.snippet)
- [123 云盘片段 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rewrites/123pan-personal.snippet)
- [网易云音乐去广告片段 Raw](https://raw.githubusercontent.com/HYJ1817/Rules/main/rewrites/netease-personal.snippet)

personal.list、media-extra.list 和五个主 services 列表是原生 QX 三列分流；emby.list 为忠实复制的两列 DOMAIN 清单，不能在不解析、不指定策略的前提下假设可直接加载。

### 旧订阅兼容

[rules/services-apps.list](rules/services-apps.list) 仅作为自动生成的 TikTok + GitHub 合并兼容入口保留，66 条有效规则与拆分前有序一致。它不属于五组主输出，不计入额外规则总数，不进入新配置的推荐清单。旧引用不添加统一 force-policy，以保留 TikTok/GitHub 两种策略；新配置分别引用独立文件，可分别设 `force-policy=TikTok`、`force-policy=GitHub`。替换时保持 TikTok 在 GitHub 前，不与旧入口同时启用。生成与迁移示例见 [docs/services.md](docs/services.md)。

## 检查

```sh
python3 -m unittest discover -s tests -v
python3 tools/build_services.py
for file in scripts/*.js; do node --check "$file"; done
```

检查覆盖原生规则格式、策略、134 条来源处置完整性、重写依赖、脚本/Emby 校验值、五组服务快照和自动生成兼容入口与原始快照的一致性及许可文件。personal/media 与五组 services 一并执行确定性精确异策略冲突检查；Grok、snssdk 的有意交集由显式 allowlist 和声明式顺序回归覆盖，同策略重复不视为冲突。生成器未加 `--write` 时只验证，不写文件。这些回归不模拟 QX 内核，不代表已验证应用的匹配优化开关。JavaScript 仅做语法检查，没有联网执行或真机功能验证。GitHub Actions 使用同一套离线检查。

ChinaMax、墨鱼 AI、Facebook、YouTube、Google、Apple、资源解析器、tx-rex-bridge 等继续使用原项目，不在这里另建镜像。来源与再分发说明见 [sources.md](sources.md)。
