# AdBlock

> 广告、追踪与统计服务的拦截规则，覆盖国内外广告联盟、App 内广告与统计 SDK、运营商广告等。同步 ACL4SSR 的 BanAD 与 LM-Firefly 的 Adblock 规则，合并去重并去掉被上级后缀覆盖的子域名，另去掉会误拦正常服务的关键词（如 `admobile`、`adsystem`）与整站主域（如 `lufax.com`、`gvt2.com`）。Loyalsoldier 的 reject 规则仅列为参考来源，未合并。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | AdBlock |
| 最后更新时间 | `2026-12-17` |
| 规则文件 | [AdBlock.yaml](./AdBlock.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 95 |
| DOMAIN-SUFFIX | 53314 |
| DOMAIN-KEYWORD | 28 |
| IP-CIDR | 23 |
| TOTAL | 53460 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 广告与追踪域名 | 53409 | 国内外广告联盟、App 内广告与统计 SDK、运营商广告、恶意推广站点等域名 |
| 广告关键词 | 28 | `admaster`、`appsflyer`、`omniture` 等广告与统计服务的域名关键词 |
| 广告 IP | 23 | App 内广告直接以 IP 发起请求时使用的 IP 段 |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: 广告拦截
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/AdBlock/AdBlock.yaml
      policy: REJECT
      update_interval: 86400
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `name` | 规则名称，用于日志与调试，可省略 |
| `match` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `policy` | 策略组名称，按实际配置替换 |
| `update_interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在 [LAN](../LAN/README.md) 之后、其它所有分流规则（包括 [BlockHttpDNS](../BlockHttpDNS/README.md)、[AI](../AI/README.md)）之前。

- 策略组 `REJECT` 为示例名称，按实际配置替换为你自己的策略组。
- `AdBlock.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- 本规则用于拦截广告、追踪与统计请求，应放在 LAN 之后、其它所有分流规则之前，先于直连、代理规则匹配。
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

### 📄 AdBlock.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/AdBlock/AdBlock.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AdBlock/AdBlock.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AdBlock/AdBlock.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AdBlock/AdBlock.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AdBlock/AdBlock.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/AdBlock/AdBlock.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/BanAD.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Adblock/Adblock.list> |  |
| [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) | <https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/reject.txt> | 仅参考，未采集 |
