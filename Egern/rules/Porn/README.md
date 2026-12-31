# Porn

> 成人网站的分流规则，覆盖成人视频与图片网站、成人直播平台、成人动漫与同人站点，以及 .adult、.porn、.xxx、.sex 成人顶级域。由 MetaCubeX、ACL4SSR、LM-Firefly 的规则合并去重。既可以指定代理策略访问，也可以指定 REJECT 用于家长控制或屏蔽。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Porn |
| 最后更新时间 | `2026-12-19` |
| 规则文件 | [Porn.yaml](./Porn.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 6785 |
| DOMAIN-KEYWORD | 1 |
| TOTAL | 6787 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 直播 | 13 | Chaturbate、Stripchat、BongaCams、LiveJasmin 等成人直播平台 |
| 成人顶级域 | 4 | .adult、.porn、.xxx、.sex 成人专用顶级域，匹配该顶级域下的全部网站（.xxx、.sex 为手动补充） |
| 第三方托管子域名 | 2 | 成人网站托管在 BunnyCDN、Amazon S3 上的专用子域名，只匹配这些子域名本身 |
| 动漫与同人 | 340 | 成人动漫、漫画、同人作品与相关商店 |
| 成人网站 | 6427 | 其它成人视频、图片与资讯网站 |
| 关键词 | 1 | 域名中包含 porn 的请求 |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: Porn
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Porn/Porn.yaml
      policy: Porn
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
> - 本规则放在 [Global](../Global/README.md) 规则之前。

- 策略组 `Porn` 为示例名称，按实际配置替换为你自己的策略组。
- Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 Porn 流量被提前直连。
- 来源中的 `10bet.com`、`1xbet.cm`、`1xbet.co.ke`、`df-bet.com` 是博彩网站，不属于成人网站，本规则不收录。
- 本规则绝大部分条目也包含在 [Global](../Global/README.md) 中，希望这部分流量走单独策略时，本规则需要放在 Global 规则之前。少量广告与跟踪域名同时在 [AdBlock](../AdBlock/README.md) 中，AdBlock 放在本规则之前时会被拦截。
- 关键词 `porn` 会匹配所有域名中包含 porn 的请求，范围比域名列表更大。用于屏蔽时这能多拦截一些新站点，用于代理时也可能带上个别名称恰好含 porn 的其它网站。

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

### 📄 Porn.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Porn/Porn.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Porn/Porn.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Porn/Porn.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Porn/Porn.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/Porn/Porn.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/Porn/Porn.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-porn.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Porn.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Porn.list> |  |
