# China

> 中国大陆直连规则，拆为域名（China_Domain）、IPv4（China_IPv4）、IPv6（China_IPv6）三个文件，可按需引用。域名覆盖国内顶级域名、常见服务关键词与国内常用网站，IP 段为中国大陆 IPv4 / IPv6 地址段。由 ACL4SSR、Loyalsoldier、blackmatrix7 的规则合并去重，IP 段聚合后去除重叠。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | China |
| 最后更新时间 | `2026-12-24` |
| 规则文件 | [China_Domain.yaml](./China_Domain.yaml)<br>[China_IPv4.yaml](./China_IPv4.yaml)<br>[China_IPv6.yaml](./China_IPv6.yaml)<br>[China_Domain.list](./China_Domain.list)<br>[China_IPv4.list](./China_IPv4.list)<br>[China_IPv6.list](./China_IPv6.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 26 |
| DOMAIN-SUFFIX | 3705 |
| IP-CIDR | 7515 |
| IP-CIDR6 | 4324 |
| TOTAL | 15570 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 中国顶级域名 | 4 | `.cn`、`.中国`、`.公司`、`.网络` 国内顶级域名 |
| 国内服务 | 3727 | 国内常用网站与服务的域名，以及在国内有直连节点的境外服务域名 |
| 中国大陆 IPv4 | 7510 | 中国大陆 IPv4 地址段，ACL4SSR（17mon/china_ip_list）、Loyalsoldier、blackmatrix7 合并后聚合 |
| 直连服务 IPv4 | 5 | 腾讯、TeamViewer 等服务需要直连的 IPv4 段，大部分不在中国大陆地址段内，已包含的大陆小段不再重复列出 |
| 中国大陆 IPv6 | 4320 | 中国大陆 IPv6 地址段，ACL4SSR、Loyalsoldier、blackmatrix7 合并后聚合 |
| 直连服务 IPv6 | 4 | TeamViewer 等服务需要直连的 IPv6 段 |

## Stash

### 文件区别

- `China_Domain.yaml` / `China_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `China_IPv4.yaml` / `China_IPv4.list` / `China_IPv6.yaml` / `China_IPv6.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  china-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_Domain.yaml
    path: ./rules/China_Domain.yaml
    interval: 86400

  china-ipv4:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv4.yaml
    path: ./rules/China_IPv4.yaml
    interval: 86400

  china-ipv6:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv6.yaml
    path: ./rules/China_IPv6.yaml
    interval: 86400

rules:
  - RULE-SET, china-domain, DIRECT
  - RULE-SET, china-ipv4, DIRECT, no-resolve
  - RULE-SET, china-ipv6, DIRECT, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  china-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_Domain.list
    path: ./rules/China_Domain.list
    interval: 86400

  china-ipv4:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv4.list
    path: ./rules/China_IPv4.list
    interval: 86400

  china-ipv6:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv6.list
    path: ./rules/China_IPv6.list
    interval: 86400

rules:
  - RULE-SET, china-domain, DIRECT
  - RULE-SET, china-ipv4, DIRECT, no-resolve
  - RULE-SET, china-ipv6, DIRECT, no-resolve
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
> - [BankCN](../BankCN/README.md) 规则放在本规则之前。
> - 本规则放在其它分流规则之后、`GEOIP,CN` 与 `FINAL` 之前。

- 共 3 个规则集，可按需引用，`behavior` 必须与各文件类型一致，不能写成 `classical`。
- 同时引用时 `china-domain` 建议放在 `china-ipv4` / `china-ipv6` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 本规则用于让国内域名与 IP 直连，策略固定为 `DIRECT`。建议放在其它分流规则之后、`FINAL` 之前，避免境外服务被提前直连。
- Stash 的 `domain` 规则集无法表达 `DOMAIN-KEYWORD`，`China_Domain` 中的「关键词」分组只出现在其它三个客户端。
- IP 规则集在 `RULE-SET` 行带 `no-resolve`，因此未命中域名规则的国内域名请求不会再匹配 IP 规则，可在其后加 `GEOIP,CN` 兜底。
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

### 📄 China_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_Domain.yaml
```

</details>

### 📄 China_IPv4.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv4.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv4.yaml
```

</details>

### 📄 China_IPv6.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv6.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv6.yaml
```

</details>

### 📄 China_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_Domain.list
```

</details>

### 📄 China_IPv4.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv4.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv4.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv4.list
```

</details>

### 📄 China_IPv6.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv6.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/China/China_IPv6.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/China/China_IPv6.list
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
