# AdBlock

> 广告、追踪与统计服务的拦截规则，覆盖国内外广告联盟、App 内广告与统计 SDK、运营商广告等。同步 ACL4SSR 的 BanAD 与 LM-Firefly 的 Adblock 规则，合并去重并去掉被上级后缀覆盖的子域名，另去掉会误拦正常服务的关键词（如 `admobile`、`adsystem`）与整站主域（如 `lufax.com`、`gvt2.com`）。Loyalsoldier 的 reject 规则仅列为参考来源，未合并。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | AdBlock |
| 最后更新时间 | `2026-12-17` |
| 规则文件 | [AdBlock_Domain.yaml](./AdBlock_Domain.yaml)<br>[AdBlock_IP.yaml](./AdBlock_IP.yaml)<br>[AdBlock_Domain.list](./AdBlock_Domain.list)<br>[AdBlock_IP.list](./AdBlock_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 95 |
| DOMAIN-SUFFIX | 53314 |
| IP-CIDR | 23 |
| TOTAL | 53432 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 广告与追踪域名 | 53409 | 国内外广告联盟、App 内广告与统计 SDK、运营商广告、恶意推广站点等域名 |
| 广告 IP | 23 | App 内广告直接以 IP 发起请求时使用的 IP 段 |

## Stash

### 文件区别

- `AdBlock_Domain.yaml` / `AdBlock_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `AdBlock_IP.yaml` / `AdBlock_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  adblock-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_Domain.yaml
    path: ./rules/AdBlock_Domain.yaml
    interval: 86400

  adblock-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_IP.yaml
    path: ./rules/AdBlock_IP.yaml
    interval: 86400

rules:
  - RULE-SET, adblock-domain, REJECT
  - RULE-SET, adblock-ip, REJECT, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  adblock-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_Domain.list
    path: ./rules/AdBlock_Domain.list
    interval: 86400

  adblock-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_IP.list
    path: ./rules/AdBlock_IP.list
    interval: 86400

rules:
  - RULE-SET, adblock-domain, REJECT
  - RULE-SET, adblock-ip, REJECT, no-resolve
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
> - 本规则放在 [LAN](../LAN/README.md) 之后、其它所有分流规则（包括 [BlockHttpDNS](../BlockHttpDNS/README.md)、[AI](../AI/README.md)）之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `adblock-domain` 建议放在 `adblock-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `REJECT` 为示例名称，按实际配置替换为你自己的策略组。
- 本规则用于拦截广告、追踪与统计请求，应放在 LAN 之后、其它所有分流规则之前，先于直连、代理规则匹配。
- Stash 的 `domain` 规则集无法表达 `DOMAIN-KEYWORD`，「广告关键词」分组只出现在其它三个客户端。
- 规则合并自 ACL4SSR 与 LM-Firefly，条目较多，个别 App 或网页功能可能被误拦。遇到异常时可暂时停用本规则排查，或在其前面加一条放行规则。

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

### 📄 AdBlock_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_Domain.yaml
```

</details>

### 📄 AdBlock_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_IP.yaml
```

</details>

### 📄 AdBlock_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_Domain.list
```

</details>

### 📄 AdBlock_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AdBlock/AdBlock_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AdBlock/AdBlock_IP.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/BanAD.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Adblock/Adblock.list> |  |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | <https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/reject.txt> | 仅参考，未采集 |
