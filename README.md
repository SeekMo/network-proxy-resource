# network-proxy-resource

> 网络代理客户端的资源仓库，为 Shadowrocket、QuantumultX、Loon、Stash、Egern 提供分流规则，以及模块、插件、重写、覆写等资源。所有资源均为各客户端的原生格式，可直接远程引用。

## 支持的客户端

| 客户端 | 分流规则 | 模块类资源 |
| --- | --- | --- |
| Shadowrocket | `Shadowrocket/rules/` | 模块：`Shadowrocket/module/`（`.module`） |
| QuantumultX | `QuantumultX/rules/` | 重写：`QuantumultX/rewrite/`（`.snippet`） |
| Loon | `Loon/rules/` | 插件：`Loon/plugin/`（`.lpx`） |
| Stash | `Stash/rules/` | 覆写：`Stash/override/`（`.stoverride`） |
| Egern | `Egern/rules/` | 模块：`Egern/module/`（`.yaml`） |

## 分流规则

点击条目数可查看该客户端的规则说明、使用方法与引用链接。

| 名称 | Shadowrocket | QuantumultX | Loon | Stash | Egern |
| --- | --- | --- | --- | --- | --- |
| LAN | [161 条](./Shadowrocket/rules/LAN/README.md) | [161 条](./QuantumultX/rules/LAN/README.md) | [161 条](./Loon/rules/LAN/README.md) | [161 条](./Stash/rules/LAN/README.md) | [161 条](./Egern/rules/LAN/README.md) |
| AdBlock | [53460 条](./Shadowrocket/rules/AdBlock/README.md) | [53460 条](./QuantumultX/rules/AdBlock/README.md) | [53460 条](./Loon/rules/AdBlock/README.md) | [53432 条](./Stash/rules/AdBlock/README.md) | [53460 条](./Egern/rules/AdBlock/README.md) |
| BlockHttpDNS | [164 条](./Shadowrocket/rules/BlockHttpDNS/README.md) | [164 条](./QuantumultX/rules/BlockHttpDNS/README.md) | [164 条](./Loon/rules/BlockHttpDNS/README.md) | [162 条](./Stash/rules/BlockHttpDNS/README.md) | [164 条](./Egern/rules/BlockHttpDNS/README.md) |
| China | [15589 条](./Shadowrocket/rules/China/README.md) | [15589 条](./QuantumultX/rules/China/README.md) | [15589 条](./Loon/rules/China/README.md) | [15570 条](./Stash/rules/China/README.md) | [15589 条](./Egern/rules/China/README.md) |
| Global | [29681 条](./Shadowrocket/rules/Global/README.md) | [29681 条](./QuantumultX/rules/Global/README.md) | [29681 条](./Loon/rules/Global/README.md) | [29645 条](./Stash/rules/Global/README.md) | [29681 条](./Egern/rules/Global/README.md) |
| AI | [311 条](./Shadowrocket/rules/AI/README.md) | [311 条](./QuantumultX/rules/AI/README.md) | [311 条](./Loon/rules/AI/README.md) | [305 条](./Stash/rules/AI/README.md) | [311 条](./Egern/rules/AI/README.md) |
| AI/OpenAI | [30 条](./Shadowrocket/rules/AI/OpenAI/README.md) | [30 条](./QuantumultX/rules/AI/OpenAI/README.md) | [30 条](./Loon/rules/AI/OpenAI/README.md) | [28 条](./Stash/rules/AI/OpenAI/README.md) | [30 条](./Egern/rules/AI/OpenAI/README.md) |
| AI/Anthropic | [26 条](./Shadowrocket/rules/AI/Anthropic/README.md) | [26 条](./QuantumultX/rules/AI/Anthropic/README.md) | [26 条](./Loon/rules/AI/Anthropic/README.md) | [25 条](./Stash/rules/AI/Anthropic/README.md) | [26 条](./Egern/rules/AI/Anthropic/README.md) |
| AI/Google | [59 条](./Shadowrocket/rules/AI/Google/README.md) | [59 条](./QuantumultX/rules/AI/Google/README.md) | [59 条](./Loon/rules/AI/Google/README.md) | [59 条](./Stash/rules/AI/Google/README.md) | [59 条](./Egern/rules/AI/Google/README.md) |
| AI/xAI | [12 条](./Shadowrocket/rules/AI/xAI/README.md) | [12 条](./QuantumultX/rules/AI/xAI/README.md) | [12 条](./Loon/rules/AI/xAI/README.md) | [12 条](./Stash/rules/AI/xAI/README.md) | [12 条](./Egern/rules/AI/xAI/README.md) |
| AI/Meta | [18 条](./Shadowrocket/rules/AI/Meta/README.md) | [18 条](./QuantumultX/rules/AI/Meta/README.md) | [18 条](./Loon/rules/AI/Meta/README.md) | [18 条](./Stash/rules/AI/Meta/README.md) | [18 条](./Egern/rules/AI/Meta/README.md) |
| AI/Microsoft | [14 条](./Shadowrocket/rules/AI/Microsoft/README.md) | [14 条](./QuantumultX/rules/AI/Microsoft/README.md) | [14 条](./Loon/rules/AI/Microsoft/README.md) | [14 条](./Stash/rules/AI/Microsoft/README.md) | [14 条](./Egern/rules/AI/Microsoft/README.md) |
| AI/Apple | [10 条](./Shadowrocket/rules/AI/Apple/README.md) | [10 条](./QuantumultX/rules/AI/Apple/README.md) | [10 条](./Loon/rules/AI/Apple/README.md) | [7 条](./Stash/rules/AI/Apple/README.md) | [10 条](./Egern/rules/AI/Apple/README.md) |
| AI/Others | [110 条](./Shadowrocket/rules/AI/Others/README.md) | [110 条](./QuantumultX/rules/AI/Others/README.md) | [110 条](./Loon/rules/AI/Others/README.md) | [110 条](./Stash/rules/AI/Others/README.md) | [110 条](./Egern/rules/AI/Others/README.md) |
| AI/Common | [32 条](./Shadowrocket/rules/AI/Common/README.md) | [32 条](./QuantumultX/rules/AI/Common/README.md) | [32 条](./Loon/rules/AI/Common/README.md) | [32 条](./Stash/rules/AI/Common/README.md) | [32 条](./Egern/rules/AI/Common/README.md) |
| Apple | [1565 条](./Shadowrocket/rules/Apple/README.md) | [1565 条](./QuantumultX/rules/Apple/README.md) | [1565 条](./Loon/rules/Apple/README.md) | [1565 条](./Stash/rules/Apple/README.md) | [1565 条](./Egern/rules/Apple/README.md) |
| Baidu | [274 条](./Shadowrocket/rules/Baidu/README.md) | [274 条](./QuantumultX/rules/Baidu/README.md) | [274 条](./Loon/rules/Baidu/README.md) | [274 条](./Stash/rules/Baidu/README.md) | [274 条](./Egern/rules/Baidu/README.md) |
| BankCN | [149 条](./Shadowrocket/rules/BankCN/README.md) | [149 条](./QuantumultX/rules/BankCN/README.md) | [149 条](./Loon/rules/BankCN/README.md) | [149 条](./Stash/rules/BankCN/README.md) | [149 条](./Egern/rules/BankCN/README.md) |
| BiliBili | [131 条](./Shadowrocket/rules/BiliBili/README.md) | [131 条](./QuantumultX/rules/BiliBili/README.md) | [131 条](./Loon/rules/BiliBili/README.md) | [131 条](./Stash/rules/BiliBili/README.md) | [131 条](./Egern/rules/BiliBili/README.md) |
| CryptoCurrency | [419 条](./Shadowrocket/rules/CryptoCurrency/README.md) | [419 条](./QuantumultX/rules/CryptoCurrency/README.md) | [419 条](./Loon/rules/CryptoCurrency/README.md) | [415 条](./Stash/rules/CryptoCurrency/README.md) | [419 条](./Egern/rules/CryptoCurrency/README.md) |
| DouYin | [362 条](./Shadowrocket/rules/DouYin/README.md) | [362 条](./QuantumultX/rules/DouYin/README.md) | [362 条](./Loon/rules/DouYin/README.md) | [362 条](./Stash/rules/DouYin/README.md) | [362 条](./Egern/rules/DouYin/README.md) |
| FinanceCN | [31 条](./Shadowrocket/rules/FinanceCN/README.md) | [31 条](./QuantumultX/rules/FinanceCN/README.md) | [31 条](./Loon/rules/FinanceCN/README.md) | [31 条](./Stash/rules/FinanceCN/README.md) | [31 条](./Egern/rules/FinanceCN/README.md) |
| GitHub | [62 条](./Shadowrocket/rules/GitHub/README.md) | [62 条](./QuantumultX/rules/GitHub/README.md) | [62 条](./Loon/rules/GitHub/README.md) | [61 条](./Stash/rules/GitHub/README.md) | [62 条](./Egern/rules/GitHub/README.md) |
| Google | [724 条](./Shadowrocket/rules/Google/README.md) | [724 条](./QuantumultX/rules/Google/README.md) | [724 条](./Loon/rules/Google/README.md) | [719 条](./Stash/rules/Google/README.md) | [724 条](./Egern/rules/Google/README.md) |
| IPGeo | [1705 条](./Shadowrocket/rules/IPGeo/README.md) | [1705 条](./QuantumultX/rules/IPGeo/README.md) | [1705 条](./Loon/rules/IPGeo/README.md) | [1705 条](./Stash/rules/IPGeo/README.md) | [1705 条](./Egern/rules/IPGeo/README.md) |
| Meta | [566 条](./Shadowrocket/rules/Meta/README.md) | [566 条](./QuantumultX/rules/Meta/README.md) | [566 条](./Loon/rules/Meta/README.md) | [563 条](./Stash/rules/Meta/README.md) | [566 条](./Egern/rules/Meta/README.md) |
| Microsoft | [711 条](./Shadowrocket/rules/Microsoft/README.md) | [711 条](./QuantumultX/rules/Microsoft/README.md) | [711 条](./Loon/rules/Microsoft/README.md) | [707 条](./Stash/rules/Microsoft/README.md) | [711 条](./Egern/rules/Microsoft/README.md) |
| PayPal | [247 条](./Shadowrocket/rules/PayPal/README.md) | [247 条](./QuantumultX/rules/PayPal/README.md) | [247 条](./Loon/rules/PayPal/README.md) | [246 条](./Stash/rules/PayPal/README.md) | [247 条](./Egern/rules/PayPal/README.md) |
| Porn | [6787 条](./Shadowrocket/rules/Porn/README.md) | [6787 条](./QuantumultX/rules/Porn/README.md) | [6787 条](./Loon/rules/Porn/README.md) | [6786 条](./Stash/rules/Porn/README.md) | [6787 条](./Egern/rules/Porn/README.md) |
| Talkatone | [14 条](./Shadowrocket/rules/Talkatone/README.md) | [14 条](./QuantumultX/rules/Talkatone/README.md) | [14 条](./Loon/rules/Talkatone/README.md) | [14 条](./Stash/rules/Talkatone/README.md) | [14 条](./Egern/rules/Talkatone/README.md) |
| Telegram | [52 条](./Shadowrocket/rules/Telegram/README.md) | [52 条](./QuantumultX/rules/Telegram/README.md) | [52 条](./Loon/rules/Telegram/README.md) | [46 条](./Stash/rules/Telegram/README.md) | [52 条](./Egern/rules/Telegram/README.md) |
| Tencent | [2523 条](./Shadowrocket/rules/Tencent/README.md) | [2523 条](./QuantumultX/rules/Tencent/README.md) | [2523 条](./Loon/rules/Tencent/README.md) | [2523 条](./Stash/rules/Tencent/README.md) | [2523 条](./Egern/rules/Tencent/README.md) |
| TencentGlobal | [118 条](./Shadowrocket/rules/TencentGlobal/README.md) | [118 条](./QuantumultX/rules/TencentGlobal/README.md) | [118 条](./Loon/rules/TencentGlobal/README.md) | [118 条](./Stash/rules/TencentGlobal/README.md) | [118 条](./Egern/rules/TencentGlobal/README.md) |
| TikTok | [93 条](./Shadowrocket/rules/TikTok/README.md) | [93 条](./QuantumultX/rules/TikTok/README.md) | [93 条](./Loon/rules/TikTok/README.md) | [91 条](./Stash/rules/TikTok/README.md) | [93 条](./Egern/rules/TikTok/README.md) |
| X | [35 条](./Shadowrocket/rules/X/README.md) | [35 条](./QuantumultX/rules/X/README.md) | [35 条](./Loon/rules/X/README.md) | [34 条](./Stash/rules/X/README.md) | [35 条](./Egern/rules/X/README.md) |
| XiaoHongShu | [13 条](./Shadowrocket/rules/XiaoHongShu/README.md) | [13 条](./QuantumultX/rules/XiaoHongShu/README.md) | [13 条](./Loon/rules/XiaoHongShu/README.md) | [13 条](./Stash/rules/XiaoHongShu/README.md) | [13 条](./Egern/rules/XiaoHongShu/README.md) |
| YouTube | [182 条](./Shadowrocket/rules/YouTube/README.md) | [182 条](./QuantumultX/rules/YouTube/README.md) | [182 条](./Loon/rules/YouTube/README.md) | [181 条](./Stash/rules/YouTube/README.md) | [182 条](./Egern/rules/YouTube/README.md) |

## 模块 / 插件 / 重写 / 覆写

点击条目数可查看该客户端的说明与引用链接。QuantumultX、Stash、Egern 可点击「一键安装」直接添加。Shadowrocket、Loon 的一键安装地址为自定义协议，GitHub 上无法点击，请进入「安装说明」复制后在 Safari 中打开。

| 图标 | 名称 | 说明 | Shadowrocket | QuantumultX | Loon | Stash | Egern |
| :---: | --- | --- | --- | --- | --- | --- | --- |
| <img src="./image/Qure/color/option/Server.png" alt="HTTPDNS拦截" width="32" height="32"> | BlockHttpDNS | HTTPDNS拦截 | [215 条](./Shadowrocket/module/BlockHttpDNS/README.md)（需 MITM）<br>[安装说明](./Shadowrocket/module/BlockHttpDNS/README.md#使用说明) | [51 条](./QuantumultX/rewrite/BlockHttpDNS/README.md)（需 MITM）<br>[一键安装](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FBlockHttpDNS%2FBlockHttpDNS.snippet%2C%20tag%3DHTTPDNS%E6%8B%A6%E6%88%AA%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2FQure%2Fcolor%2Foption%2FServer.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D) | [215 条](./Loon/plugin/BlockHttpDNS/README.md)（需 MITM）<br>[安装说明](./Loon/plugin/BlockHttpDNS/README.md#使用说明) | [215 条](./Stash/override/BlockHttpDNS/README.md)（需 MITM）<br>[一键安装](https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/BlockHttpDNS/BlockHttpDNS.stoverride) | [215 条](./Egern/module/BlockHttpDNS/README.md)（需 MITM）<br>[一键安装](https://egernapp.com/modules/new?name=HTTPDNS%E6%8B%A6%E6%88%AA&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FBlockHttpDNS%2FBlockHttpDNS.yaml) |
| <img src="./image/Qure/color/app/Meitu_01.png" alt="美图秀秀去广告" width="32" height="32"> | Meitu_AdBlock | 美图秀秀去广告 | [8 条](./Shadowrocket/module/Meitu/README.md)<br>[安装说明](./Shadowrocket/module/Meitu/README.md#使用说明) | [8 条](./QuantumultX/rewrite/Meitu/README.md)（需 MITM）<br>[一键安装](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FMeitu%2FMeitu_AdBlock.snippet%2C%20tag%3D%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2FQure%2Fcolor%2Fapp%2FMeitu_01.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D) | [8 条](./Loon/plugin/Meitu/README.md)<br>[安装说明](./Loon/plugin/Meitu/README.md#使用说明) | [8 条](./Stash/override/Meitu/README.md)<br>[一键安装](https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/Meitu/Meitu_AdBlock.stoverride) | [8 条](./Egern/module/Meitu/README.md)<br>[一键安装](https://egernapp.com/modules/new?name=%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FMeitu%2FMeitu_AdBlock.yaml) |
| <img src="./image/Qure/color/app/YouTube.png" alt="YouTube去广告" width="32" height="32"> | YouTube_AdBlock | YouTube去广告 | [7 条](./Shadowrocket/module/YouTube/README.md)（需 MITM）<br>[安装说明](./Shadowrocket/module/YouTube/README.md#使用说明) | [5 条](./QuantumultX/rewrite/YouTube/README.md)（需 MITM）<br>[一键安装](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FYouTube%2FYouTube_AdBlock.snippet%2C%20tag%3DYouTube%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2FQure%2Fcolor%2Fapp%2FYouTube.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D) | [7 条](./Loon/plugin/YouTube/README.md)（需 MITM）<br>[安装说明](./Loon/plugin/YouTube/README.md#使用说明) | [7 条](./Stash/override/YouTube/README.md)（需 MITM）<br>[一键安装](https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/YouTube/YouTube_AdBlock.stoverride) | [7 条](./Egern/module/YouTube/README.md)（需 MITM）<br>[一键安装](https://egernapp.com/modules/new?name=YouTube%E5%8E%BB%E5%B9%BF%E5%91%8A&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FYouTube%2FYouTube_AdBlock.yaml) |

## 引用方式

所有资源都可以通过以下地址远程引用，`<路径>` 为文件在仓库中的路径。各资源 README 中列出了完整链接与备用线路。

| 线路 | 用途 | 地址格式 |
| --- | --- | --- |
| GitHub Raw | 主用 | `https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/<路径>` |
| jsDelivr CDN | 主用 | `https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| Fastly | 备用 | `https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| GCore | 备用 | `https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| Cloudflare | 备用 | `https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| GHProxy | 备用 | `https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/<路径>` |

## 目录结构

```
<客户端>/rules/<规则名>/         分流规则文件 + README.md
<客户端>/rules/AI/<厂商>/        AI 细分规则（由 AI 规则按厂商拆分生成）
Shadowrocket/module/<应用>/      Shadowrocket 模块 <模块名>.module
QuantumultX/rewrite/<应用>/      QuantumultX 重写 <模块名>.snippet
Loon/plugin/<应用>/              Loon 插件 <模块名>.lpx
Stash/override/<应用>/           Stash 覆写 <模块名>.stoverride
Egern/module/<应用>/             Egern 模块 <模块名>.yaml
common-js/<应用>/                模块、插件、重写、覆写共用的 JS 脚本
image/<集合>/<风格>/             图标等图片资源，按来源与风格分组（见 image/README.md）
01_basic-files/                  规则文件与 README 生成脚本、元数据（见 01_basic-files/README.md）
```

## 说明

- 同一规则或模块在五个客户端中使用相同的名称，条目保持一致。Stash 的 `domain` / `ipcidr` 规则集无法表达 `DOMAIN-KEYWORD` 等类型，这类条目只出现在其它四个客户端。
- 问题反馈与建议请提交 [Issue](https://github.com/SeekMo/network-proxy-resource/issues)。

## 特别感谢

本仓库的规则、模块与图标参考或整理自以下项目，感谢各位作者的分享！

- **分流规则**：[Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules) · [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) · [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) · [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) · [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) · [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) · [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) · [VirgilClyne/GetSomeFries](https://github.com/VirgilClyne/GetSomeFries) · [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) · [your98k/Rule-Hub](https://github.com/your98k/Rule-Hub) · [可莉 Block_HTTPDNS](https://hub.kelee.one) · ddgksf2013 · [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) · [Moli-X/Tool](https://github.com/Moli-X/Tool) · [jnlaoshu/MySelf](https://github.com/jnlaoshu/MySelf) · [Semporia/Loon](https://github.com/Semporia/Loon)
- **模块 / 插件 / 重写 / 覆写**：[fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) · [Moli-X/Resources](https://github.com/Moli-X/Resources) · [BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules) · [VirgilClyne/GetSomeFries](https://github.com/VirgilClyne/GetSomeFries) · [xxxjacc/SurgeModule](https://github.com/xxxjacc/SurgeModule) · [Maasea/sgmodule](https://github.com/Maasea/sgmodule)
- **图标**：[Koolson/Qure](https://github.com/Koolson/Qure) · [BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules)

## 免责声明

- 本仓库的规则、模块、脚本与图标仅供学习研究与个人使用，不保证其合法性、准确性、完整性与有效性，请自行判断是否使用。
- 本仓库只收录分流规则以及去广告、去追踪等用途的资源，不提供解锁会员、绕过付费等破解内容。请勿将任何内容用于商业或非法用途，由此产生的后果由使用者自行承担。
- 使用本仓库资源导致的任何直接或间接损失（包括但不限于隐私泄露、账号异常、数据丢失），本仓库概不负责。
- 部分内容参考或整理自「特别感谢」中列出的项目，版权归原作者所有。图标的版权归原作者及对应品牌所有，本仓库仅收集整理，用于代理客户端中的策略组与模块展示。
- 如认为本仓库的内容侵犯了您的权利，请通过 [Issue](https://github.com/SeekMo/network-proxy-resource/issues) 联系并提供相关证明，核实后将及时删除。
