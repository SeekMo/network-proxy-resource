# Microsoft

> Microsoft 旗下服务的分流规则，覆盖 microsoft.com 官网、账号与认证、Office 与 Microsoft 365（Outlook、OneDrive、Teams、Skype 等）、Azure 云服务（含世纪互联运营的 Azure 中国）、Bing 与 MSN、Windows 与系统服务、Xbox 与 Bethesda、Minecraft 等游戏、Visual Studio 等开发者服务、广告与统计，以及 Microsoft 的品牌顶级域。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重，剔除 Akamai 共用域名与不属于 Microsoft 的第三方服务。GitHub 与 npm 拆分为单独的 GitHub 规则。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Microsoft |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Microsoft_Domain.yaml](./Microsoft_Domain.yaml)<br>[Microsoft_Domain.list](./Microsoft_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 705 |
| TOTAL | 707 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 第三方CDN托管 | 22 | Microsoft 在 Akamai、Edgio 等第三方平台上使用的专属子域名 |
| 品牌顶级域 | 9 | .microsoft、.azure、.bing、.office、.windows、.xbox 等 Microsoft 注册的顶级域 |
| 广告与统计 | 14 | Microsoft Advertising（Bing Ads）、Clarity、Application Insights、遥测上报等 |
| 账号与认证 | 40 | Microsoft 账户（live.com）、Entra ID（microsoftonline.com、msauth）、证书与 OCSP 等 |
| Xbox与游戏 | 53 | Xbox、Game Pass、PlayFab、Minecraft、Mojang、Bethesda 等游戏业务 |
| Office与Microsoft 365 | 87 | Office、Outlook、Hotmail、OneDrive、SharePoint、Teams、Skype、Yammer、Dynamics、Power Platform 等 |
| Azure云服务 | 149 | Azure 公有云、Azure 中国（世纪互联）与 Azure 上的网站、存储、CDN 域名 |
| Bing与MSN | 75 | Bing 搜索、MSN、Microsoft Start、Microsoft 翻译、微软小冰、Cortana 等 |
| Windows与系统服务 | 51 | Windows、Windows 更新、Edge、网络连通性检测、Surface、Microsoft Store、aka.ms 短链等 |
| 开发者 | 57 | Visual Studio、VS Code、.NET、NuGet、PowerShell、Xamarin、MakeCode 等开发者服务 |
| 核心与官网 | 97 | microsoft.com 及各国后缀、Microsoft 官方活动与社区站点 |
| 收购、活动与其它 | 53 | Microsoft 收购业务、营销活动、研究项目与其它品牌域名 |

## Stash

### 文件区别

- `Microsoft_Domain.yaml` / `Microsoft_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  microsoft-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Microsoft/Microsoft_Domain.yaml
    path: ./rules/Microsoft_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, microsoft-domain, Microsoft
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  microsoft-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Microsoft/Microsoft_Domain.list
    path: ./rules/Microsoft_Domain.list
    interval: 86400

rules:
  - RULE-SET, microsoft-domain, Microsoft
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
> - [AdBlock](../AdBlock/README.md)、[AI](../AI/README.md)、[GitHub](../GitHub/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则与 `GEOIP,CN` 之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `Microsoft` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则的 `microsoft.com`、`bing.com`、`azure.com` 等后缀与关键词 `microsoft` 同时覆盖了 [AI/Microsoft](../AI/Microsoft/README.md) 中的 Copilot 域名（如 `copilot.microsoft.com`、`sydney.bing.com`）。只在 AI/Microsoft 中出现的 `copilot.com`、`copilot-stg.com` 本规则不再重复收录。希望 Copilot 走 AI 线路时，把 AI 规则放在本规则之前。
- GitHub 与 npm 由 [GitHub](../GitHub/README.md) 规则提供，本规则不再收录。GitHub Actions 的结果存储位于 `blob.core.windows.net` 下，会被本规则的 `windows.net` 覆盖，使用 GitHub 规则时应放在本规则之前。
- [China](../China/README.md) 规则中也有 `office.com`、`outlook.com`、`windowsupdate.com`、`xbox.com`、`windows.net` 等 Microsoft 域名。本规则需要放在 China 规则与 `GEOIP,CN` 之前，Microsoft 的请求才会统一走本规则的策略，避免一部分直连、一部分走代理造成真实 IP 暴露与出口 IP 不一致。Windows 更新、Xbox 下载等大流量请求也会走本规则的策略，代理流量有限时请留意。
- 本规则收录了 `azurewebsites.net`、`cloudapp.net`、`azureedge.net`、`blob.core.windows.net` 所在的 `windows.net` 等 Azure 云服务域名，其它公司托管在 Azure 上的网站也会匹配本规则。
- 本规则包含 Microsoft Advertising、Clarity 等广告与统计域名，同时使用 [AdBlock](../AdBlock/README.md) 时，AdBlock 放在本规则之前，这部分请求会被拦截。
- 来源中的 `akadns.net`、`edgesuite.net`、`b.akamaiedge.net`、`g.akamaiedge.net` 是 Akamai 全体客户共用的域名，`tenor.com`、`fabric.io`（属于 Google）、`here.com`（HERE 地图）、`helpshift.com`、`optimizely.com`、`localytics.com`、`uservoice.com` 等不属于 Microsoft，本规则均不收录。
- `domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,microsoft`、`DOMAIN-KEYWORD,1drv`、`DOMAIN-KEYWORD,onedrive`、`DOMAIN-KEYWORD,skydrive`。来源中没有 IP 段，Stash 版本只有 `Microsoft_Domain` 一个规则集。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,onedrive,Microsoft`。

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

### 📄 Microsoft_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Microsoft/Microsoft_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Microsoft/Microsoft_Domain.yaml
```

</details>

### 📄 Microsoft_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Microsoft/Microsoft_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Microsoft/Microsoft_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Microsoft/Microsoft_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/microsoft.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/microsoft.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Microsoft.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Microsoft/Microsoft.list> |  |
