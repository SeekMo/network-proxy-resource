# FinanceCN

> 国内金融直连规则，覆盖 Visa、Mastercard、PayPal（贝宝、安付通）、通济隆等境外支付机构面向中国大陆的站点，以及平安壹钱包、兴业数金、中信证券。同步自 MetaCubeX，并补充来源缺失的 3 个国内支付与证券域名，国内银行与银联由 BankCN 规则提供。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | FinanceCN |
| 最后更新时间 | `2026-12-24` |
| 规则文件 | [FinanceCN_Domain.yaml](./FinanceCN_Domain.yaml)<br>[FinanceCN_Domain.list](./FinanceCN_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 31 |
| TOTAL | 31 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 国内支付与证券 | 3 | 平安壹钱包、兴业数金与中信证券 |
| Visa | 9 | Visa 中国站点与理财教育网站 |
| Mastercard | 5 | Mastercard（万事达卡）中国站点与 Priceless 活动网站 |
| PayPal 中国 | 12 | PayPal 面向中国大陆的 .cn 域名、贝宝（beibao）、安付通（anfutong）与 Xoom |
| 其它 | 2 | 通济隆（Travelex）与 iFAST 的中国站点 |

## Stash

### 文件区别

- `FinanceCN_Domain.yaml` / `FinanceCN_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  financecn-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
    path: ./rules/FinanceCN_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, financecn-domain, DIRECT
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  financecn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/FinanceCN/FinanceCN_Domain.list
    path: ./rules/FinanceCN_Domain.list
    interval: 86400

rules:
  - RULE-SET, financecn-domain, DIRECT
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
> - [PayPal](../PayPal/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 来源中的 28 条都是 `.cn` 域名，已被 [China](../China/README.md) 的 `.cn` 后缀覆盖。补充的 `1qianbao.com`、`cibfintech.com`、`citics.com` 三条只有本规则收录，是按网站证书逐个核实的。
- 「PayPal 中国」分组的 12 条也包含在 [PayPal](../PayPal/README.md) 规则中。PayPal 对出口 IP 变化较敏感，PayPal 规则放在本规则之前时，这部分域名与 PayPal 其它域名走同一条线路，避免一部分直连、一部分走代理。
- 本规则不含国内银行与银联（见 [BankCN](../BankCN/README.md)），也不含支付宝、微信支付与大部分证券公司，这些域名多数已由 [China](../China/README.md)、[Tencent](../Tencent/README.md) 规则覆盖。
- 来源中没有 IP 段与关键词，Stash 版本只有 `FinanceCN_Domain` 一个规则集，条目与其它客户端一致。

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

### 📄 FinanceCN_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/FinanceCN/FinanceCN_Domain.yaml
```

</details>

### 📄 FinanceCN_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/FinanceCN/FinanceCN_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/FinanceCN/FinanceCN_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/FinanceCN/FinanceCN_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-finance%40cn.list> |  |
