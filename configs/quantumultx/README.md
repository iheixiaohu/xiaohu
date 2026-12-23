# Quantumult X 规则备份

Hei 常用的 Quantumult X（Qx）分流规则，存放在本仓库作备份。由黑小虎的蓝兔负责在整个 GitHub 里寻找更新，每周检查一次，有更新或更好的版本就同步进来。

- 当前来源：[Valiumlove/MultiClientProxyCore](https://github.com/Valiumlove/MultiClientProxyCore)（每天自动重建；2026-12-23 由 blackmatrix7/ios_rule_script 切换至此，因其更新更新、覆盖更全）
- 同步日期：2026-12-23
- 说明：文件内容与上游一致，未做修改；各文件头注明了上游来源与许可证信息。

## 规则列表

| 应用 | 文件 | 规则条数 |
| --- | --- | --- |
| Telegram（TG） | `rules/Telegram.list` | 64 |
| 欧易 OKX | `rules/OKX.list` | 10 |
| TikTok | `rules/TikTok.list` | 64 |
| 微信 WeChat | `rules/WeChat.list` | 21 |
| OpenAI（GPT） | `rules/OpenAI.list` | 55 |
| Google | `rules/Google.list` | 863 |
| YouTube | `rules/YouTube.list` | 190 |

## 在 Quantumult X 里使用

本仓库是私有的，Qx 无法直接订阅私有仓库的 raw 链接，所以实际订阅建议用上游的公开链接（内容相同、还能自动更新），本仓库只作备份。在 Qx 配置的 `[filter_remote]` 段加入（策略名按自己的策略组改）：

```ini
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/Telegram.list, tag=Telegram, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/OKX.list, tag=OKX, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/TikTok.list, tag=TikTok, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/WeChat.list, tag=WeChat, force-policy=direct, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/OpenAI.list, tag=OpenAI, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/YouTube.list, tag=YouTube, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
https://raw.githubusercontent.com/Valiumlove/MultiClientProxyCore/release/rules/QuantumultX/Google.list, tag=Google, force-policy=proxy, update-interval=86400, opt-parser=false, enabled=true
```

注意：Google 规则覆盖面很广、包含部分 YouTube 相关域名。如果 YouTube 和 Google 想走不同策略，把 YouTube 那条放在 Google 前面。

也可以在 Qx 里走「设置 → 分流 → 规则资源 → 右上角链接图标」，逐条粘贴上面的链接添加。
