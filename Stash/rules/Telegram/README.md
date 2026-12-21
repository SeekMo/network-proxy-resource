# Telegram

> Telegram 相关服务的分流规则，覆盖 Telegram 官方域名、短链、Telegraph、CDN 与文件下载、Fragment 与 TON，以及常见第三方客户端接口，并收录 Telegram 官方公布的 IP 段与其自有 ASN。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7、Moli-X、iab0x00、jnlaoshu、Semporia 的规则合并去重，IP 段以 Telegram 官方 cidr.txt 与 RIPE 公告数据为准。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Telegram |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Telegram_Domain.yaml](./Telegram_Domain.yaml)<br>[Telegram_IP.yaml](./Telegram_IP.yaml)<br>[Telegram_Domain.list](./Telegram_Domain.list)<br>[Telegram_IP.list](./Telegram_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 30 |
| IP-CIDR | 11 |
| IP-CIDR6 | 5 |
| TOTAL | 46 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与生态 | 16 | telegram.org、t.me、桌面版下载、开发者平台、竞赛与评论插件、广告平台等官方域名 |
| Telegraph | 3 | Telegraph 文章发布平台及其短域名 |
| CDN与文件 | 3 | Telegram 专用 CDN 与用户内容域名 |
| Fragment与TON | 4 | Fragment 用户名与号码交易平台、TON 区块链及钱包接口、Telegram 内置钱包 Wallet |
| 第三方客户端 | 4 | iMe、Swiftgram、Turrit、Nicegram 等第三方客户端 |
| IP段 | 16 | Telegram 官方公布的 IPv4 / IPv6 段，以及注册在 Telegram 名下的 95.161.64.0/20、109.239.140.0/24 |

## Stash

### 文件区别

- `Telegram_Domain.yaml` / `Telegram_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Telegram_IP.yaml` / `Telegram_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  telegram-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_Domain.yaml
    path: ./rules/Telegram_Domain.yaml
    interval: 86400

  telegram-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_IP.yaml
    path: ./rules/Telegram_IP.yaml
    interval: 86400

rules:
  - RULE-SET, telegram-domain, Telegram
  - RULE-SET, telegram-ip, Telegram, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  telegram-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_Domain.list
    path: ./rules/Telegram_Domain.list
    interval: 86400

  telegram-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_IP.list
    path: ./rules/Telegram_IP.list
    interval: 86400

rules:
  - RULE-SET, telegram-domain, Telegram
  - RULE-SET, telegram-ip, Telegram, no-resolve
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

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `telegram-domain` 建议放在 `telegram-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Telegram` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- `domain` / `ipcidr` 类型规则集不支持关键字与 ASN 匹配，因此 Stash 版本不含其它客户端中的 `DOMAIN-KEYWORD,nicegram` 与 5 条 `IP-ASN`（Nicegram 官网与接口已由 `nicegram.app` 覆盖）。Telegram 的 IP 段已完整收录在 `Telegram_IP` 中。如需要，可在配置的 `rules` 中单独添加 `- DOMAIN-KEYWORD, nicegram, Telegram`。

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

### 📄 Telegram_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_Domain.yaml
```

</details>

### 📄 Telegram_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_IP.yaml
```

</details>

### 📄 Telegram_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_Domain.list
```

</details>

### 📄 Telegram_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Telegram/Telegram_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Telegram/Telegram_IP.list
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
