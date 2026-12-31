# BlockHttpDNS

> 拦截国内 App 内置 HTTPDNS 的规则。App 通过 HTTPDNS 直接向厂商自己的服务器查询 IP 并按 IP 连接，代理客户端看不到域名，域名分流、广告拦截与 MITM 重写都会失效。拦截后 App 退回系统 DNS，这些规则重新生效，访问的域名也不再上报给厂商的 HTTPDNS 服务器。由 QuixoticHeart、MetaCubeX、VirgilClyne、fmz200、your98k 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BlockHttpDNS |
| 最后更新时间 | `2026-12-25` |
| 规则文件 | [BlockHttpDNS.yaml](./BlockHttpDNS.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 25 |
| DOMAIN-SUFFIX | 54 |
| DOMAIN-KEYWORD | 2 |
| IP-CIDR | 76 |
| IP-CIDR6 | 7 |
| TOTAL | 164 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 美团 | 6 | 美团 HTTPDNS，以及美团使用的腾讯云 DNSPod 解析接口 |
| 腾讯 | 12 | 微信、微信支付、酷狗与腾讯云 HTTPDNS（httpdns.pro、tencenthttpdns.cn 等） |
| 阿里巴巴 | 8 | 阿里云与夸克 HTTPDNS，以及淘宝、支付宝的 AMDC 调度接口 |
| 网易 | 7 | 网易云音乐、LOFTER、网易云信等 HTTPDNS |
| 字节跳动 | 3 | 字节跳动 App 与火山引擎的 HTTPDNS |
| 手机厂商 | 6 | OPPO（HeyTap）、小米浏览器与小米推送的 HTTPDNS |
| 其它 App 与云服务 | 26 | 微博、B 站、快手、爱奇艺、京东、知乎、斗鱼、YY、陌陌、Keep、央视、作业帮、滴滴，以及金山云等 HTTPDNS |
| 百度 | 5 | 百度与百度智能云 HTTPDNS |
| 华为 | 6 | 华为云与华为终端云 HTTPDNS |
| 关键词 | 2 | 域名中包含 httpdns、httpsdns 的请求，用于拦截来源尚未收录的新域名 |
| HTTPDNS 服务器 IP | 83 | 各家 HTTPDNS 服务器的 IPv4 / IPv6 地址（其中多数为微信 HTTPDNS 在各地的地址），App 常直接用写死的 IP 请求 HTTPDNS |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: BlockHttpDNS
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
      policy: REJECT
      update_interval: 86400
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `name` | 规则名称，用于日志与调试，可省略 |
| `match` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `policy` | 策略，本规则固定为 `REJECT` |
| `update_interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在 [LAN](../LAN/README.md)、[AdBlock](../AdBlock/README.md) 之后，[AI](../AI/README.md) 及其它所有分流规则之前。[Tencent](../Tencent/README.md)、[Baidu](../Baidu/README.md)、[BiliBili](../BiliBili/README.md)、[China](../China/README.md)、[Global](../Global/README.md) 规则覆盖了部分 HTTPDNS 域名与 IP，放在后面时这部分请求会被放行。

- `BlockHttpDNS.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- 本规则只拦截 HTTPDNS 查询，不影响 App 的正常访问。个别 App 改用系统 DNS 后，首次启动或加载可能稍慢。
- 遇到某个 App 加载异常时，可暂时停用本规则排查。社区曾反馈拦截 `202.90.110.46`（美团 HTTPDNS）后美团部分内容加载不出来，遇到时可在本规则之前加一条 `ip_cidr` 规则（`match: 202.90.110.46/32`、`policy: DIRECT`、`no_resolve: true`）放行。
- QuixoticHeart 把知乎 HTTPDNS 的单个地址放宽成了 `118.89.204.0/23` 与 `2402:4e00:1200::/40` 两个腾讯云网段，会误拦同段的其它服务，本规则改用 VirgilClyne 中的精确地址。
- fmz200 的模块中，`twns.p2ptun.qq.com`、`tp2p.kg.qq.com` 是腾讯的 P2P 穿透服务，不是 HTTPDNS。`186.76.76.200` 是百度智能云 `180.76.76.200` 的笔误（186.76.0.0/16 属于南美运营商）。这几条都不收录。
- your98k 的覆写中，`123.207.209.142`、`139.199.240.84` 无法确认用途，不收录。`gslbali.ximalaya.com` 可能承载喜马拉雅的其它功能，只在 BlockHttpDNS 模块中按路径拦截。
- 关键词 `domain_keyword: httpdns` 与 `domain_keyword: httpsdns` 会匹配所有带这些字样的域名，云厂商的 HTTPDNS 管理页面也可能被拦截，需要访问时可暂时停用本规则。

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

### 📄 BlockHttpDNS.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/httpdns.list> |  |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-httpdns-cn.list> |  |
| [VirgilClyne/GetSomeFries](https://github.com/VirgilClyne/GetSomeFries) | <https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/ruleset/HTTPDNS.Block.list> |  |
| [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | <https://raw.githubusercontent.com/fmz200/wool_scripts/main/Surge/module/blockHTTPDNS.module> |  |
| [your98k/Rule-Hub](https://github.com/your98k/Rule-Hub) | <https://raw.githubusercontent.com/your98k/Rule-Hub/main/Stash/HTTPDNSGuard.stoverride> |  |
| [可莉 Block_HTTPDNS](https://hub.kelee.one) | <https://hub.kelee.one/plugins/Block_HTTPDNS.lpx> | 仅参考，未采集 |
