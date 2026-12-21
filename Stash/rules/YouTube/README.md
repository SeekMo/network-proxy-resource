# YouTube

> YouTube 相关服务的分流规则，覆盖 YouTube 主站与短链、YouTube Kids / Gaming / Music 等产品、googlevideo 视频流与 ytimg 图片 CDN、YouTube 专用接口、YouTube Go 与各国站点，并收录 YouTube 使用的 IP 段。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，与 Google 其它服务共用的域名留在 Google 规则。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | YouTube |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [YouTube_Domain.yaml](./YouTube_Domain.yaml)<br>[YouTube_IP.yaml](./YouTube_IP.yaml)<br>[YouTube_Domain.list](./YouTube_Domain.list)<br>[YouTube_IP.list](./YouTube_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 176 |
| IP-CIDR | 2 |
| IP-CIDR6 | 1 |
| TOTAL | 181 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与生态 | 12 | youtube.com、youtu.be / yt.be 短链、无 Cookie 嵌入域名、YouTube Kids / Gaming / Education 等，以及 .youtube 品牌顶级域 |
| 视频与CDN | 5 | googlevideo 视频流、ytimg 图片，以及头像与缩略图专用的 yt3 子域名 |
| 接口 | 5 | YouTube App 与嵌入播放器使用的 googleapis / l.google.com 接口 |
| YouTube Go | 6 | 已停止服务的轻量版 YouTube Go |
| 各国站点 | 150 | youtube.co.jp、youtube.com.hk 等各国域名 |
| IP段 | 3 | YouTube 使用的 IPv4 / IPv6 段（属于 Google AS15169） |

## Stash

### 文件区别

- `YouTube_Domain.yaml` / `YouTube_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `YouTube_IP.yaml` / `YouTube_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  youtube-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_Domain.yaml
    path: ./rules/YouTube_Domain.yaml
    interval: 86400

  youtube-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_IP.yaml
    path: ./rules/YouTube_IP.yaml
    interval: 86400

rules:
  - RULE-SET, youtube-domain, YouTube
  - RULE-SET, youtube-ip, YouTube, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  youtube-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_Domain.list
    path: ./rules/YouTube_Domain.list
    interval: 86400

  youtube-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_IP.list
    path: ./rules/YouTube_IP.list
    interval: 86400

rules:
  - RULE-SET, youtube-domain, YouTube
  - RULE-SET, youtube-ip, YouTube, no-resolve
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
> - 本规则放在 [Google](../Google/README.md) 规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `youtube-domain` 建议放在 `youtube-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `YouTube` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则应放在 [Google](../Google/README.md) 规则之前。Google 规则的 `googleapis.com`、`google.com` 等后缀与关键词 `google` 同样会匹配 `youtubei.googleapis.com`、`youtube-ui.l.google.com` 等 YouTube 接口，放在后面时这部分请求会走 Google 的策略。
- 来源中的 `ggpht.com`、`gvt1.com`、`gvt2.com`、`video.google.com` 同时用于 Google Play、Google Photos、Chrome 更新等其它 Google 服务，本规则不收录整条后缀，只收录 YouTube 专用的 `yt3.ggpht.com`，其余仍由 Google 规则提供。YouTube 与 Google 建议使用同一线路，避免出口 IP 不一致。
- `domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,youtube`。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,youtube,YouTube`。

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

### 📄 YouTube_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_Domain.yaml
```

</details>

### 📄 YouTube_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_IP.yaml
```

</details>

### 📄 YouTube_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_Domain.list
```

</details>

### 📄 YouTube_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/YouTube/YouTube_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/YouTube/YouTube_IP.list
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
