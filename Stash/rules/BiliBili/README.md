# BiliBili

> 哔哩哔哩的分流规则，覆盖中国大陆版主站与短链、接口、视频与图片 CDN、游戏、漫画、猫耳FM、支付，海外版 bilibili.tv，以及哔哩哔哩国内与港澳台服务器的 IP。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的大陆版、港澳台番剧与海外版规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BiliBili |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [BiliBili_Domain.yaml](./BiliBili_Domain.yaml)<br>[BiliBili_IP.yaml](./BiliBili_IP.yaml)<br>[BiliBili_Domain.list](./BiliBili_Domain.list)<br>[BiliBili_IP.list](./BiliBili_IP.list) |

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

## Stash

### 文件区别

- `BiliBili_Domain.yaml` / `BiliBili_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `BiliBili_IP.yaml` / `BiliBili_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  bilibili-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_Domain.yaml
    path: ./rules/BiliBili_Domain.yaml
    interval: 86400

  bilibili-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_IP.yaml
    path: ./rules/BiliBili_IP.yaml
    interval: 86400

rules:
  - RULE-SET, bilibili-domain, BiliBili
  - RULE-SET, bilibili-ip, BiliBili, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  bilibili-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_Domain.list
    path: ./rules/BiliBili_Domain.list
    interval: 86400

  bilibili-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_IP.list
    path: ./rules/BiliBili_IP.list
    interval: 86400

rules:
  - RULE-SET, bilibili-domain, BiliBili
  - RULE-SET, bilibili-ip, BiliBili, no-resolve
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
> - [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md)、[Global](../Global/README.md) 规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `bilibili-domain` 建议放在 `bilibili-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `BiliBili` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则合并了哔哩哔哩中国大陆版、港澳台番剧（HMT）与海外版 bilibili.tv，使用时按需要选择策略：日常使用可走直连，观看港澳台限定番剧时切换到港澳台节点，使用海外版时切换到海外节点。海外版域名与海外 IP 分别在「海外版」「海外IP段」分组中。
- 本规则与 [China](../China/README.md) 重叠 100 多条（含 `bilibili.tv`、`biliintl.com`），China 中还有 `DOMAIN-KEYWORD,bilibili`，本规则的国内 IP 与 `103.151.150.0/23` 等香港 IP 也在 China 的 IPv4 段内。本规则需要放在 China 规则与 `GEOIP,CN` 之前，否则切换策略不会生效。
- [Global](../Global/README.md) 中有 `akamaized.net`，会匹配本规则在 Akamai 上的视频镜像与海外版静态资源（如 `upos-hz-mirrorakam.akamaized.net`），本规则需要放在 Global 规则之前。
- [AdBlock](../AdBlock/README.md) 中有 `cm.bilibili.com`、`miniapp.bilibili.com`、`thirdparty.biliapi.com` 三条本规则域名下的子域名，AdBlock 放在本规则之前时这部分请求会被拦截。
- 来源中的 `smtcdns.net`、`mincdn.com` 是其它网站共用的腾讯云 CDN 域名，已收录在 [Tencent](../Tencent/README.md) 中，`biliplus.com` 是第三方非官方站点，均不收录。`ourdvsss.com`、`ksyungslb.com` 等第三方 CDN 只收录来源中列出的精确域名。
- 来源中的 `119.29.29.29`（DNSPod 公共 DNS）与 `203.107.1.0/24`（阿里云 HTTPDNS）被大量 App 共用，不收录。
- IP 段经 RIPEstat 核对：`103.151.150.0/23` 为 BILIBILI HK LIMITED（AS140633）的地址段，其余海外 IP 为香港、台湾的服务器地址（Zenlayer、CDS Global Cloud），国内 IP 为哔哩哔哩在国内云服务商上的服务器地址，均只收录来源中列出的地址，不收录托管商的整个 ASN。
- 来源中没有关键词，Stash 版本拆成 `BiliBili_Domain` 与 `BiliBili_IP` 两个规则集，条目与其它客户端一致。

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

### 📄 BiliBili_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_Domain.yaml
```

</details>

### 📄 BiliBili_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_IP.yaml
```

</details>

### 📄 BiliBili_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_Domain.list
```

</details>

### 📄 BiliBili_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BiliBili/BiliBili_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BiliBili/BiliBili_IP.list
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
