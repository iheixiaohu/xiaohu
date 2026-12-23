# Quantumult X 规则备份

Hei 常用的 Quantumult X（Qx）分流规则，搬运自上游开源规则库，存放在本仓库作备份。

- 来源：[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/QuantumultX)（GPL-2.0）
- 搬运日期：2026-12-23
- 说明：文件内容与上游一致，未做修改；规则条数以文件头 `# TOTAL` 为准。需要更新时重新从上游同步即可。

## 规则列表

| 应用 | 文件 | 规则条数 |
| --- | --- | --- |
| Telegram（TG） | `rules/Telegram.list` | 40 |
| 欧易 OKX | `rules/OKX.list` | 3 |
| TikTok | `rules/TikTok.list` | 35 |
| 微信 WeChat | `rules/WeChat.list` | 43 |
| OpenAI（GPT） | `rules/OpenAI.list` | 35 |

## 在 Quantumult X 里使用

本仓库是私有的，Qx 无法直接订阅私有仓库的 raw 链接，所以实际订阅建议用上游的公开链接（内容相同、还能自动更新），本仓库只作备份。在 Qx 配置的 `[filter_remote]` 段加入（策略名按自己的策略组改）：

```ini
https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/Telegram/Telegram.list, tag=Telegram, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/OKX/OKX.list, tag=OKX, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/TikTok/TikTok.list, tag=TikTok, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/WeChat/WeChat.list, tag=WeChat, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/OpenAI/OpenAI.list, tag=OpenAI, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
```

也可以在 Qx 里走「设置 → 分流 → 规则资源 → 右上角链接图标」，逐条粘贴上面的链接添加。
