# Global

> 境外常用网站与服务的代理规则，作为分流策略中的兜底补充。同步 blackmatrix7 的 Global 规则，去掉被上级后缀覆盖的子域名。MetaCubeX、LM-Firefly、Loyalsoldier、ACL4SSR 的同类规则仅列为参考来源，未合并。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Global |
| 最后更新时间 | `2026-12-17` |
| 规则文件 | [Global_Domain.list](./Global_Domain.list)<br>[Global_IP.list](./Global_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 129 |
| HOST-SUFFIX | 29397 |
| HOST-KEYWORD | 36 |
| IP-CIDR | 115 |
| IP6-CIDR | 4 |
| TOTAL | 29681 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 域名 | 29526 | 境外常用网站与服务的域名 |
| 关键词 | 36 | Google、YouTube、Facebook、Telegram 等境外服务的域名关键词 |
| IPv4 | 115 | Telegram、Facebook、Google、LINE 等境外服务的 IPv4 段 |
| IPv6 | 4 | Telegram 等境外服务的 IPv6 段 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Global/Global_Domain.list, tag = 国际代理域名, img-url = {ICON-URL}, force-policy = PROXY, update-interval = 604800, opt-parser = false, enabled = true
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Global/Global_IP.list, tag = 国际代理IP, img-url = {ICON-URL}, force-policy = PROXY, update-interval = 604800, opt-parser = false, enabled = true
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

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在其它分流规则之后、`GEOIP,CN` 与 `FINAL` 之前。

- QuantumultX 远程分流规则要求每行带策略名，各规则文件统一使用 `Global`，引用时请务必通过 `force-policy` 指定实际策略组。
- `Global_Domain.list` 为域名规则，`Global_IP.list` 为 IP 规则，可按需引用。同时引用时域名规则放在 IP 规则之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- 本规则是境外常用服务的兜底合集。实际配置中通常直接用 `FINAL,<兜底策略组>`（如「兜底线路」）兜底，本规则主要作为分流策略中的补充展示。如需引用，放在其它分流规则之后、`GEOIP,CN` 与 `FINAL` 之前。
- 本规则与 China 规则有少量重叠（如腾讯云海外节点、hao123 海外站、部分 Google 地址段），同时引用时以排在前面的规则为准。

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

### 📄 Global_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Global/Global_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Global/Global_Domain.list
```

</details>

### 📄 Global_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Global/Global_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Global/Global_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Global/Global_IP.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo-lite/geosite/proxy.list> | 仅参考，未采集 |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/proxy.list> | 仅参考，未采集 |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY.list> | 仅参考，未采集 |
| [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules) | <https://raw.githubusercontent.com/Loyalsoldier/clash-rules/release/proxy.txt> | 仅参考，未采集 |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ProxyGFWlist.list> | 仅参考，未采集 |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Global/Global_Domain.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Global/Global.list> |  |
