# 第三方许可与来源说明

本页说明 `rules/services-*.list` 的许可和来源，不代表整个仓库统一改许可，也不构成法律结论。

## 上游许可与声明

五组服务列表及自动生成兼容入口取自 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) 的固定提交 `0b6897dc17e0c513d25449c935a9694818e32f0c`，对应原文件为：

| 本仓列表 | 上游原文件 | 匹配类型 | 绑定策略 |
|---|---|---|---|
| `rules/services-ai.list` | `rule/QuantumultX/OpenAI/OpenAI.list`、`Claude/Claude.list`、`Gemini/Gemini.list` | 51 条 | 全部 `AI` |
| `rules/services-tiktok.list` | `rule/QuantumultX/TikTok/TikTok.list` | 35 条 | 全部 `TikTok` |
| `rules/services-github.list` | `rule/QuantumultX/GitHub/GitHub.list` | 31 条 | 全部 `GitHub` |
| `rules/services-x.list` | `rule/QuantumultX/Twitter/Twitter.list` | 33 条 | 全部 `X/Facebook` |
| `rules/services-telegram.list` | `rule/QuantumultX/Telegram/Telegram.list` | 40 条 | 全部 `Telegram` |

以上五组主输出合计 190 条（AI 为 OpenAI 35、Claude 3、Gemini 13）。`services-apps.list` 是 TikTok 35 条后接 GitHub 31 条的自动生成兼容入口，沿用相同 GPL-2.0 许可、来源提交及声明，不另计规则总数。

- 上游根目录的 `LICENSE` 是 GNU GPL v2 全文，已原样存于 [licenses/blackmatrix7-GPL-2.0.txt](blackmatrix7-GPL-2.0.txt)。上游根 `LICENSE` 的 SHA256 为 `8177f97513213526df2cf6184d8ff986c675afb514d4e68a404010521b880643`。
- 上游根 `README.md` 已原样存于 [third-party/blackmatrix7/README.md](../third-party/blackmatrix7/README.md)；七篇服务 README 原样存于 [third-party/blackmatrix7/QuantumultX/](../third-party/blackmatrix7/QuantumultX/)。这些文件保留原文中的使用提示、数据来源和致谢。
- 上游根 README 另含“仅供学习研究”“24 小时内删除”“禁止公众号、自媒体转载”等声明，并保留修改声明的权利。这些声明与 GPL-2.0 允许再分发的条款可能不一致。本仓保存原文并如实披露，不声称已经解决这一冲突；使用者需要自行判断适用性。

## 本仓的修改

- 最初将七份原始列表按相邻服务合并为四份固定快照，现拆分 TikTok/GitHub 为五组主输出；未跨合集调整顺序，未删减、收窄或去重匹配条目。
- 规则类型改为小写，统一逗号后空格，把原第三列的来源策略名换成配置中实际存在的 QX 策略组名。
- 文件头记录来源、固定提交、许可位置和修改说明；`sources/blackmatrix7/` 保留七份上游原文件及校验值。

这些初始修改的日期为 2026-12-16。2026-12-23 仅拆分 TikTok/GitHub 主输出并增加自动生成兼容入口，不更新上游提交、原始快照字节、GPL 许可原文或上游声明。匹配值、顺序以及原有规则类型和动作语义未改；固定快照不是实时跟随上游的同步副本。

## 上游列出的数据来源

上游服务 README 列出的数据来源项目及 2026-12-16 查到的许可状态如下。各条规则的逐项血缘未独立核验，下面只记录上游列出的来源：

| 项目 | 查到的许可 | 本仓保存的许可文本 |
|---|---|---|
| ACL4SSR/ACL4SSR | CC-BY-SA-4.0 | [licenses/CC-BY-SA-4.0.txt](../third-party/blackmatrix7/data-sources/licenses/CC-BY-SA-4.0.txt) |
| sve1r/Rules-For-Quantumult-X | MIT，Copyright (c) 2020 SVE1R | [licenses/SVE1R-MIT.txt](../third-party/blackmatrix7/data-sources/licenses/SVE1R-MIT.txt) |
| Hackl0us/SS-Rule-Snippet | AGPL-3.0 | [licenses/AGPL-3.0.txt](../third-party/blackmatrix7/data-sources/licenses/AGPL-3.0.txt) |
| Loyalsoldier/surge-rules、clash-rules | GPL-3.0 | [licenses/Loyalsoldier-GPL-3.0.txt](../third-party/blackmatrix7/data-sources/licenses/Loyalsoldier-GPL-3.0.txt) |
| LM-Firefly/Rules、Semporia/Quantumult-X、GeQ1an/Rules、dler-io/Rules | GitHub API 未识别许可 | 无 |

见 [third-party/blackmatrix7/data-sources/README.md](../third-party/blackmatrix7/data-sources/README.md)。二级来源与上游的许可兼容性、具体适用版本和历史权利链尚未确认；这些副本不能替代对权利人的确认。

## 网易云音乐去广告模块（MIT）

- 上游原作者/项目：Yu9191/NeteasemusicAd；原仓库在 2026-12-16 查询为 404。
- 本仓采用镜像维护者 githubdulong/Script 的备份提交 `38901f5d3870594c3114e1bef249b71518e1b161`，路径 `BabyBackup/NeteasemusicAd/`。
- 许可：MIT License，Copyright (c) 2026 Yu9191，原文保存在 [netease-Yu9191-MIT.txt](netease-Yu9191-MIT.txt)。上游备份 README 原样保存在 [third-party/Yu9191/NeteasemusicAd/README.md](../third-party/Yu9191/NeteasemusicAd/README.md)，其中含有原作者的免责声明与使用提示，不再另加本仓限制。
- 文件：`scripts/wyyad.js` 原样副本，脚本作者标注的最新构建时间为 2026-11-25 19:00:19 (UTC+8)；`rewrites/netease-personal.snippet` 由同提交的 `wyy.quanx.conf` 整理为 plain snippet，脚本引用改到本仓 Raw，上游规则正则、动作、参数片段和 host 拒绝保持不变。该片段需要启用资源解析器。
- 本仓补充（2026-12-17）：为开屏/预取广告接口追加 1 条 `reject-dict`，覆盖裸域、IPv6、`interface*` 与 `neapi` 等变体，并追加 `ipv6.music.163.com`、`interface*.music.163.com` 两个 MITM 主机名。补充规则在 metadata/netease-module.json 的 `local_supplement` 中单独记录，不改写上游脚本。
- 来源、校验值和统计见 [metadata/netease-module.json](../metadata/netease-module.json)。再分发时保留 MIT 版权与许可原文。

## 使用与再分发

分发或修改五组主列表及兼容入口时，请保留上游版权及许可文本、上游声明、来源提交和本仓的修改说明，不额外限制收件人按 GPL-2.0 享有的权利。来源与校验值见 [metadata/service-snapshots.json](../metadata/service-snapshots.json) 和 [sources.md](../sources.md)。
