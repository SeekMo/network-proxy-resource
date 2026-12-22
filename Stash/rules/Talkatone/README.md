# Talkatone

> Talkatone 的分流规则，覆盖 Talkatone 主站与短链域名、App 依赖的广告与归因统计、IP 定位与 GIF 等第三方服务，以及 Talkatone 服务器所在的 IPv4 段。由 MetaCubeX、iab0x00 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Talkatone |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Talkatone_Domain.yaml](./Talkatone_Domain.yaml)<br>[Talkatone_IP.yaml](./Talkatone_IP.yaml)<br>[Talkatone_Domain.list](./Talkatone_Domain.list)<br>[Talkatone_IP.list](./Talkatone_IP.list) |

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

## Stash

### 文件区别

- `Talkatone_Domain.yaml` / `Talkatone_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Talkatone_IP.yaml` / `Talkatone_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  talkatone-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_Domain.yaml
    path: ./rules/Talkatone_Domain.yaml
    interval: 86400

  talkatone-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_IP.yaml
    path: ./rules/Talkatone_IP.yaml
    interval: 86400

rules:
  - RULE-SET, talkatone-domain, Talkatone
  - RULE-SET, talkatone-ip, Talkatone, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  talkatone-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_Domain.list
    path: ./rules/Talkatone_Domain.list
    interval: 86400

  talkatone-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_IP.list
    path: ./rules/Talkatone_IP.list
    interval: 86400

rules:
  - RULE-SET, talkatone-domain, Talkatone
  - RULE-SET, talkatone-ip, Talkatone, no-resolve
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
> - 本规则放在 [IPGeo](../IPGeo/README.md)、[Global](../Global/README.md) 规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `talkatone-domain` 建议放在 `talkatone-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Talkatone` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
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

### 📄 Talkatone_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_Domain.yaml
```

</details>

### 📄 Talkatone_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_IP.yaml
```

</details>

### 📄 Talkatone_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_Domain.list
```

</details>

### 📄 Talkatone_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Talkatone/Talkatone_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Talkatone/Talkatone_IP.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/talkatone.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/talkatone.list> |  |
| [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) | <https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Talkatone.txt> |  |
