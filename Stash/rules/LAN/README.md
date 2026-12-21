# LAN

> 本地与局域网地址的分流规则，覆盖局域网专用域名后缀、常见路由器管理域名、指向本机的回环服务域名、内网直连服务、私有地址的反向解析域名，以及 IANA 登记的私有与保留 IPv4 / IPv6 段。由 Loyalsoldier、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，IP 段以 IANA 特殊用途地址登记表中不可全局路由的地址为准。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | LAN |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [LAN_Domain.yaml](./LAN_Domain.yaml)<br>[LAN_IP.yaml](./LAN_IP.yaml)<br>[LAN_Domain.list](./LAN_Domain.list)<br>[LAN_IP.list](./LAN_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 11 |
| DOMAIN-SUFFIX | 126 |
| IP-CIDR | 14 |
| IP-CIDR6 | 10 |
| TOTAL | 161 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 特殊用途域名 | 11 | `.lan`、`.local`、`.localhost`、`.internal`、`home.arpa` 等局域网与 RFC 保留的域名后缀 |
| 路由器管理 | 21 | 华硕、TP-Link、小米、网件、腾达、中兴等路由器的管理页面域名 |
| 本地回环服务 | 6 | QQ、微信、AdGuard、卡巴斯基等解析到本机 127.0.0.1 的本地服务域名 |
| 内网直连服务 | 2 | Plex 媒体服务器直连域名、Tailscale MagicDNS 域名 |
| 反向解析 | 97 | 私有与保留地址的 in-addr.arpa / ip6.arpa 反向解析域名 |
| IPv4 | 14 | 私有网络、回环、链路本地、运营商级 NAT、文档示例、基准测试、组播与保留地址 |
| IPv6 | 10 | 回环与未指定地址、唯一本地地址、链路本地、组播、文档示例与丢弃前缀 |

## Stash

### 文件区别

- `LAN_Domain.yaml` / `LAN_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `LAN_IP.yaml` / `LAN_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  lan-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_Domain.yaml
    path: ./rules/LAN_Domain.yaml
    interval: 86400

  lan-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_IP.yaml
    path: ./rules/LAN_IP.yaml
    interval: 86400

rules:
  - RULE-SET, lan-domain, DIRECT
  - RULE-SET, lan-ip, DIRECT, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  lan-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_Domain.list
    path: ./rules/LAN_Domain.list
    interval: 86400

  lan-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_IP.list
    path: ./rules/LAN_IP.list
    interval: 86400

rules:
  - RULE-SET, lan-domain, DIRECT
  - RULE-SET, lan-ip, DIRECT, no-resolve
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
> - 本规则放在所有分流规则的最前面，其后依次是 [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md)、[AI](../AI/README.md)，再接其它分流规则。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `lan-domain` 建议放在 `lan-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 本规则用于让局域网、本机回环与保留地址的请求直连，策略固定为 `DIRECT`，请放在其它分流规则之前。
- 部分规则仓库把 `192.31.196.0/24`、`192.52.193.0/24`（AS112、AMT）、`2620:4f:8000::/48`、NAT64 前缀 `64:ff9b::/96` 与整个 `2001::/23` 也写进局域网规则。前几段在 IANA 登记表中可全局路由，NAT64 前缀承载的是转换后的公网 IPv4 流量，`2001::/23` 中也有可全局路由的子段，本规则都不收录，只收其中的 `2001:2::/48`。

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

### 📄 LAN_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_Domain.yaml
```

</details>

### 📄 LAN_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_IP.yaml
```

</details>

### 📄 LAN_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_Domain.list
```

</details>

### 📄 LAN_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/LAN/LAN_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/LAN/LAN_IP.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules) | <https://raw.githubusercontent.com/Loyalsoldier/clash-rules/release/lancidr.txt> | 仅参考，未采集 |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | <https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/private.txt> | 仅参考，未采集 |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/private.list> | 仅参考，未采集 |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Special/Local-LAN.list> | 仅参考，未采集 |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/LocalAreaNetwork.list> | 仅参考，未采集 |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Lan/Lan.list> | 仅参考，未采集 |
| IANA 特殊用途地址登记表 | <https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml><br><https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml> | 用于核对 IP 段，未采集 |
