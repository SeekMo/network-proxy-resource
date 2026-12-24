# PayPal

> PayPal 旗下服务的分流规则，覆盖 paypal.com 主站与各地区站点、静态资源 paypalobjects.com、Braintree、Venmo、Xoom、PayPal Credit（原 Bill Me Later）、面向中国大陆的贝宝与安付通，以及 PayPal 注册的大量品牌保护与拼写变体域名。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重，中文域名统一转成 Punycode。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | PayPal |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [PayPal_Domain.yaml](./PayPal_Domain.yaml)<br>[PayPal_Domain.list](./PayPal_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 246 |
| TOTAL | 246 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 第三方托管 | 1 | Venmo 在 AWS S3 上的专属存储域名 |
| 中国大陆业务 | 14 | PayPal 面向中国大陆的 .cn 域名、贝宝（beibao）与安付通（anfutong） |
| 核心与官网 | 15 | paypal.com、paypal.me、paypalobjects.com 静态资源、pypl.com、状态页、社区与各地区站点 |
| Braintree | 11 | Braintree 支付网关与商户服务（含拼写变体） |
| Venmo | 5 | Venmo 移动支付 |
| Xoom | 8 | Xoom 跨境汇款 |
| PayPal Credit | 15 | PayPal Credit（原 Bill Me Later）、LoanBuilder、Swift Financial 等信贷业务 |
| 收购与开发者 | 10 | Simility、Paydiant、card.io 等收购业务，Kraken.js 等开源项目与开发者工具，PayPal Giving Fund |
| 品牌保护与拼写变体 | 167 | PayPal 防御性注册的品牌域名、拼写错误与仿冒形式域名 |

## Stash

### 文件区别

- `PayPal_Domain.yaml` / `PayPal_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  paypal-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/PayPal/PayPal_Domain.yaml
    path: ./rules/PayPal_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, paypal-domain, PayPal
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  paypal-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/PayPal/PayPal_Domain.list
    path: ./rules/PayPal_Domain.list
    interval: 86400

rules:
  - RULE-SET, paypal-domain, PayPal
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
> - 本规则放在 [FinanceCN](../FinanceCN/README.md) 规则之前。
> - 本规则放在 [Global](../Global/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `PayPal` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则的大部分条目也包含在 [Global](../Global/README.md) 中，希望 PayPal 走单独线路时，本规则需要放在 Global 规则之前。
- PayPal 对登录地与 IP 变化较敏感，建议固定使用同一地区、同一出口的节点，避免频繁切换造成账号风控。本规则也包含面向中国大陆的贝宝、安付通等域名，与其它条目一样走本规则的策略。
- 关键词 `paypal` 会匹配所有域名中包含 paypal 的请求，范围比域名列表更大，也包括仿冒 PayPal 的钓鱼域名，走代理时这部分请求同样会被带上。
- `domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,paypal`。来源中没有 IP 段，Stash 版本只有 `PayPal_Domain` 一个规则集。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,paypal,PayPal`。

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

### 📄 PayPal_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/PayPal/PayPal_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/PayPal/PayPal_Domain.yaml
```

</details>

### 📄 PayPal_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/PayPal/PayPal_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/PayPal/PayPal_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/PayPal/PayPal_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/paypal.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/paypal.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/PayPal.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/PayPal/PayPal.list> |  |
