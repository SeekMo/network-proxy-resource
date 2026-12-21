# Google

> Google 相关服务的分流规则，覆盖搜索、账号、Gmail、Drive、Maps、Blogger 等核心服务，各国站点，CDN 与基础服务，广告与统计，Firebase、Go、Flutter 等开发者与开源项目，Fitbit、Nest、Waymo 等硬件与子公司，在中国大陆使用的 Google 域名，以及收购与品牌保护域名，并收录 Google 自有的 IP 段。由 MetaCubeX、ACL4SSR、LM-Firefly、Loyalsoldier、blackmatrix7 的规则合并去重。YouTube 相关域名不收录，另由 YouTube 规则提供。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Google |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Google.list](./Google.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 1 |
| HOST-SUFFIX | 716 |
| HOST-KEYWORD | 5 |
| IP-CIDR | 2 |
| TOTAL | 724 |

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
| 关键词 | 5 | 域名中包含 google、gmail、appspot、blogspot、recaptcha 的请求 |
| IP段 | 2 | Google 自有 ASN（AS15169）的 IPv4 段，YouTube 使用的段归入 YouTube 规则 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Google/Google.list, tag = Google, img-url = {ICON-URL}, force-policy = Google, update-interval = 604800, opt-parser = false, enabled = true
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
> - [AdBlock](../AdBlock/README.md)、[AI](../AI/README.md)、[YouTube](../YouTube/README.md) 规则放在本规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `Google`，引用时请务必通过 `force-policy` 指定实际策略组。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，Google 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。
- 本规则不收录 YouTube 相关域名与 IP 段（`youtube.com`、`youtu.be`、`ytimg.com`、`googlevideo.com` 等），由 [YouTube](../YouTube/README.md) 规则提供。但 `googleapis.com`、`google.com` 等后缀与关键词 `google` 仍会匹配到 `youtubei.googleapis.com` 这类 YouTube 接口，`ggpht.com` 也同时承载 YouTube 头像与缩略图，使用 YouTube 规则时应放在本规则之前。
- 部分规则仓库另有 Google CN 规则，把字体、更新、证书校验、广告统计等「在中国大陆可直连」的 Google 域名单独拆出来直连。本规则不做拆分，这些域名全部走同一策略：一部分 Google 请求直连、一部分走代理，会让 Google 同时看到真实 IP 与节点 IP，既暴露真实 IP，又造成出口 IP 不一致，增加账号风控风险。
- 本规则的 `.google` 顶级域、`google.com`、`googleapis.com` 等后缀同时覆盖了 [AI/Google](../AI/Google/README.md) 中的 Gemini、AI Studio、NotebookLM 等域名，`deepmind.com`、`gemma.ai`、`g.ai`、`ai.studio` 已在 AI/Google 中，本规则不再重复收录。希望 Google AI 走 AI 线路时，把 AI 规则放在本规则之前。
- 本规则包含 DoubleClick、AdMob、Google Analytics 等广告与统计域名，同时使用 [AdBlock](../AdBlock/README.md) 时，AdBlock 放在本规则之前，这部分请求会被拦截。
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

### 📄 Google.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Google/Google.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Google/Google.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Google/Google.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Google/Google.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Google/Google.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Google/Google.list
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
