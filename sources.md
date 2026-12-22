# 来源与分发边界

## 本仓来源

1. `rules/personal.list`、`rules/media-extra.list` 与两个 rewrites 片段来源于 2026-12-16 的用户本地 QX 导出。本仓不保存完整原配置，使用原行号追溯用途及处置，不保存留本地端点的值。
2. `scripts` 下两个云盘 JS 由用户授权从当前 Scripts 目录复制，无行为修改；不能因为重新打包就声称修复了原脚本的兼容性问题。脚本 SHA256 在 `metadata/local-assets.json`。
3. `rules/emby.list` 从 HYJ1817/Emby- 的提交 `3d8a032624618a8723d1c68b9d725d1582645a49` 复制，1151 字节，SHA256 为 `556cc760185500056060d60fe9323105b9af8c9e533d2432f496c20cb1e315b4`。保留原注释、停用行、拼写与格式。
4. 不迁移旧仓的 Claude、grok 文件，不删除旧仓历史。
5. `rules/services-*.list` 是 blackmatrix7 七项服务的固定快照，上游和修改见下节。
6. `rewrites/netease-personal.snippet` 与 `scripts/wyyad.js` 取自 Yu9191/NeteasemusicAd 的新版备份 `githubdulong/Script` 提交 `38901f5d3870594c3114e1bef249b71518e1b161`，MIT 许可。脚本逐字节保留；片段把脚本链接改到本仓 Raw，上游规则、动作与参数保持一致。2026-12-17 另加一条开屏/预取接口变体补充规则及两个主机名，单独记于 `metadata/netease-module.json`。原项目仓库当前 404，详细来源与许可见 `metadata/netease-module.json`、`licenses/README.md`。

## 服务快照来源

- 上游：[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)，固定提交 `0b6897dc17e0c513d25449c935a9694818e32f0c`。
- 原文件：`rule/QuantumultX/` 下 OpenAI、Claude、Gemini、TikTok、GitHub、Twitter、Telegram 七个 `<服务>/<服务>.list`。
- 本仓原样副本：`sources/blackmatrix7/`；校验值与各文件地址在 `metadata/service-snapshots.json`。
- 修改：相邻服务最初分组为四份列表；2026-12-23 将 TikTok/GitHub 拆为独立文件，现有 AI、TikTok、GitHub、X、Telegram 五组主输出，190 条。类型字母小写，逗号后统一空格，第三列占位策略按用途替换为实际 QX 策略；匹配值、类型、动作语义与顺序不改，不去重。本次拆分未更新上游提交或 sources 字节。
- 兼容：`rules/services-apps.list` 仅从 TikTok、GitHub 两个主输出自动合并生成，66 条，不另记为新增规则来源；`metadata/service-snapshots.json` 的 `compatibility_groups` 只引用主输出路径。旧入口不加统一 force-policy，新配置分别引用 `services-tiktok.list`、`services-github.list`。
- 维护：固定快照，手动复查更新，不自动跟随上游。

许可及声明：

- 上游根 `LICENSE` 是 GNU GPL v2 全文，保留在 `licenses/blackmatrix7-GPL-2.0.txt`。
- 根 README 与七篇服务 README 原样保留在 `third-party/blackmatrix7/`。根 README 另有“仅供学习研究”“24 小时内删除”“禁止公众号、自媒体转载”等声明，可能与 GPL-2.0 再分发条款冲突；本仓不声称已解决。
- 上游 README 列出的二级来源包括 ACL4SSR、LM-Firefly、Semporia、sve1r、Hackl0us、Loyalsoldier、GeQ1an、dler-io 等；可取得的许可原文及已识别许可状态保存在 `third-party/blackmatrix7/data-sources/`。具体规则的历史血缘与兼容性未逐条确认。
- 详细署名、修改说明与来源记录见 `licenses/README.md`。

## 继续使用的上游

| 来源 | 内容 | 本仓处理 |
|---|---|---|
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 其余大型分流、ChinaMax 等 | 上游维护，未复制大型成品 |
| [KOP-XIAO/QuantumultX](https://github.com/KOP-XIAO/QuantumultX) | 资源解析器 | 独立核心依赖，未复制 |
| [HYJ1817/fw-modules](https://github.com/HYJ1817/fw-modules) | 采集模块相关站点分流与 Rex/QX 桥 | 复用站点规则，未重复收录复杂桥脚本 |
| [ddgksf2013](https://github.com/ddgksf2013) | App 专用去广告及开屏合集 | 记录公开引用，使用目标客户端 UA 核验 |
| [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | 综合去广告规则 | 上游维护，保留 Keep 排除意图 |
| [NSRingo/WeatherKit](https://github.com/NSRingo/WeatherKit) | 天气适配 | 保留独立项目升级方式 |
| [chavyleung/scripts](https://github.com/chavyleung/scripts) | BoxJS | 不镜像运行数据及工具代码 |
| [sub-store-org/Sub-Store](https://github.com/sub-store-org/Sub-Store) | 订阅工具 | 不复制订阅、配置和运行态 |

其余公开引用的开关与当次 HTTP 状态保存在 `metadata/upstreams.json`。该文件是审查清单，不会自动启用资源，也不是允许再分发的许可证。

部分上游包含禁止转载、禁止售卖等说明，不能因资源可下载就推定允许公开镜像。本仓没有复制这些第三方大型脚本或大型合集。没有给所有来源套用统一开源许可证；除已经明确附许可原文的服务快照外，原作者权利及原有约束继续适用。

## 后续更新规则

- 每个上游保留唯一主要维护来源，避免同一脚本多仓漂移。
- 网易云模块是固定快照，脚本和规则都不自动跟随上游；如上游备份继续更新，需人工核对差异、许可并同步更新本仓。
- URL 入口位于自己的仓库，不代表二级 JS 依赖也已经自托管。
- 任何同步先检查最终 URL、状态码、格式及内容差异，不把 HTTP 200 的 HTML 首页当配置。
- 混合策略文件不要统一 force-policy；原始两列列表需显式转换并绑定策略。
- 本仓不设置自动抓取、定时同步或自动发布第三方代码的任务；服务快照更新必须先审 diff 与许可声明。
