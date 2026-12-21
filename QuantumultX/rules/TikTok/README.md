# TikTok

> TikTok 国际版相关服务的分流规则，覆盖 TikTok 主站与接口、CDN 与静态资源、TikTok Shop、CapCut，以及 TikTok 使用的字节跳动海外基础服务与归因统计域名。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，不含抖音等国内服务，抖音中国大陆版见 DouYin 规则。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | TikTok |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [TikTok.list](./TikTok.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 6 |
| HOST-SUFFIX | 85 |
| HOST-KEYWORD | 2 |
| TOTAL | 93 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与生态 | 21 | tiktok.com、接口域名、TikTok Minis、TikTok Music，以及原 Musical.ly 域名 |
| CDN与静态资源 | 36 | TikTok 专用 CDN，以及在 Akamai、bytefcdn、worldfcdn 等 CDN 服务商上的 CNAME 域名 |
| TikTok Shop | 3 | TikTok 电商平台 |
| CapCut | 5 | 字节跳动海外版剪辑工具 CapCut（剪映国际版） |
| 字节跳动海外服务 | 22 | TikTok 依赖的字节跳动海外存储、图片、接口、特效资源与负载均衡 |
| 统计与归因 | 4 | TikTok 使用的 AppsFlyer 归因统计子域名 |
| 关键词 | 2 | 域名中包含 tiktok、musical.ly 的请求 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/TikTok/TikTok.list, tag = TikTok, img-url = {ICON-URL}, force-policy = TikTok, update-interval = 604800, opt-parser = false, enabled = true
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 规则名称，按实际配置填写 |
| `img-url` | 规则图标链接，`{ICON-URL}` 为占位符，按实际配置替换 |
| `force-policy` | 强制使用的策略组，会替换规则文件内每行指定的策略，按实际配置替换 |
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本规则已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在 [China](../China/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `TikTok`，引用时请务必通过 `force-policy` 指定实际策略组。
- 来源中的 `snssdk.com`、`bytedapm.com` 同时被今日头条、抖音等国内 App 使用，已收录在 [China](../China/README.md) 中，本规则不收录，避免国内流量被代理。`trae.ai`、`marscode.com` 属于字节跳动的 AI 编程工具 Trae，已收录在 [AI/Others](../AI/Others/README.md) 中。
- 抖音中国大陆版见 [DouYin](../DouYin/README.md)，两个规则没有重叠。
- China 规则中也含有 `tiktokd.net`、`tiktokd.org`，本规则需要放在 China 规则之前，否则这部分请求会被直连。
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

### 📄 TikTok.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/TikTok/TikTok.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TikTok/TikTok.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TikTok/TikTok.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TikTok/TikTok.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TikTok/TikTok.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/TikTok/TikTok.list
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
