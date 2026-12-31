# BiliBili

> 哔哩哔哩的分流规则，覆盖中国大陆版主站与短链、接口、视频与图片 CDN、游戏、漫画、猫耳FM、支付，海外版 bilibili.tv，以及哔哩哔哩国内与港澳台服务器的 IP。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的大陆版、港澳台番剧与海外版规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BiliBili |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [BiliBili.yaml](./BiliBili.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 52 |
| DOMAIN-SUFFIX | 65 |
| IP-CIDR | 14 |
| TOTAL | 131 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 海外版 | 8 | 海外版 bilibili.tv（又称 Bstation）主站、静态资源与 Akamai 视频镜像 |
| CDN与视频 | 66 | 视频、图片 CDN，以及第三方 CDN 上的哔哩哔哩专用节点 |
| 支付 | 2 | 哔哩哔哩支付 |
| 游戏 | 11 | 哔哩哔哩游戏、BIGFUN 等游戏服务 |
| 漫画 | 2 | 哔哩哔哩漫画 |
| 猫耳FM | 3 | 哔哩哔哩旗下猫耳FM（MissEvan） |
| 接口 | 2 | 哔哩哔哩 API 域名 |
| 核心与官网 | 16 | bilibili.com 等主站、短链 b23.tv 与品牌域名 |
| 其它 | 7 | Anitama、MCBBS 等哔哩哔哩旗下或相关站点 |
| 海外IP段 | 7 | BILIBILI HK 的地址段与港澳台服务器地址 |
| IP段 | 7 | 哔哩哔哩在国内云服务商上的服务器地址 |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: BiliBili
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BiliBili/BiliBili.yaml
      policy: BiliBili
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
> - [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md)、[Global](../Global/README.md) 规则之前。

- 策略组 `BiliBili` 为示例名称，按实际配置替换为你自己的策略组。
- `BiliBili.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 BiliBili 流量被提前直连。
- 本规则合并了哔哩哔哩中国大陆版、港澳台番剧（HMT）与海外版 bilibili.tv，使用时按需要选择策略：日常使用可走直连，观看港澳台限定番剧时切换到港澳台节点，使用海外版时切换到海外节点。海外版域名与海外 IP 分别在「海外版」「海外IP段」分组中。
- 本规则与 [China](../China/README.md) 重叠 100 多条（含 `bilibili.tv`、`biliintl.com`），China 中还有 `domain_keyword: bilibili`，本规则的国内 IP 与 `103.151.150.0/23` 等香港 IP 也在 China 的 IPv4 段内。本规则需要放在 China 规则与 `geoip: CN` 之前，否则切换策略不会生效。
- [Global](../Global/README.md) 中有 `akamaized.net`，会匹配本规则在 Akamai 上的视频镜像与海外版静态资源（如 `upos-hz-mirrorakam.akamaized.net`），本规则需要放在 Global 规则之前。
- [AdBlock](../AdBlock/README.md) 中有 `cm.bilibili.com`、`miniapp.bilibili.com`、`thirdparty.biliapi.com` 三条本规则域名下的子域名，AdBlock 放在本规则之前时这部分请求会被拦截。
- 来源中的 `smtcdns.net`、`mincdn.com` 是其它网站共用的腾讯云 CDN 域名，已收录在 [Tencent](../Tencent/README.md) 中，`biliplus.com` 是第三方非官方站点，均不收录。`ourdvsss.com`、`ksyungslb.com` 等第三方 CDN 只收录来源中列出的精确域名。
- 来源中的 `119.29.29.29`（DNSPod 公共 DNS）与 `203.107.1.0/24`（阿里云 HTTPDNS）被大量 App 共用，不收录。
- IP 段经 RIPEstat 核对：`103.151.150.0/23` 为 BILIBILI HK LIMITED（AS140633）的地址段，其余海外 IP 为香港、台湾的服务器地址（Zenlayer、CDS Global Cloud），国内 IP 为哔哩哔哩在国内云服务商上的服务器地址，均只收录来源中列出的地址，不收录托管商的整个 ASN。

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

### 📄 BiliBili.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BiliBili/BiliBili.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BiliBili/BiliBili.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BiliBili/BiliBili.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BiliBili/BiliBili.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BiliBili/BiliBili.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BiliBili/BiliBili.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/bilibili.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/bilibili.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/BiliBili.list><br><https://raw.githubusercontent.com/LM-Firefly/Rules/master/Global-Services/BiliBiliHMT.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Bilibili.list><br><https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/BilibiliHMT.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/BiliBili/BiliBili.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/BiliBiliIntl/BiliBiliIntl.list> |  |
