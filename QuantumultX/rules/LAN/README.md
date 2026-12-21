# LAN

> 本地与局域网地址的分流规则，覆盖局域网专用域名后缀、常见路由器管理域名、指向本机的回环服务域名、内网直连服务、私有地址的反向解析域名，以及 IANA 登记的私有与保留 IPv4 / IPv6 段。由 Loyalsoldier、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，IP 段以 IANA 特殊用途地址登记表中不可全局路由的地址为准。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | LAN |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [LAN.list](./LAN.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 11 |
| HOST-SUFFIX | 126 |
| IP-CIDR | 14 |
| IP6-CIDR | 10 |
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

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/LAN/LAN.list, tag = 本地/私有/局域网络, img-url = {ICON-URL}, force-policy = DIRECT, update-interval = 604800, opt-parser = false, enabled = true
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
> - 本规则放在所有分流规则的最前面，其后依次是 [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md)、[AI](../AI/README.md)，再接其它分流规则。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `LAN`，引用时请务必通过 `force-policy` 指定为 `DIRECT`。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，LAN 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。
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

### 📄 LAN.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/LAN/LAN.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/LAN/LAN.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/LAN/LAN.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/LAN/LAN.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/LAN/LAN.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/LAN/LAN.list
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
