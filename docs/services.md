# 固定服务快照

## 范围

2026-12-16 从 blackmatrix7/ios_rule_script 固定提交 `0b6897dc17e0c513d25449c935a9694818e32f0c` 保存七份 Quantumult X 服务规则。2026-12-23 将 TikTok 与 GitHub 拆开，现有五组主输出，共 190 条。未更新上游提交或原始快照字节。原始列表在 `sources/blackmatrix7/`，生成结果在 `rules/services-*.list`，唯一来源、分组与 SHA256 清单在 `metadata/service-snapshots.json`。不要手工编辑生成文件。

| 主输出文件 | 原始服务 | 条数 | 策略 | 推荐配置中的位置 |
|---|---|---|---|---|
| `services-ai.list` | OpenAI、Claude、Gemini | 51 | AI | Emby 之后、墨鱼 AI 之前 |
| `services-tiktok.list` | TikTok | 35 | TikTok | 墨鱼 AI 之后、GitHub 之前 |
| `services-github.list` | GitHub | 31 | GitHub | TikTok 之后、Facebook 之前 |
| `services-x.list` | Twitter | 33 | X/Facebook | Facebook 之后、YouTube 之前 |
| `services-telegram.list` | Telegram | 40 | Telegram | Google 之后、Apple 之前 |

保留既有相对顺序，不因拆分调整规则条件、策略和条目先后。跨合集重排会改变命中去向，例如 GitHub 与 Google/YouTube 关键字、Telegram 与 X 合集后缀存在交集；不因规则短、数量少就随意并成单文件。

## 新配置与旧入口兼容

新配置用下面两项替换原混合入口，位置仍在墨鱼 AI 之后、Facebook 之前。这只是公开资源引用示例，不是完整配置，也不会自动改变设备配置。

```ini
https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-tiktok.list, tag=TikTok·固定快照, force-policy=TikTok, enabled=true
https://raw.githubusercontent.com/HYJ1817/Rules/main/rules/services-github.list, tag=GitHub·固定快照, force-policy=GitHub, enabled=true
```

这两个原生三列文件各含单一策略，不加 force-policy 也保留原策略；若指定，必须分别设为 `TikTok` 和 `GitHub`。

旧 `services-apps.list` 仅为兼容已有订阅保留，不能添加统一 force-policy，否则会覆盖其中一种服务的策略。它由生成器按 `compatibility_groups.includes` 顺序从两个主输出派生，不保存第二套来源映射，不单独手维护，不计入五组 190 条主输出。兼容入口的 66 条有效行严格等于 TikTok 35 条后接 GitHub 31 条，测试还固定拆分前有效行的 SHA256。新旧入口不要同时启用。

## 已登记交集与离线回归

`metadata/routing-exceptions.json` 明确列出公共三列规则的相对顺序、精确异策略重复 allowlist 及域名顺序用例。检查范围为 personal、media-extra 和五组主 services，共 257 条；兼容文件是替代入口，由单独的生成与旧序列一致性测试覆盖，避免把它再次叠加到推荐顺序。两列 emby 和外部资源不在此精确冲突检查范围。

- `grok.com` 在 personal 为 AI，在固定 X 快照为 X/Facebook。精确冲突 allowlist 保留两个文件和策略的预期顺序；`grok.com`、`api.grok.com` 的声明式首个匹配为 AI。
- `grok.x.com` 的个人 AI 例外在 `x.com` 的个人/服务 X 后缀之前，覆盖更具体子域与父域的有意交集。
- `aweme-lq.snssdk.com` 的 direct 后缀和 `*.snssdk.com` 的 direct 通配在 TikTok 的 `snssdk.com` 后缀之前；`api.snssdk.com` 先命中 direct，裸 `snssdk.com` 仍命中 TikTok。
- 未登记的同类型、同值、异策略完全重复必须失败；同策略重复不视为冲突。测试包含内存负向变更，证明七个文件均在检测范围，并检查错误重排/删除例外会破坏用例。

域名用例只验证这四种声明式 host 条件与给定顺序，不是完整 QX 模拟器，不覆盖 IP/ASN/UA、外部资源、本地与远程优先级或应用匹配优化。没有据此声称优化开关、真机加载、实际出口或服务可用性已验证。

## 许可与归属

五组列表及兼容入口源自上游根许可为 GPL-2.0 的规则仓库，但上游 README 另有“仅供学习研究”“24 小时内删除”等限制，可能与 GPL 冲突。上游声明的完整原文已保留在 `third-party/blackmatrix7/`，许可及二级数据源记录见 `licenses/README.md` 与 `third-party/blackmatrix7/data-sources/`。这些说明不构成法律结论，再分发时保留署名、许可全文、修改说明并自行确认适用性。

## 更新流程

这是固定快照，不设自动抓取或定时同步。本次拆分没有联网更新上游。

1. 先判断是否只是个别域名失效；能补独立小规则时不急着重拉整份来源。
2. 将来确需刷新时选定新的上游提交，更新 `sources/blackmatrix7/*.list` 与 `metadata/service-snapshots.json` 中路径、提交、SHA256、条数，保留新提交的 README 与许可原文；另行审阅旧语义摘要与例外交集是否需要更新。
3. 运行 `python3 tools/build_services.py --write` 重新生成五组主列表及一个兼容入口，再执行 `python3 -m unittest discover -s tests -v` 和 `python3 tools/build_services.py`。生成器校验原始文件哈希和条数，只替换第三列为映射后的 QX 策略，不删减或重排规则；兼容入口也自动生成并验证。
4. 审阅 diff 后再更新设备配置并实测命中。校验通过只说明快照与规则格式一致，不代表服务可用。

生成器不带 `--write` 时只做一致性校验，供本地和 CI 使用。
