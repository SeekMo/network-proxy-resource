# China

> 中国大陆直连规则，拆为域名（China_Domain）、IPv4（China_IPv4）、IPv6（China_IPv6）三个文件，可按需引用。域名覆盖国内顶级域名、常见服务关键词与国内常用网站，IP 段为中国大陆 IPv4 / IPv6 地址段。由 ACL4SSR、Loyalsoldier、blackmatrix7 的规则合并去重，IP 段聚合后去除重叠。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | China |
| 最后更新时间 | `2026-12-24` |
| 规则文件 | [China_Domain.list](./China_Domain.list)<br>[China_IPv4.list](./China_IPv4.list)<br>[China_IPv6.list](./China_IPv6.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 26 |
| HOST-SUFFIX | 3705 |
| HOST-KEYWORD | 19 |
| IP-CIDR | 7515 |
| IP6-CIDR | 4324 |
| TOTAL | 15589 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 中国顶级域名 | 4 | `.cn`、`.中国`、`.公司`、`.网络` 国内顶级域名 |
| 关键词 | 19 | 阿里、百度、京东、哔哩哔哩、小米等国内服务的域名关键词 |
| 国内服务 | 3727 | 国内常用网站与服务的域名，以及在国内有直连节点的境外服务域名 |
| 中国大陆 IPv4 | 7510 | 中国大陆 IPv4 地址段，ACL4SSR（17mon/china_ip_list）、Loyalsoldier、blackmatrix7 合并后聚合 |
| 直连服务 IPv4 | 5 | 腾讯、TeamViewer 等服务需要直连的 IPv4 段，大部分不在中国大陆地址段内，已包含的大陆小段不再重复列出 |
| 中国大陆 IPv6 | 4320 | 中国大陆 IPv6 地址段，ACL4SSR、Loyalsoldier、blackmatrix7 合并后聚合 |
| 直连服务 IPv6 | 4 | TeamViewer 等服务需要直连的 IPv6 段 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_Domain.list, tag = 国内直连域名, img-url = {ICON-URL}, force-policy = DIRECT, update-interval = 604800, opt-parser = false, enabled = true
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_IPv4.list, tag = 国内直连IPv4, img-url = {ICON-URL}, force-policy = DIRECT, update-interval = 604800, opt-parser = false, enabled = true
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_IPv6.list, tag = 国内直连IPv6, img-url = {ICON-URL}, force-policy = DIRECT, update-interval = 604800, opt-parser = false, enabled = true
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
> - [BankCN](../BankCN/README.md) 规则放在本规则之前。
> - 本规则放在其它分流规则之后、`GEOIP,CN` 与 `FINAL` 之前。

- QuantumultX 远程分流规则要求每行带策略名，各规则文件统一使用 `China`，引用时请务必通过 `force-policy` 指定为 `DIRECT`。
- `China_Domain.list` 为域名规则，`China_IPv4.list` / `China_IPv6.list` 为 IP 规则，可按需引用。同时引用时域名规则放在 IP 规则之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- 本规则用于让国内域名与 IP 直连，策略固定为 `DIRECT`。建议放在其它分流规则之后、`FINAL` 之前，避免境外服务被提前直连。
- QuantumultX 的 IP 规则不带 `no-resolve`，未命中域名规则的请求会解析出真实 IP，再匹配 `China_IPv4` / `China_IPv6`。
- 国内银行、银联等 76 条域名（如 `cmbchina.com`、`abchina.com`、`unionpay.com`）已移到 [BankCN](../BankCN/README.md) 规则，本规则不再收录，`.cn` 结尾的银行域名仍由 `.cn` 后缀覆盖。只引用本规则而不引用 BankCN 时，这些银行域名会落到后面的规则，可能走代理。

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

### 📄 China_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_Domain.list
```

</details>

### 📄 China_IPv4.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_IPv4.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv4.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv4.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv4.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv4.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_IPv4.list
```

</details>

### 📄 China_IPv6.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_IPv6.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv6.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv6.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv6.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/China/China_IPv6.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/China/China_IPv6.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

本规则主要采集 ACL4SSR、Loyalsoldier、blackmatrix7 的国内域名与 IP 段，另合并 MetaCubeX geoip 的大陆 IP 段。MetaCubeX geosite cn 与 QuixoticHeart cn.list 各有约 10 万个域名，合并后规则体积会增加数十倍。QuixoticHeart cncidr.list 多出的 IP 段多为按地理库归到国内的海外机房地址与个人 IPv6 隧道。这三份只作参考，不参与合并。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/cn.list><br><https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/cn.list> | geosite 仅参考，未采集 |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/cn.list><br><https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/cncidr.list> | 仅参考，未采集 |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaDomain.list><br><https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaIp.list><br><https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaIpV6.list> |  |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | <https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/cncidr.txt> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/China/China.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/China/China_Domain.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/ChinaIPs/ChinaIPs.list> |  |
