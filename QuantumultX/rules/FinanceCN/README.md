# FinanceCN

> 国内金融直连规则，覆盖 Visa、Mastercard、PayPal（贝宝、安付通）、通济隆等境外支付机构面向中国大陆的站点，以及平安壹钱包、兴业数金、中信证券。同步自 MetaCubeX，并补充来源缺失的 3 个国内支付与证券域名，国内银行与银联由 BankCN 规则提供。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | FinanceCN |
| 最后更新时间 | `2026-12-24` |
| 规则文件 | [FinanceCN.list](./FinanceCN.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST-SUFFIX | 31 |
| TOTAL | 31 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 国内支付与证券 | 3 | 平安壹钱包、兴业数金与中信证券 |
| Visa | 9 | Visa 中国站点与理财教育网站 |
| Mastercard | 5 | Mastercard（万事达卡）中国站点与 Priceless 活动网站 |
| PayPal 中国 | 12 | PayPal 面向中国大陆的 .cn 域名、贝宝（beibao）、安付通（anfutong）与 Xoom |
| 其它 | 2 | 通济隆（Travelex）与 iFAST 的中国站点 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/FinanceCN/FinanceCN.list, tag = FinanceCN, img-url = {ICON-URL}, force-policy = DIRECT, update-interval = 604800, opt-parser = false, enabled = true
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 规则名称 |
| `img-url` | 规则图标链接，`{ICON-URL}` 为占位符，按实际配置替换 |
| `force-policy` | 强制使用的策略，会替换规则文件内每行指定的策略，本规则固定为 `DIRECT` |
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本规则已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [PayPal](../PayPal/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `FinanceCN`，引用时请务必通过 `force-policy` 指定为 `DIRECT`。
- 来源中的 28 条都是 `.cn` 域名，已被 [China](../China/README.md) 的 `.cn` 后缀覆盖。补充的 `1qianbao.com`、`cibfintech.com`、`citics.com` 三条只有本规则收录，是按网站证书逐个核实的。
- 「PayPal 中国」分组的 12 条也包含在 [PayPal](../PayPal/README.md) 规则中。PayPal 对出口 IP 变化较敏感，PayPal 规则放在本规则之前时，这部分域名与 PayPal 其它域名走同一条线路，避免一部分直连、一部分走代理。
- 本规则不含国内银行与银联（见 [BankCN](../BankCN/README.md)），也不含支付宝、微信支付与大部分证券公司，这些域名多数已由 [China](../China/README.md)、[Tencent](../Tencent/README.md) 规则覆盖。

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

### 📄 FinanceCN.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/FinanceCN/FinanceCN.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/FinanceCN/FinanceCN.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/FinanceCN/FinanceCN.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/FinanceCN/FinanceCN.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/FinanceCN/FinanceCN.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/FinanceCN/FinanceCN.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-finance%40cn.list> |  |
