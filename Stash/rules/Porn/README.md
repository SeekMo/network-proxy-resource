# Porn

> 成人网站的分流规则，覆盖成人视频与图片网站、成人直播平台、成人动漫与同人站点，以及 .adult、.porn、.xxx、.sex 成人顶级域。由 MetaCubeX、ACL4SSR、LM-Firefly 的规则合并去重。既可以指定代理策略访问，也可以指定 REJECT 用于家长控制或屏蔽。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Porn |
| 最后更新时间 | `2026-12-19` |
| 规则文件 | [Porn_Domain.yaml](./Porn_Domain.yaml)<br>[Porn_Domain.list](./Porn_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 6785 |
| TOTAL | 6786 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 成人顶级域 | 4 | .adult、.porn、.xxx、.sex 成人专用顶级域，匹配该顶级域下的全部网站（.xxx、.sex 为手动补充） |
| 第三方托管子域名 | 2 | 成人网站托管在 BunnyCDN、Amazon S3 上的专用子域名，只匹配这些子域名本身 |
| 直播 | 13 | Chaturbate、Stripchat、BongaCams、LiveJasmin 等成人直播平台 |
| 动漫与同人 | 340 | 成人动漫、漫画、同人作品与相关商店 |
| 成人网站 | 6427 | 其它成人视频、图片与资讯网站 |

## Stash

### 文件区别

- `Porn_Domain.yaml` / `Porn_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  porn-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Porn/Porn_Domain.yaml
    path: ./rules/Porn_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, porn-domain, Porn
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  porn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Porn/Porn_Domain.list
    path: ./rules/Porn_Domain.list
    interval: 86400

rules:
  - RULE-SET, porn-domain, Porn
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
> - 本规则放在 [Global](../Global/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `Porn` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 来源中的 `10bet.com`、`1xbet.cm`、`1xbet.co.ke`、`df-bet.com` 是博彩网站，不属于成人网站，本规则不收录。
- 本规则绝大部分条目也包含在 [Global](../Global/README.md) 中，希望这部分流量走单独策略时，本规则需要放在 Global 规则之前。少量广告与跟踪域名同时在 [AdBlock](../AdBlock/README.md) 中，AdBlock 放在本规则之前时会被拦截。
- 关键词 `porn` 会匹配所有域名中包含 porn 的请求，范围比域名列表更大。用于屏蔽时这能多拦截一些新站点，用于代理时也可能带上个别名称恰好含 porn 的其它网站。
- 来源中没有 IP 段，Stash 版本只有 `Porn_Domain` 一个规则集。`domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,porn`。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,porn,Porn`。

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

### 📄 Porn_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Porn/Porn_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Porn/Porn_Domain.yaml
```

</details>

### 📄 Porn_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Porn/Porn_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Porn/Porn_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Porn/Porn_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-porn.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Porn.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Porn.list> |  |
