# CryptoCurrency

> 加密货币相关服务的分流规则，覆盖 Binance、OKX、Bybit、火币 / HTX、Gate、Coinbase、Kraken 等交易所，MetaMask、Trust Wallet、OneKey 等钱包，DeFi 与 NFT 平台，区块浏览器与行情数据，资讯社区、矿池，以及比特币、以太坊、Solana 等公链与基础设施。由 MetaCubeX、ACL4SSR、blackmatrix7、iab0x00 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | CryptoCurrency |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [CryptoCurrency_Domain.yaml](./CryptoCurrency_Domain.yaml)<br>[CryptoCurrency_Domain.list](./CryptoCurrency_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 9 |
| DOMAIN-SUFFIX | 406 |
| TOTAL | 415 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 第三方托管子域名 | 16 | 加密货币服务托管在 AppsFlyer、Zendesk、CloudFront、GitHub Pages 等第三方平台上的专用子域名，只匹配这些子域名本身 |
| Binance | 43 | Binance 主站、接口、静态资源与各地镜像域名 |
| OKX | 10 | OKX（原 OKEx）、OKLink 浏览器与 X Layer |
| Bybit | 17 | Bybit 主站、接口与 CDN 域名 |
| 火币与 HTX | 18 | 火币 / HTX 与 HECO 链 |
| Gate | 11 | Gate.io 主站、接口与静态资源 |
| 其它交易所 | 98 | Coinbase、Kraken、KuCoin、Bitget、MEXC、BitMart、CoinEx、Pionex、Upbit 等中心化交易所，以及 dYdX、Hyperliquid 等衍生品交易平台、场外兑换、支付与预测市场 |
| 钱包 | 21 | MetaMask、Trust Wallet、Trezor、OneKey、SafePal、imToken、Phantom、TronLink、WalletConnect 等 |
| DeFi与NFT | 46 | Uniswap、PancakeSwap、Aave、Curve、1inch 等 DeFi 协议，OpenSea 等 NFT 平台与 DeFi 数据看板 |
| 区块浏览器与数据 | 62 | Etherscan、BscScan 等区块浏览器，CoinGecko、CoinMarketCap、Glassnode、Dune、DefiLlama 等行情与链上数据 |
| 资讯与社区 | 10 | CoinDesk、The Block、Bitcoin Magazine、Bitcointalk 等 |
| 矿池 | 4 | F2Pool、Poolin 等矿池 |
| 公链与项目 | 52 | Bitcoin、Ethereum、Solana、Arbitrum、Optimism、BNB Chain 等公链官网，以及 Infura、The Graph、IPFS 等基础设施 |
| 其它 | 7 | 未归入以上分组的加密货币相关域名 |

## Stash

### 文件区别

- `CryptoCurrency_Domain.yaml` / `CryptoCurrency_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  cryptocurrency-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
    path: ./rules/CryptoCurrency_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, cryptocurrency-domain, CryptoCurrency
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  cryptocurrency-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
    path: ./rules/CryptoCurrency_Domain.list
    interval: 86400

rules:
  - RULE-SET, cryptocurrency-domain, CryptoCurrency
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
> - 本规则放在 [Global](../Global/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `CryptoCurrency` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 交易所与钱包服务会根据登录与交易时的 IP 做风控，本规则建议固定使用同一个节点，避免频繁切换出口 IP 触发异常登录验证、提现限制或账户冻结。
- 来源中的 `crunchbase.com`（通用投融资数据库）、`tradingview.com`（股票、外汇等通用行情图表）、`wisekey.com` / `wisekey.com.hk` / `wiseid.com`（数字证书与身份认证服务，证书校验会被其它网站共用）并非加密货币专用服务，本规则不收录。
- 本规则的大部分条目也包含在 [Global](../Global/README.md) 中，希望加密货币走单独线路时，本规则需要放在 Global 规则之前。关键词 `okx` 较短，也可能匹配到名称中恰好含有 okx 的其它域名。
- 来源中没有 IP 段，Stash 版本只有 `CryptoCurrency_Domain` 一个规则集。`domain` 类型规则集不支持关键词匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,binance` 等 4 条关键词规则。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD,binance,CryptoCurrency`。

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

### 📄 CryptoCurrency_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml
```

</details>

### 📄 CryptoCurrency_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/CryptoCurrency/CryptoCurrency_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-cryptocurrency.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/crypto.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Crypto.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Cryptocurrency/Cryptocurrency.list> |  |
| [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) | <https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Crypto.txt> |  |
