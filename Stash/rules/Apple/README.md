# Apple

> Apple 旗下服务的分流规则，覆盖 apple.com、iCloud、App Store 与 Apple Music / TV / Books 等媒体服务、系统更新与地图推送等网络服务、Swift 与 WebKit 等开发者项目、各类硬件产品与 Beats 域名，以及 Apple 注册的大量品牌保护与拼写变体域名，并收录 Apple 自有的 IPv4 段。由 MetaCubeX、LM-Firefly、Loyalsoldier 的规则合并去重，中文域名统一转成 Punycode，IP 段以 RIPEstat 公告数据核对，只保留 Apple 自有段。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Apple |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Apple_Domain.yaml](./Apple_Domain.yaml)<br>[Apple_IP.yaml](./Apple_IP.yaml)<br>[Apple_Domain.list](./Apple_Domain.list)<br>[Apple_IP.list](./Apple_IP.list) |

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
| 核心与官网 | 8 | apple.com、apple.co、appleid.com、me.com、mac.com 及 Apple 自有 CDN aaplimg.com、apple-dns.net 等主域名 |
| 第三方CDN托管 | 18 | Apple 在 Akamai（akadns.net、edgekey.net、akamaized.net）、Adobe 统计（omtrdc.net）、AWS 上使用的专属子域名 |
| 中国大陆域名 | 60 | Apple 面向中国大陆注册的 .cn 与 .com.cn 域名（含中文域名），与其它条目一样走本规则的策略 |
| iCloud | 43 | iCloud、CloudKit 及其各国后缀与拼写变体 |
| App Store与媒体 | 72 | App Store、iTunes、mzstatic 静态资源、Apple Music、Apple TV、Apple Books、Podcasts、Apple News 等 |
| 系统与网络服务 | 6 | cdn-apple.com、Apple 地图 MapKit、Live Photos 等系统服务域名 |
| 开发者 | 29 | Swift、WebKit、ResearchKit、CareKit、Darwin、WebObjects 等开发者与开源项目 |
| 硬件与产品 | 182 | iPhone、iPad、iPod、iMac、MacBook、Apple Watch、HomePod、Face ID 等产品域名 |
| Beats | 555 | Beats 耳机及 Apple 收回的仿冒 Beats 网站域名 |
| 品牌保护与其它 | 582 | Apple 防御性注册的品牌域名、拼写错误域名、收购业务（Shazam、Texture、FoundationDB 等）与经 UDRP 收回的仿冒网站 |
| IP段 | 10 | Apple 自有 ASN（AS714）公告的 IPv4 段 |

## Stash

### 文件区别

- `Apple_Domain.yaml` / `Apple_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Apple_IP.yaml` / `Apple_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  apple-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_Domain.yaml
    path: ./rules/Apple_Domain.yaml
    interval: 86400

  apple-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_IP.yaml
    path: ./rules/Apple_IP.yaml
    interval: 86400

rules:
  - RULE-SET, apple-domain, Apple
  - RULE-SET, apple-ip, Apple, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  apple-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_Domain.list
    path: ./rules/Apple_Domain.list
    interval: 86400

  apple-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_IP.list
    path: ./rules/Apple_IP.list
    interval: 86400

rules:
  - RULE-SET, apple-domain, Apple
  - RULE-SET, apple-ip, Apple, no-resolve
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
> - [AdBlock](../AdBlock/README.md)、[AI](../AI/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则与 `GEOIP,CN` 之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `apple-domain` 建议放在 `apple-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Apple` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则的 `apple.com`、`icloud.com` 等后缀同时覆盖了 [AI/Apple](../AI/Apple/README.md) 中的 Apple Intelligence 与 Siri 域名（如 `smoot.apple.com`、`guzzoni.apple.com`）。希望 Apple AI 走 AI 线路时，把 AI 规则放在本规则之前。
- 部分规则仓库另有 Apple CN 规则（如 MetaCubeX 的 apple-cn），把 App Store、软件更新、iCloud 等「在中国大陆可直连」的 Apple 域名单独拆出来直连。本规则不做拆分，这些域名全部走同一策略：一部分 Apple 请求直连、一部分走代理，会让 Apple 同时看到真实 IP 与节点 IP，既暴露真实 IP，又造成出口 IP 不一致，增加 Apple ID 风控风险。
- [China](../China/README.md) 规则中也有 `aaplimg.com`、`mzstatic.com`、`me.com`、`beatsbydre.com` 以及 Apple 在中国大陆的 IP 段（属于本规则的 `17.0.0.0/8` 与 `2403:300::/32` 等 IPv6 段）。本规则需要放在 China 规则与 `GEOIP,CN` 之前，Apple 的请求才会统一走本规则的策略。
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

### 📄 Apple_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_Domain.yaml
```

</details>

### 📄 Apple_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_IP.yaml
```

</details>

### 📄 Apple_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_Domain.list
```

</details>

### 📄 Apple_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Apple/Apple_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Apple/Apple_IP.list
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
