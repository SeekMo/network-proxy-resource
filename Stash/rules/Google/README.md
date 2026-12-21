# Google

> Google 相关服务的分流规则，覆盖搜索、账号、Gmail、Drive、Maps、Blogger 等核心服务，各国站点，CDN 与基础服务，广告与统计，Firebase、Go、Flutter 等开发者与开源项目，Fitbit、Nest、Waymo 等硬件与子公司，在中国大陆使用的 Google 域名，以及收购与品牌保护域名，并收录 Google 自有的 IP 段。由 MetaCubeX、ACL4SSR、LM-Firefly、Loyalsoldier、blackmatrix7 的规则合并去重。YouTube 相关域名不收录，另由 YouTube 规则提供。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Google |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Google_Domain.yaml](./Google_Domain.yaml)<br>[Google_IP.yaml](./Google_IP.yaml)<br>[Google_Domain.list](./Google_Domain.list)<br>[Google_IP.list](./Google_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 716 |
| IP-CIDR | 2 |
| TOTAL | 719 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与账号 | 47 | google.com、Gmail、Drive、Maps、Play、Blogger、短链 g.co / goo.gl，以及 .google、.goog、.android 等 Google 品牌顶级域 |
| 广告与统计 | 53 | DoubleClick、AdSense、AdMob、Google Analytics、Tag Manager 等广告与统计域名 |
| 中国大陆服务 | 20 | Google 面向中国大陆注册的 .cn 与 -cn 域名（字体、静态资源、广告、统计等），与其它条目一样走本规则的策略 |
| CDN与基础服务 | 28 | gstatic、googleapis、googleusercontent、gvt1 / gvt2 更新、reCAPTCHA、证书与安全浏览等基础服务 |
| 各国站点 | 264 | google.co.jp、google.com.hk 等各国搜索站点与 Blogspot 各国域名 |
| 开发者与开源 | 91 | Firebase、App Engine、Go、Dart / Flutter、Chromium、TensorFlow、Kaggle、Angular、.dev 域名等 |
| 硬件与子公司 | 24 | Fitbit、Nest、Chromecast、Waymo、Waze、Verily、Wing、X 实验室、GV / CapitalG 等 |
| 收购、品牌保护与其它 | 190 | 历年收购的产品、活动站与 Google 防御性注册的拼写变体域名 |
| IP段 | 2 | Google 自有 ASN（AS15169）的 IPv4 段，YouTube 使用的段归入 YouTube 规则 |

## Stash

### 文件区别

- `Google_Domain.yaml` / `Google_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Google_IP.yaml` / `Google_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  google-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_Domain.yaml
    path: ./rules/Google_Domain.yaml
    interval: 86400

  google-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_IP.yaml
    path: ./rules/Google_IP.yaml
    interval: 86400

rules:
  - RULE-SET, google-domain, Google
  - RULE-SET, google-ip, Google, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  google-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_Domain.list
    path: ./rules/Google_Domain.list
    interval: 86400

  google-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_IP.list
    path: ./rules/Google_IP.list
    interval: 86400

rules:
  - RULE-SET, google-domain, Google
  - RULE-SET, google-ip, Google, no-resolve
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
> - [AdBlock](../AdBlock/README.md)、[AI](../AI/README.md)、[YouTube](../YouTube/README.md) 规则放在本规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `google-domain` 建议放在 `google-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Google` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则不收录 YouTube 相关域名与 IP 段（`youtube.com`、`youtu.be`、`ytimg.com`、`googlevideo.com` 等），由 [YouTube](../YouTube/README.md) 规则提供。但 `googleapis.com`、`google.com` 等后缀与关键词 `google` 仍会匹配到 `youtubei.googleapis.com` 这类 YouTube 接口，`ggpht.com` 也同时承载 YouTube 头像与缩略图，使用 YouTube 规则时应放在本规则之前。
- 部分规则仓库另有 Google CN 规则，把字体、更新、证书校验、广告统计等「在中国大陆可直连」的 Google 域名单独拆出来直连。本规则不做拆分，这些域名全部走同一策略：一部分 Google 请求直连、一部分走代理，会让 Google 同时看到真实 IP 与节点 IP，既暴露真实 IP，又造成出口 IP 不一致，增加账号风控风险。
- 本规则的 `.google` 顶级域、`google.com`、`googleapis.com` 等后缀同时覆盖了 [AI/Google](../AI/Google/README.md) 中的 Gemini、AI Studio、NotebookLM 等域名，`deepmind.com`、`gemma.ai`、`g.ai`、`ai.studio` 已在 AI/Google 中，本规则不再重复收录。希望 Google AI 走 AI 线路时，把 AI 规则放在本规则之前。
- 本规则包含 DoubleClick、AdMob、Google Analytics 等广告与统计域名，同时使用 [AdBlock](../AdBlock/README.md) 时，AdBlock 放在本规则之前，这部分请求会被拦截。
- `domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,google` 等 5 条关键词规则。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,google,Google`。
- QuixoticHeart 的 IP 段是 Google 全部 ASN 公告段（约 6600 条），包含 Google Cloud 客户使用的地址与 `8.8.8.8` 公共 DNS，会把托管在 Google Cloud 上的第三方网站也归到本规则，因此只采集它的域名。它混入的日本、韩国第三方网站（如 `nichibenren.or.jp`）与 `doubleclick1.xyz` 等仿冒域名也不收录。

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

### 📄 Google_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_Domain.yaml
```

</details>

### 📄 Google_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_IP.yaml
```

</details>

### 📄 Google_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_Domain.list
```

</details>

### 📄 Google_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Google/Google_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Google/Google_IP.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo-lite/geosite/google.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/google.list> | 只采集域名，IP 段未采集 |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Google.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Google.list> |  |
| [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules) | <https://raw.githubusercontent.com/Loyalsoldier/clash-rules/release/google.txt> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Google/Google.list> |  |
