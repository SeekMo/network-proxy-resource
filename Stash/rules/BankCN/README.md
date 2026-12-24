# BankCN

> 国内银行直连规则，覆盖工商银行、中国银行、建设银行、招商银行、中信等全国性银行，部分城商行、农商行与民营银行，外资银行的中国站点，以及银联、银联商务等支付清算机构。同步自 MetaCubeX，并补充来源缺失的 9 家银行域名。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | BankCN |
| 最后更新时间 | `2026-12-24` |
| 规则文件 | [BankCN_Domain.yaml](./BankCN_Domain.yaml)<br>[BankCN_Domain.list](./BankCN_Domain.list) |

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

## Stash

### 文件区别

- `BankCN_Domain.yaml` / `BankCN_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  bankcn-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BankCN/BankCN_Domain.yaml
    path: ./rules/BankCN_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, bankcn-domain, DIRECT
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  bankcn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BankCN/BankCN_Domain.list
    path: ./rules/BankCN_Domain.list
    interval: 86400

rules:
  - RULE-SET, bankcn-domain, DIRECT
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
> - [AdBlock](../AdBlock/README.md) 规则放在本规则之前。
> - 本规则放在 [Global](../Global/README.md)、[China](../China/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 本规则用于让国内银行 App 与网银直连，使用真实的国内 IP 访问，避免因境外或异地 IP 触发风控。它不能隐藏正在使用 VPN 的状态，部分银行 App 仍可能提示检测到代理。
- 本规则有 53 条 `.cn` 域名已被 [China](../China/README.md) 的 `.cn` 后缀覆盖，其余 96 条（如 `cmbchina.com`、`abchina.com`、`unionpay.com`、`czbank.com`）只有本规则收录，China 规则不再重复收录，使用 China 规则时必须同时引用本规则。
- [AdBlock](../AdBlock/README.md) 中有 `log.cmbchina.com`、`ccclub.cmbchina.com` 两个招商银行子域名，AdBlock 放在本规则之前时这部分请求会被拦截。[Global](../Global/README.md) 中有 `ru.ccb.com`（建设银行俄罗斯站点），本规则在前时该站点直连。
- 来源也收录了部分境外子公司的域名，如中信里昂 `clsa.com`、工银标准银行 `icbcstandard.com`、中银航空租赁 `bocaviation.com`，同样按直连处理。
- `aibank.com`、`bankofshanghai.com`、`bjrcb.com`、`cqcbank.com`、`cqrcb.com`、`czbank.com`、`grcbank.com`、`qdccb.com`、`srcb.com` 来源中没有，是按网站证书或官网逐个核实后补充的。
- 来源中没有 IP 段与关键词，Stash 版本只有 `BankCN_Domain` 一个规则集，条目与其它客户端一致。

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

### 📄 BankCN_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BankCN/BankCN_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BankCN/BankCN_Domain.yaml
```

</details>

### 📄 BankCN_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BankCN/BankCN_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/BankCN/BankCN_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/BankCN/BankCN_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-bank-cn.list> |  |
