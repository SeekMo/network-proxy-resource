# BlockHttpDNS

> 拦截国内 App 内置 HTTPDNS 的规则。App 通过 HTTPDNS 直接向厂商自己的服务器查询 IP 并按 IP 连接，代理客户端看不到域名，域名分流、广告拦截与 MITM 重写都会失效。拦截后 App 退回系统 DNS，这些规则重新生效，访问的域名也不再上报给厂商的 HTTPDNS 服务器。由 QuixoticHeart、MetaCubeX、VirgilClyne、fmz200、your98k 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BlockHttpDNS |
| 最后更新时间 | `2026-12-25` |
| 规则文件 | [BlockHttpDNS_Domain.yaml](./BlockHttpDNS_Domain.yaml)<br>[BlockHttpDNS_IP.yaml](./BlockHttpDNS_IP.yaml)<br>[BlockHttpDNS_Domain.list](./BlockHttpDNS_Domain.list)<br>[BlockHttpDNS_IP.list](./BlockHttpDNS_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 25 |
| DOMAIN-SUFFIX | 54 |
| IP-CIDR | 76 |
| IP-CIDR6 | 7 |
| TOTAL | 162 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 美团 | 6 | 美团 HTTPDNS，以及美团使用的腾讯云 DNSPod 解析接口 |
| 腾讯 | 12 | 微信、微信支付、酷狗与腾讯云 HTTPDNS（httpdns.pro、tencenthttpdns.cn 等） |
| 阿里巴巴 | 8 | 阿里云与夸克 HTTPDNS，以及淘宝、支付宝的 AMDC 调度接口 |
| 百度 | 5 | 百度与百度智能云 HTTPDNS |
| 华为 | 6 | 华为云与华为终端云 HTTPDNS |
| 网易 | 7 | 网易云音乐、LOFTER、网易云信等 HTTPDNS |
| 字节跳动 | 3 | 字节跳动 App 与火山引擎的 HTTPDNS |
| 手机厂商 | 6 | OPPO（HeyTap）、小米浏览器与小米推送的 HTTPDNS |
| 其它 App 与云服务 | 26 | 微博、B 站、快手、爱奇艺、京东、知乎、斗鱼、YY、陌陌、Keep、央视、作业帮、滴滴，以及金山云等 HTTPDNS |
| HTTPDNS 服务器 IP | 83 | 各家 HTTPDNS 服务器的 IPv4 / IPv6 地址（其中多数为微信 HTTPDNS 在各地的地址），App 常直接用写死的 IP 请求 HTTPDNS |

## Stash

### 文件区别

- `BlockHttpDNS_Domain.yaml` / `BlockHttpDNS_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `BlockHttpDNS_IP.yaml` / `BlockHttpDNS_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  blockhttpdns-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
    path: ./rules/BlockHttpDNS_Domain.yaml
    interval: 86400

  blockhttpdns-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
    path: ./rules/BlockHttpDNS_IP.yaml
    interval: 86400

rules:
  - RULE-SET, blockhttpdns-domain, REJECT
  - RULE-SET, blockhttpdns-ip, REJECT, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  blockhttpdns-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
    path: ./rules/BlockHttpDNS_Domain.list
    interval: 86400

  blockhttpdns-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
    path: ./rules/BlockHttpDNS_IP.list
    interval: 86400

rules:
  - RULE-SET, blockhttpdns-domain, REJECT
  - RULE-SET, blockhttpdns-ip, REJECT, no-resolve
```

</details>

参数说明：

| 参数 | 说明 |
| --- | --- |
| `type` | 规则集来源，远程文件为 `http` |
| `behavior` | 规则集类型，必须与文件内容一致：域名文件为 `domain`，IP 文件为 `ipcidr` |
| `format` | 文件格式：`.yaml` 文件（首行 `payload:`）填 `yaml`，`.list` 文件（每行一条）填 `text` |
| `url` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `path` | 规则集在本地的缓存路径，每个规则集需唯一 |
| `interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在 [LAN](../LAN/README.md)、[AdBlock](../AdBlock/README.md) 之后，[AI](../AI/README.md) 及其它所有分流规则之前。[Tencent](../Tencent/README.md)、[Baidu](../Baidu/README.md)、[BiliBili](../BiliBili/README.md)、[China](../China/README.md)、[Global](../Global/README.md) 规则覆盖了部分 HTTPDNS 域名与 IP，放在后面时这部分请求会被放行。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `blockhttpdns-domain` 建议放在 `blockhttpdns-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 本规则只拦截 HTTPDNS 查询，不影响 App 的正常访问。个别 App 改用系统 DNS 后，首次启动或加载可能稍慢。
- 遇到某个 App 加载异常时，可暂时停用本规则排查。社区曾反馈拦截 `202.90.110.46`（美团 HTTPDNS）后美团部分内容加载不出来，遇到时可在本规则之前加一条 `- IP-CIDR,202.90.110.46/32,DIRECT,no-resolve` 放行。
- QuixoticHeart 把知乎 HTTPDNS 的单个地址放宽成了 `118.89.204.0/23` 与 `2402:4e00:1200::/40` 两个腾讯云网段，会误拦同段的其它服务，本规则改用 VirgilClyne 中的精确地址。
- fmz200 的模块中，`twns.p2ptun.qq.com`、`tp2p.kg.qq.com` 是腾讯的 P2P 穿透服务，不是 HTTPDNS。`186.76.76.200` 是百度智能云 `180.76.76.200` 的笔误（186.76.0.0/16 属于南美运营商）。这几条都不收录。
- your98k 的覆写中，`123.207.209.142`、`139.199.240.84` 无法确认用途，不收录。`gslbali.ximalaya.com` 可能承载喜马拉雅的其它功能，只在 BlockHttpDNS 模块中按路径拦截。
- `domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,httpdns` 与 `DOMAIN-KEYWORD,httpsdns`。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,httpdns,REJECT` 与 `- DOMAIN-KEYWORD,httpsdns,REJECT`，或改用 [BlockHttpDNS 覆写](../../override/BlockHttpDNS/README.md)（已包含）。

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

### 📄 BlockHttpDNS_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml
```

</details>

### 📄 BlockHttpDNS_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.yaml
```

</details>

### 📄 BlockHttpDNS_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.list
```

</details>

### 📄 BlockHttpDNS_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BlockHttpDNS/BlockHttpDNS_IP.list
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
