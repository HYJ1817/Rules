# 来源与分发边界

## 本仓来源

1. rules/personal.list、rules/media-extra.list 与两个 rewrites 片段来源于 2026-12-16 的用户本地 QX 导出。本仓不保存原配置，使用原行号追溯用途及处置，不保存留本地端点的值。
2. scripts 下两个云盘 JS 由用户授权从当前 Scripts 目录复制，无行为修改；不能因为重新打包就声称修复了原脚本的兼容性问题。脚本 SHA256 在 metadata/local-assets.json。
3. rules/emby.list 从 HYJ1817/Emby- 的提交 3d8a032624618a8723d1c68b9d725d1582645a49 复制，1151 字节，SHA256 为 556cc760185500056060d60fe9323105b9af8c9e533d2432f496c20cb1e315b4。保留原注释、停用行、拼写与格式。
4. 不迁移旧仓的 Claude、grok 文件，不删除旧仓历史。本轮不会修改或归档旧仓。

## 继续使用的上游

| 来源 | 内容 | 本仓处理 |
|---|---|---|
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 服务域名、IP、ChinaMax 等 | 上游维护，未复制大型成品 |
| [KOP-XIAO/QuantumultX](https://github.com/KOP-XIAO/QuantumultX) | 资源解析器 | 独立核心依赖，未复制 |
| [HYJ1817/fw-modules](https://github.com/HYJ1817/fw-modules) | 采集模块相关站点分流与 Rex/QX 桥 | 复用站点规则，未重复收录复杂桥脚本 |
| [ddgksf2013](https://github.com/ddgksf2013) | App 专用去广告及开屏合集 | 记录公开引用，使用目标客户端 UA 核验 |
| [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | 综合去广告规则 | 上游维护，保留当前 Keep 排除意图 |
| [NSRingo/WeatherKit](https://github.com/NSRingo/WeatherKit) | 天气适配 | 保留独立项目升级方式 |
| [chavyleung/scripts](https://github.com/chavyleung/scripts) | BoxJS | 不镜像运行数据及工具代码 |
| [sub-store-org/Sub-Store](https://github.com/sub-store-org/Sub-Store) | 订阅工具 | 不复制订阅、配置和运行态 |

其余公开引用、导出开关及当次 HTTP 状态保存在 metadata/upstreams.json。该文件是审查清单，不会自动启用资源，也不是允许再分发的许可证。

部分上游包含禁止转载、禁止售卖等说明，不能因资源可下载就推定允许公开镜像。本仓没有复制这些第三方大型脚本或合集。没有给所有来源套用统一开源许可证；原作者权利及原有约束继续适用。

## 后续更新规则

- 每个上游保留唯一主要维护来源，避免同一脚本多仓漂移。
- URL 入口位于自己的仓库，不代表二级 JS 依赖也已经自托管。
- 任何同步先检查最终 URL、状态码、格式及内容差异，不把 HTTP 200 的 HTML 首页当配置。
- 混合策略文件不要统一 force-policy；原始两列列表需显式转换并绑定策略。
- 本轮不设置自动抓取、定时同步或自动发布第三方代码的任务。
