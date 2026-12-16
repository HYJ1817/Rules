# 第三方许可与来源说明

本页说明 `rules/services-*.list` 的许可和来源，不代表整个仓库统一改许可，也不构成法律结论。

## 上游许可与声明

四组服务列表取自 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) 的固定提交 `0b6897dc17e0c513d25449c935a9694818e32f0c`，对应原文件为：

| 本仓列表 | 上游原文件 | 匹配类型 | 绑定策略 |
|---|---|---|---|
| `rules/services-ai.list` | `rule/QuantumultX/OpenAI/OpenAI.list`、`Claude/Claude.list`、`Gemini/Gemini.list` | 51 条 | 全部 `AI` |
| `rules/services-apps.list` | `rule/QuantumultX/TikTok/TikTok.list`、`GitHub/GitHub.list` | 66 条 | `TikTok`、`GitHub` |
| `rules/services-x.list` | `rule/QuantumultX/Twitter/Twitter.list` | 33 条 | 全部 `X/Facebook` |
| `rules/services-telegram.list` | `rule/QuantumultX/Telegram/Telegram.list` | 40 条 | 全部 `Telegram` |

以上合计 190 条；`services-ai.list` 上一行更正为 51 条（OpenAI 35、Claude 3、Gemini 13）。

- 上游根目录的 `LICENSE` 是 GNU GPL v2 全文，已原样存于 [licenses/blackmatrix7-GPL-2.0.txt](blackmatrix7-GPL-2.0.txt)。上游根 `LICENSE` 的 SHA256 为 `8177f97513213526df2cf6184d8ff986c675afb514d4e68a404010521b880643`。
- 上游根 `README.md` 已原样存于 [third-party/blackmatrix7/README.md](../third-party/blackmatrix7/README.md)；七篇服务 README 原样存于 [third-party/blackmatrix7/QuantumultX/](../third-party/blackmatrix7/QuantumultX/)。这些文件保留原文中的使用提示、数据来源和致谢。
- 上游根 README 另含“仅供学习研究”“24 小时内删除”“禁止公众号、自媒体转载”等声明，并保留修改声明的权利。这些声明与 GPL-2.0 允许再分发的条款可能不一致。本仓保存原文并如实披露，不声称已经解决这一冲突；使用者需要自行判断适用性。

## 本仓的修改

- 将七份原始列表按相邻服务合并为四份固定快照，未跨合集调整顺序，未删减、收窄或去重匹配条目。
- 规则类型改为小写，统一逗号后空格，把原第三列的来源策略名换成配置中实际存在的 QX 策略组名。
- 文件头记录来源、固定提交、许可位置和修改说明；`sources/blackmatrix7/` 保留七份上游原文件及校验值。

这些修改的日期为 2026-12-16。匹配值、顺序以及原有规则类型和动作语义未改；固定快照不是实时跟随上游的同步副本。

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

## 使用与再分发

分发或修改四组列表时，请保留上游版权及许可文本、上游声明、来源提交和本仓的修改说明，不额外限制收件人按 GPL-2.0 享有的权利。来源与校验值见 [metadata/service-snapshots.json](../metadata/service-snapshots.json) 和 [sources.md](../sources.md)。
