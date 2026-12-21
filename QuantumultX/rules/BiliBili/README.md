# BiliBili

> 哔哩哔哩的分流规则，覆盖中国大陆版主站与短链、接口、视频与图片 CDN、游戏、漫画、猫耳FM、支付，海外版 bilibili.tv，以及哔哩哔哩国内与港澳台服务器的 IP。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的大陆版、港澳台番剧与海外版规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BiliBili |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [BiliBili.list](./BiliBili.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 52 |
| HOST-SUFFIX | 65 |
| IP-CIDR | 14 |
| TOTAL | 131 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 海外版 | 8 | 海外版 bilibili.tv（又称 Bstation）主站、静态资源与 Akamai 视频镜像 |
| 支付 | 2 | 哔哩哔哩支付 |
| 游戏 | 11 | 哔哩哔哩游戏、BIGFUN 等游戏服务 |
| 漫画 | 2 | 哔哩哔哩漫画 |
| 猫耳FM | 3 | 哔哩哔哩旗下猫耳FM（MissEvan） |
| 接口 | 2 | 哔哩哔哩 API 域名 |
| CDN与视频 | 66 | 视频、图片 CDN，以及第三方 CDN 上的哔哩哔哩专用节点 |
| 核心与官网 | 16 | bilibili.com 等主站、短链 b23.tv 与品牌域名 |
| 其它 | 7 | Anitama、MCBBS 等哔哩哔哩旗下或相关站点 |
| 海外IP段 | 7 | BILIBILI HK 的地址段与港澳台服务器地址 |
| IP段 | 7 | 哔哩哔哩在国内云服务商上的服务器地址 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/BiliBili/BiliBili.list, tag = BiliBili, img-url = {ICON-URL}, force-policy = BiliBili, update-interval = 604800, opt-parser = false, enabled = true
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 规则名称，按实际配置填写 |
| `img-url` | 规则图标链接，`{ICON-URL}` 为占位符，按实际配置替换 |
| `force-policy` | 强制使用的策略组，会替换规则文件内每行指定的策略，按实际配置替换 |
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本规则已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md)、[Global](../Global/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `BiliBili`，引用时请务必通过 `force-policy` 指定实际策略组。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，BiliBili 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。
- 本规则合并了哔哩哔哩中国大陆版、港澳台番剧（HMT）与海外版 bilibili.tv，使用时按需要选择策略：日常使用可走直连，观看港澳台限定番剧时切换到港澳台节点，使用海外版时切换到海外节点。海外版域名与海外 IP 分别在「海外版」「海外IP段」分组中。
- 本规则与 [China](../China/README.md) 重叠 100 多条（含 `bilibili.tv`、`biliintl.com`），China 中还有 `DOMAIN-KEYWORD,bilibili`，本规则的国内 IP 与 `103.151.150.0/23` 等香港 IP 也在 China 的 IPv4 段内。本规则需要放在 China 规则与 `GEOIP,CN` 之前，否则切换策略不会生效。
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

### 📄 BiliBili.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/BiliBili/BiliBili.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/BiliBili/BiliBili.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/BiliBili/BiliBili.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/BiliBili/BiliBili.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/BiliBili/BiliBili.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/BiliBili/BiliBili.list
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
