# Talkatone

> Talkatone 的分流规则，覆盖 Talkatone 主站与短链域名、App 依赖的广告与归因统计、IP 定位与 GIF 等第三方服务，以及 Talkatone 服务器所在的 IPv4 段。由 MetaCubeX、iab0x00 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Talkatone |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Talkatone.list](./Talkatone.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 9 |
| IP-CIDR | 5 |
| TOTAL | 14 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与官网 | 3 | talkatone.com 与短链 tktn.at、tktn.be |
| 广告与统计 | 5 | App 内广告与归因统计：AdAdvisor（agkn.com）、InMobi、Kochava、MobileFuse、Inneractive（inner-active.mobi） |
| IP定位 | 1 | ip-api.com IP 地理定位服务 |
| IP段 | 5 | Talkatone 服务器所在托管商的 IPv4 段 |

## Shadowrocket

### 使用说明

在配置文件的 `[Rule]` 段中引用，最后一项为策略组名称：

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/rules/Talkatone/Talkatone.list,Talkatone
```

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [AdBlock](../AdBlock/README.md)、[AI](../AI/README.md) 规则放在本规则之前。
> - 本规则放在 [IPGeo](../IPGeo/README.md)、[Global](../Global/README.md) 规则之前。

- 策略组 `Talkatone` 为示例名称，按实际配置替换为你自己的策略组。
- `Talkatone.list` 中的 IP 类规则已带 `no-resolve`，不会因匹配 IP 规则而额外触发 DNS 解析。
- 建议放在 `GEOIP,CN` 及 `FINAL` 之前，避免 Talkatone 流量被提前直连。
- 本规则的大部分条目也包含在 [Global](../Global/README.md) 中，希望 Talkatone 走单独线路时，本规则需要放在 Global 规则之前。
- 来源除 Talkatone 自身域名外，还收录了 App 内广告与归因统计（InMobi、Kochava、MobileFuse 等）与 IP 定位 `ip-api.com`。这些第三方服务也被其它 App 使用，其它 App 的这部分请求同样会走本规则的策略。Talkatone 会根据出口 IP 判断所在地区，这些请求与 Talkatone 自身请求走同一节点，出口 IP 才会一致。
- [IPGeo](../IPGeo/README.md) 中也有 `ip-api.com`，本规则需要放在 IPGeo 规则之前，否则 Talkatone 的地区检测会走 IPGeo 的策略，出口 IP 可能与 Talkatone 自身请求不一致。
- [AdBlock](../AdBlock/README.md) 中也有 `inmobi.com`、`kochava.com`、`inner-active.mobi`，AdBlock 放在本规则之前时这部分请求会被拦截。如遇 Talkatone 无法正常使用，可暂时停用 AdBlock 排查。
- 来源中的 `cohere.com` 是 AI 公司 Cohere 的域名，已收录在 [AI/Others](../AI/Others/README.md) 中，本规则不收录。
- 来源中的 `crashlytics.com`（Google Firebase 的崩溃统计 SDK）与 `tenor.com`（Google 旗下的 GIF 服务）被众多 App 共用，已收录在 [Google](../Google/README.md) 规则，本规则不收录。Talkatone 发送动图时访问的 Tenor 走 Google 规则的策略。
- IP 段为 Talkatone 服务器所在托管商（EGIHosting、Internap）的 /24 段，只收录这几个段，不收录托管商的整个 ASN，避免误伤同一托管商的其它网站。

## 规则链接

> [!TIP]
> 各线路内容相同，**GitHub Raw** 与 **jsDelivr CDN** 为主用地址，任选其一即可。无法访问时，展开「备用线路」切换。Fastly / GCore / Cloudflare 为 jsDelivr 的其它 CDN 节点，jsDelivr 整体不可用时可使用 GHProxy。CDN 有缓存，规则更新后可能需要一段时间才会同步。

| 线路 | 用途 | 说明 |
| --- | --- | --- |
| GitHub Raw | 主用 | GitHub 源站，更新最及时 |
| jsDelivr CDN | 主用 | jsDelivr 默认节点 |
| Fastly | 备用 | jsDelivr 的 Fastly 节点 |
| GCore | 备用 | jsDelivr 的 G-Core 节点 |
| Cloudflare | 备用 | jsDelivr 的 Cloudflare 节点 |
| GHProxy | 备用 | 第三方 GitHub 代理，稳定性无保证 |

### 📄 Talkatone.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/rules/Talkatone/Talkatone.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/rules/Talkatone/Talkatone.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/rules/Talkatone/Talkatone.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/rules/Talkatone/Talkatone.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/rules/Talkatone/Talkatone.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/rules/Talkatone/Talkatone.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/talkatone.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/talkatone.list> |  |
| [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) | <https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Talkatone.txt> |  |
