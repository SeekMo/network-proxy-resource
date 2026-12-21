# Meta

> Meta 旗下服务的分流规则，覆盖 Facebook、Messenger、Instagram、Threads、WhatsApp、Meta 与 Oculus（Quest）、广告与统计、React 等开源项目、收购业务，以及 Meta 注册的大量品牌保护与拼写变体域名，并收录 Meta 自有的 IPv4 段与 ASN。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重，并手动补充来源缺失的 Threads 主域名，IP 段以 RIPEstat 公告数据核对，只保留 Meta 自有段。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Meta |
| 最后更新时间 | `2026-12-19` |
| 规则文件 | [Meta_Domain.yaml](./Meta_Domain.yaml)<br>[Meta_IP.yaml](./Meta_IP.yaml)<br>[Meta_Domain.list](./Meta_Domain.list)<br>[Meta_IP.list](./Meta_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 549 |
| IP-CIDR | 14 |
| TOTAL | 563 |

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
| IP段 | 14 | Meta 自有 ASN（AS32934）公告的 IPv4 段 |

## Stash

### 文件区别

- `Meta_Domain.yaml` / `Meta_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Meta_IP.yaml` / `Meta_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  meta-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_Domain.yaml
    path: ./rules/Meta_Domain.yaml
    interval: 86400

  meta-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_IP.yaml
    path: ./rules/Meta_IP.yaml
    interval: 86400

rules:
  - RULE-SET, meta-domain, Meta
  - RULE-SET, meta-ip, Meta, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  meta-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_Domain.list
    path: ./rules/Meta_Domain.list
    interval: 86400

  meta-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_IP.list
    path: ./rules/Meta_IP.list
    interval: 86400

rules:
  - RULE-SET, meta-domain, Meta
  - RULE-SET, meta-ip, Meta, no-resolve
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
> - [AI](../AI/README.md) 规则放在本规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `meta-domain` 建议放在 `meta-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Meta` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则的 `facebook.com`、`meta.com` 与关键词 `facebook` 同时覆盖了 [AI/Meta](../AI/Meta/README.md) 中的 Meta AI 域名（如 `ai.meta.com`、`meta-ai-realtime.facebook.com`）。希望 Meta AI 走 AI 线路时，把 AI 规则放在本规则之前。
- `domain` / `ipcidr` 类型规则集不支持关键词与 ASN 匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,facebook`、`DOMAIN-KEYWORD,fbcdn` 与 `IP-ASN,32934`。Meta 的 IP 段已收录在 `Meta_IP` 中。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,fbcdn,Meta`。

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

### 📄 Meta_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_Domain.yaml
```

</details>

### 📄 Meta_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_IP.yaml
```

</details>

### 📄 Meta_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_Domain.list
```

</details>

### 📄 Meta_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Meta/Meta_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Meta/Meta_IP.list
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
