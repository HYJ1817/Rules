# 固定服务快照

## 范围

2026-12-16 从 blackmatrix7/ios_rule_script 固定提交 `0b6897dc17e0c513d25449c935a9694818e32f0c` 保存七份 Quantumult X 服务规则，按现用策略合并为四组。原始列表在 `sources/blackmatrix7/`，可编辑结果在 `rules/services-*.list`，清单与 SHA256 在 `metadata/service-snapshots.json`。

| 自管文件 | 原始服务 | 条数 | 策略 | 现用配置中的位置 |
|---|---|---|---|---|
| `services-ai.list` | OpenAI、Claude、Gemini | 51 | AI | Emby 之后、墨鱼 AI 之前 |
| `services-apps.list` | TikTok、GitHub | 66 | TikTok、GitHub | 墨鱼 AI 之后、Facebook 之前 |
| `services-x.list` | Twitter | 33 | X/Facebook | Facebook 之后、YouTube 之前 |
| `services-telegram.list` | Telegram | 40 | Telegram | Google 之后、Apple 之前 |

四组仅做相邻服务合并。跨合集重排会改变命中去向，例如 GitHub 与 Google/YouTube 关键字、Telegram 与 X 合集后缀存在交集；不因规则短、数量少就随意并成单文件。

## 许可与归属

四组列表源自上游根许可为 GPL-2.0 的规则仓库，但上游 README 另有“仅供学习研究”“24 小时内删除”等限制，可能与 GPL 冲突。上游声明的完整原文已保留在 `third-party/blackmatrix7/`，许可及二级数据源记录见 `licenses/README.md` 与 `third-party/blackmatrix7/data-sources/`。这些说明不构成法律结论，再分发时保留署名、许可全文、修改说明并自行确认适用性。

## 更新流程

这是固定快照，不设自动抓取或定时同步。

1. 先判断是否只是个别域名失效；能补独立小规则时不急着重拉整份来源。
2. 要刷新时选定新的上游提交，更新 `sources/blackmatrix7/*.list` 与 `metadata/service-snapshots.json` 中路径、提交、SHA256、条数，保留新提交的 README 与许可原文。
3. 运行 `python3 tools/build_services.py --write` 重新生成四份列表，再执行 `python3 -m unittest discover -s tests -v`。生成器校验原始文件哈希和条数，只替换第三列为映射后的 QX 策略，不删减或重排规则。
4. 审阅 diff 后再更新设备配置并实测命中。校验通过只说明快照与规则格式一致，不代表服务可用。

生成器不带 `--write` 时只做一致性校验，供本地和 CI 使用。
