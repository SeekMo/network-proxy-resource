# TikTok

> TikTok 国际版相关服务的分流规则，覆盖 TikTok 主站与接口、CDN 与静态资源、TikTok Shop、CapCut，以及 TikTok 使用的字节跳动海外基础服务与归因统计域名。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，不含抖音等国内服务，抖音中国大陆版见 DouYin 规则。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | TikTok |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [TikTok_Domain.yaml](./TikTok_Domain.yaml)<br>[TikTok_Domain.list](./TikTok_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 6 |
| DOMAIN-SUFFIX | 85 |
| TOTAL | 91 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与生态 | 21 | tiktok.com、接口域名、TikTok Minis、TikTok Music，以及原 Musical.ly 域名 |
| CDN与静态资源 | 36 | TikTok 专用 CDN，以及在 Akamai、bytefcdn、worldfcdn 等 CDN 服务商上的 CNAME 域名 |
| TikTok Shop | 3 | TikTok 电商平台 |
| CapCut | 5 | 字节跳动海外版剪辑工具 CapCut（剪映国际版） |
| 字节跳动海外服务 | 22 | TikTok 依赖的字节跳动海外存储、图片、接口、特效资源与负载均衡 |
| 统计与归因 | 4 | TikTok 使用的 AppsFlyer 归因统计子域名 |

## Stash

### 文件区别

- `TikTok_Domain.yaml` / `TikTok_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  tiktok-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TikTok/TikTok_Domain.yaml
    path: ./rules/TikTok_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, tiktok-domain, TikTok
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  tiktok-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TikTok/TikTok_Domain.list
    path: ./rules/TikTok_Domain.list
    interval: 86400

rules:
  - RULE-SET, tiktok-domain, TikTok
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
> - 本规则放在 [China](../China/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `TikTok` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 来源中的 `snssdk.com`、`bytedapm.com` 同时被今日头条、抖音等国内 App 使用，已收录在 [China](../China/README.md) 中，本规则不收录，避免国内流量被代理。`trae.ai`、`marscode.com` 属于字节跳动的 AI 编程工具 Trae，已收录在 [AI/Others](../AI/Others/README.md) 中。
- 抖音中国大陆版见 [DouYin](../DouYin/README.md)，两个规则没有重叠。
- China 规则中也含有 `tiktokd.net`、`tiktokd.org`，本规则需要放在 China 规则之前，否则这部分请求会被直连。
- 来源中没有 IP 段，Stash 版本只有 `TikTok_Domain` 一个规则集。`domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,tiktok` 与 `DOMAIN-KEYWORD,musical.ly`。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,tiktok,TikTok`。
- QuixoticHeart 还收录了 `pstatp.com`、`byteimg.com`、`bytedance.com`、`byteglb.com` 下的子域名（含抖音火山版直播流），以及 `musemuse.cn`、腾讯云直播 CDN `tlivecdn.com`。这些是字节跳动、腾讯在国内使用的域名，已收录在 [DouYin](../DouYin/README.md)、[China](../China/README.md)，本规则不收录，避免国内流量被代理。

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

### 📄 TikTok_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TikTok/TikTok_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TikTok/TikTok_Domain.yaml
```

</details>

### 📄 TikTok_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TikTok/TikTok_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TikTok/TikTok_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TikTok/TikTok_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/tiktok.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/tiktok.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Global-Services/TikTok.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/TikTok.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/TikTok/TikTok.list> |  |
