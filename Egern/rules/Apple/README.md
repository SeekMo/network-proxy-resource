# Apple

> Apple 旗下服务的分流规则，覆盖 apple.com、iCloud、App Store 与 Apple Music / TV / Books 等媒体服务、系统更新与地图推送等网络服务、Swift 与 WebKit 等开发者项目、各类硬件产品与 Beats 域名，以及 Apple 注册的大量品牌保护与拼写变体域名，并收录 Apple 自有的 IPv4 段。由 MetaCubeX、LM-Firefly、Loyalsoldier 的规则合并去重，中文域名统一转成 Punycode，IP 段以 RIPEstat 公告数据核对，只保留 Apple 自有段。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Apple |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Apple.yaml](./Apple.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 1553 |
| IP-CIDR | 6 |
| IP-CIDR6 | 4 |
| TOTAL | 1565 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 系统与网络服务 | 6 | cdn-apple.com、Apple 地图 MapKit、Live Photos 等系统服务域名 |
| 核心与官网 | 8 | apple.com、apple.co、appleid.com、me.com、mac.com 及 Apple 自有 CDN aaplimg.com、apple-dns.net 等主域名 |
| 第三方CDN托管 | 18 | Apple 在 Akamai（akadns.net、edgekey.net、akamaized.net）、Adobe 统计（omtrdc.net）、AWS 上使用的专属子域名 |
| 中国大陆域名 | 60 | Apple 面向中国大陆注册的 .cn 与 .com.cn 域名（含中文域名），与其它条目一样走本规则的策略 |
| iCloud | 43 | iCloud、CloudKit 及其各国后缀与拼写变体 |
| App Store与媒体 | 72 | App Store、iTunes、mzstatic 静态资源、Apple Music、Apple TV、Apple Books、Podcasts、Apple News 等 |
| 开发者 | 29 | Swift、WebKit、ResearchKit、CareKit、Darwin、WebObjects 等开发者与开源项目 |
| 硬件与产品 | 182 | iPhone、iPad、iPod、iMac、MacBook、Apple Watch、HomePod、Face ID 等产品域名 |
| Beats | 555 | Beats 耳机及 Apple 收回的仿冒 Beats 网站域名 |
| 品牌保护与其它 | 582 | Apple 防御性注册的品牌域名、拼写错误域名、收购业务（Shazam、Texture、FoundationDB 等）与经 UDRP 收回的仿冒网站 |
| IP段 | 10 | Apple 自有 ASN（AS714）公告的 IPv4 段 |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: Apple
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Apple/Apple.yaml
      policy: Apple
      update_interval: 86400
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `name` | 规则名称，用于日志与调试，可省略 |
| `match` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `policy` | 策略组名称，按实际配置替换 |
| `update_interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [AdBlock](../AdBlock/README.md)、[AI](../AI/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则与 `GEOIP,CN` 之前。

- 策略组 `Apple` 为示例名称，按实际配置替换为你自己的策略组。
- `Apple.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 Apple 流量被提前直连。
- 本规则的 `apple.com`、`icloud.com` 等后缀同时覆盖了 [AI/Apple](../AI/Apple/README.md) 中的 Apple Intelligence 与 Siri 域名（如 `smoot.apple.com`、`guzzoni.apple.com`）。希望 Apple AI 走 AI 线路时，把 AI 规则放在本规则之前。
- 部分规则仓库另有 Apple CN 规则（如 MetaCubeX 的 apple-cn），把 App Store、软件更新、iCloud 等「在中国大陆可直连」的 Apple 域名单独拆出来直连。本规则不做拆分，这些域名全部走同一策略：一部分 Apple 请求直连、一部分走代理，会让 Apple 同时看到真实 IP 与节点 IP，既暴露真实 IP，又造成出口 IP 不一致，增加 Apple ID 风控风险。
- [China](../China/README.md) 规则中也有 `aaplimg.com`、`mzstatic.com`、`me.com`、`beatsbydre.com` 以及 Apple 在中国大陆的 IP 段（属于本规则的 `17.0.0.0/8` 与 `2403:300::/32` 等 IPv6 段）。本规则需要放在 China 规则与 `geoip: CN` 之前，Apple 的请求才会统一走本规则的策略。
- 本规则包含 Apple 广告与统计所在的 `apple.com` 等后缀，同时使用 [AdBlock](../AdBlock/README.md) 时，AdBlock 放在本规则之前，`iadsdk.apple.com`、`metrics.icloud.com` 等广告与统计请求会被拦截。
- 来源中的 `crashlytics.com` 已归 Google（Firebase），由 [Google](../Google/README.md) 规则提供，本规则不收录。IP 段只保留 Apple 自有 ASN（AS714）公告的地址，来源中混入的 Verizon、Level 3 地址与未公告的旧 Claris 段不收录。
- QuixoticHeart 中的 `digicert.cn`（证书厂商 DigiCert 的中国站）与 `cp4.cloudflare.com`（Cloudflare 的通用子域名）不属于 Apple，不收录。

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

### 📄 Apple.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Apple/Apple.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Apple/Apple.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Apple/Apple.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Apple/Apple.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Apple/Apple.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Apple/Apple.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/apple.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/apple.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Apple.list> |  |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | <https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/apple.txt> |  |
| RIPEstat | <https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS714> | 用于核对 IP 段，未采集 |
