# Meta

> Meta 旗下服务的分流规则，覆盖 Facebook、Messenger、Instagram、Threads、WhatsApp、Meta 与 Oculus（Quest）、广告与统计、React 等开源项目、收购业务，以及 Meta 注册的大量品牌保护与拼写变体域名，并收录 Meta 自有的 IPv4 段与 ASN。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重，并手动补充来源缺失的 Threads 主域名，IP 段以 RIPEstat 公告数据核对，只保留 Meta 自有段。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Meta |
| 最后更新时间 | `2026-12-19` |
| 规则文件 | [Meta.yaml](./Meta.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 549 |
| DOMAIN-KEYWORD | 2 |
| IP-CIDR | 14 |
| IP-ASN | 1 |
| TOTAL | 566 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| Facebook | 13 | facebook.com、fb.com、fb.me、fb.watch 等 Facebook 主站、短链与邮件域名 |
| CDN与资源 | 5 | fbcdn、fbsbx 等图片、视频与附件 CDN |
| Messenger | 4 | Messenger 及其短链 m.me |
| Instagram | 13 | Instagram 主站、短链、CDN 与官方子站 |
| Threads | 3 | Threads 主站 threads.com、threads.net 及相关域名（主站为手动补充） |
| WhatsApp | 4 | WhatsApp 主站、wa.me 短链与品牌站 |
| Meta与Oculus | 11 | meta.com（含 Meta Quest 商店与账号）、Oculus 系列域名 |
| 广告与统计 | 9 | Meta 广告平台、Atlas、LiveRail 与第三方像素追踪 |
| 开源与开发者 | 29 | React、Flow、HHVM、RocksDB 等 Meta 开源项目，以及 Open Graph、Parse 等开发者服务 |
| 收购与其它业务 | 20 | Workplace、CrowdTangle、FriendFeed、Internet.org / Free Basics、Terragraph 等 |
| 品牌保护与拼写变体 | 438 | Meta 防御性注册的品牌域名、各国后缀与拼写错误域名 |
| 关键词 | 2 | 域名中包含 facebook、fbcdn 的请求 |
| IP段 | 14 | Meta 自有 ASN（AS32934）公告的 IPv4 段 |
| 自治系统 | 1 | Meta Platforms 自有 ASN |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: Meta
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Meta/Meta.yaml
      policy: Meta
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
> - [AI](../AI/README.md) 规则放在本规则之前。

- 策略组 `Meta` 为示例名称，按实际配置替换为你自己的策略组。
- `Meta.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 Meta 流量被提前直连。
- 本规则的 `facebook.com`、`meta.com` 与关键词 `facebook` 同时覆盖了 [AI/Meta](../AI/Meta/README.md) 中的 Meta AI 域名（如 `ai.meta.com`、`meta-ai-realtime.facebook.com`）。希望 Meta AI 走 AI 线路时，把 AI 规则放在本规则之前。
- `asn: 32934` 匹配 Meta 自有自治系统的全部地址，覆盖范围大于 IP 段，只影响直接用 IP 访问的流量。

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

### 📄 Meta.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Meta/Meta.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Meta/Meta.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Meta/Meta.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Meta/Meta.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Meta/Meta.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Meta/Meta.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/facebook.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Facebook.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Facebook/Facebook.list> |  |
| RIPEstat | <https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS32934> | 用于核对 IP 段，未采集 |
