# BankCN

> 国内银行直连规则，覆盖工商银行、中国银行、建设银行、招商银行、中信等全国性银行，部分城商行、农商行与民营银行，外资银行的中国站点，以及银联、银联商务等支付清算机构。同步自 MetaCubeX，并补充来源缺失的 9 家银行域名。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BankCN |
| 最后更新时间 | `2026-12-24` |
| 规则文件 | [BankCN.yaml](./BankCN.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 149 |
| TOTAL | 149 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 工商银行 | 13 | 工商银行、工银瑞信基金与工银标准银行等子公司 |
| 中国银行 | 19 | 中国银行、中银国际、中银基金、中银航空租赁与中银富登等子公司 |
| 建设银行 | 14 | 建设银行、建信基金、建信期货、建信信托与建信人寿等子公司 |
| 招商银行 | 19 | 招商银行、掌上生活静态资源、招商基金、招商信诺与招银金融租赁 |
| 中信集团 | 15 | 中信银行、中信建投证券与期货、中信里昂、华夏基金等中信系机构，以及 .citic、.中信 顶级域名 |
| 其它全国性银行 | 12 | 农业银行、交通银行、邮储银行、浦发银行、光大银行、华夏银行、民生银行、广发银行、兴业银行、浙商银行等 |
| 城商行与农商行 | 15 | 北京银行、上海银行、南京银行、成都银行、青岛银行、重庆银行，以及北京、上海、广州、成都、重庆的农商银行等 |
| 民营与互联网银行 | 23 | 微众银行、网商银行、百信银行、新网银行、苏宁银行等 |
| 外资银行 | 4 | 汇丰、花旗的中国大陆站点 |
| 银联与支付清算 | 14 | 中国银联、银联国际、银联商务与 ChinaPay |
| 其它 | 1 | 未归类的银行域名 |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: BankCN
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BankCN/BankCN.yaml
      policy: DIRECT
      update_interval: 86400
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `name` | 规则名称，用于日志与调试，可省略 |
| `match` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `policy` | 策略，本规则固定为 `DIRECT` |
| `update_interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [AdBlock](../AdBlock/README.md) 规则放在本规则之前。
> - 本规则放在 [Global](../Global/README.md)、[China](../China/README.md) 规则之前。

- 本规则用于让国内银行 App 与网银直连，使用真实的国内 IP 访问，避免因境外或异地 IP 触发风控。它不能隐藏正在使用 VPN 的状态，部分银行 App 仍可能提示检测到代理。
- 本规则有 53 条 `.cn` 域名已被 [China](../China/README.md) 的 `.cn` 后缀覆盖，其余 96 条（如 `cmbchina.com`、`abchina.com`、`unionpay.com`、`czbank.com`）只有本规则收录，China 规则不再重复收录，使用 China 规则时必须同时引用本规则。
- [AdBlock](../AdBlock/README.md) 中有 `log.cmbchina.com`、`ccclub.cmbchina.com` 两个招商银行子域名，AdBlock 放在本规则之前时这部分请求会被拦截。[Global](../Global/README.md) 中有 `ru.ccb.com`（建设银行俄罗斯站点），本规则在前时该站点直连。
- 来源也收录了部分境外子公司的域名，如中信里昂 `clsa.com`、工银标准银行 `icbcstandard.com`、中银航空租赁 `bocaviation.com`，同样按直连处理。
- `aibank.com`、`bankofshanghai.com`、`bjrcb.com`、`cqcbank.com`、`cqrcb.com`、`czbank.com`、`grcbank.com`、`qdccb.com`、`srcb.com` 来源中没有，是按网站证书或官网逐个核实后补充的。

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

### 📄 BankCN.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BankCN/BankCN.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BankCN/BankCN.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BankCN/BankCN.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BankCN/BankCN.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/BankCN/BankCN.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/BankCN/BankCN.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-bank-cn.list> |  |
