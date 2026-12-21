# Telegram

> Telegram 相关服务的分流规则，覆盖 Telegram 官方域名、短链、Telegraph、CDN 与文件下载、Fragment 与 TON，以及常见第三方客户端接口，并收录 Telegram 官方公布的 IP 段与其自有 ASN。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7、Moli-X、iab0x00、jnlaoshu、Semporia 的规则合并去重，IP 段以 Telegram 官方 cidr.txt 与 RIPE 公告数据为准。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Telegram |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Telegram.list](./Telegram.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST-SUFFIX | 30 |
| HOST-KEYWORD | 1 |
| IP-CIDR | 11 |
| IP6-CIDR | 5 |
| IP-ASN | 5 |
| TOTAL | 52 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与生态 | 16 | telegram.org、t.me、桌面版下载、开发者平台、竞赛与评论插件、广告平台等官方域名 |
| Telegraph | 3 | Telegraph 文章发布平台及其短域名 |
| CDN与文件 | 3 | Telegram 专用 CDN 与用户内容域名 |
| Fragment与TON | 4 | Fragment 用户名与号码交易平台、TON 区块链及钱包接口、Telegram 内置钱包 Wallet |
| 第三方客户端 | 5 | iMe、Swiftgram、Turrit、Nicegram 等第三方客户端 |
| IP段 | 16 | Telegram 官方公布的 IPv4 / IPv6 段，以及注册在 Telegram 名下的 95.161.64.0/20、109.239.140.0/24 |
| 自治系统 | 5 | Telegram Messenger Inc 自有 ASN |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Telegram/Telegram.list, tag = Telegram, img-url = {ICON-URL}, force-policy = Telegram, update-interval = 604800, opt-parser = false, enabled = true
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

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `Telegram`，引用时请务必通过 `force-policy` 指定实际策略组。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，Telegram 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。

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

### 📄 Telegram.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Telegram/Telegram.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Telegram/Telegram.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Telegram/Telegram.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Telegram/Telegram.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Telegram/Telegram.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Telegram/Telegram.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/telegram.list><br><https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/telegram.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/telegram.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Telegram.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Telegram.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Telegram/Telegram.list> |  |
| [Moli-X/Tool](https://github.com/Moli-X/Tool) | <https://raw.githubusercontent.com/Moli-X/Tool/X/Shadowrocket/Rules/Telegram.list> |  |
| [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) | <https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Telegram.txt> |  |
| [jnlaoshu/MySelf](https://github.com/jnlaoshu/MySelf) | <https://raw.githubusercontent.com/jnlaoshu/MySelf/main/Shadowrocket/Rule/Telegram.list> |  |
| [Semporia/Loon](https://github.com/Semporia/Loon) | <https://raw.githubusercontent.com/Semporia/Loon/master/Rule/Telegram.list> |  |
| Telegram 官方 IP 段 | <https://core.telegram.org/resources/cidr.txt> |  |
| RIPEstat | <https://stat.ripe.net/data/as-overview/data.json?resource=AS62041><br><https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS62041> | 用于核对 IP 段，未采集 |
