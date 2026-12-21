# YouTube

> YouTube 相关服务的分流规则，覆盖 YouTube 主站与短链、YouTube Kids / Gaming / Music 等产品、googlevideo 视频流与 ytimg 图片 CDN、YouTube 专用接口、YouTube Go 与各国站点，并收录 YouTube 使用的 IP 段。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，与 Google 其它服务共用的域名留在 Google 规则。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | YouTube |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [YouTube.list](./YouTube.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 2 |
| HOST-SUFFIX | 176 |
| HOST-KEYWORD | 1 |
| IP-CIDR | 2 |
| IP6-CIDR | 1 |
| TOTAL | 182 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与生态 | 12 | youtube.com、youtu.be / yt.be 短链、无 Cookie 嵌入域名、YouTube Kids / Gaming / Education 等，以及 .youtube 品牌顶级域 |
| 视频与CDN | 5 | googlevideo 视频流、ytimg 图片，以及头像与缩略图专用的 yt3 子域名 |
| 接口 | 5 | YouTube App 与嵌入播放器使用的 googleapis / l.google.com 接口 |
| YouTube Go | 6 | 已停止服务的轻量版 YouTube Go |
| 各国站点 | 150 | youtube.co.jp、youtube.com.hk 等各国域名 |
| 关键词 | 1 | 域名中包含 youtube 的请求 |
| IP段 | 3 | YouTube 使用的 IPv4 / IPv6 段（属于 Google AS15169） |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/YouTube/YouTube.list, tag = YouTube, img-url = {ICON-URL}, force-policy = YouTube, update-interval = 604800, opt-parser = false, enabled = true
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
> - 本规则放在 [Google](../Google/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `YouTube`，引用时请务必通过 `force-policy` 指定实际策略组。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，YouTube 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。
- 本规则应放在 [Google](../Google/README.md) 规则之前。Google 规则的 `googleapis.com`、`google.com` 等后缀与关键词 `google` 同样会匹配 `youtubei.googleapis.com`、`youtube-ui.l.google.com` 等 YouTube 接口，放在后面时这部分请求会走 Google 的策略。
- 来源中的 `ggpht.com`、`gvt1.com`、`gvt2.com`、`video.google.com` 同时用于 Google Play、Google Photos、Chrome 更新等其它 Google 服务，本规则不收录整条后缀，只收录 YouTube 专用的 `yt3.ggpht.com`，其余仍由 Google 规则提供。YouTube 与 Google 建议使用同一线路，避免出口 IP 不一致。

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

### 📄 YouTube.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/YouTube/YouTube.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/YouTube/YouTube.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/YouTube/YouTube.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/YouTube/YouTube.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/YouTube/YouTube.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/YouTube/YouTube.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/youtube.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/youtube.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Global-Services/YouTube.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/YouTube.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/YouTube/YouTube.list> |  |
