# TencentGlobal

> 腾讯海外服务的分流规则，覆盖微信海外版（WeChat）、跨境支付与 Midasbuy、WeTV、JOOX、WebNovel、海外游戏发行与工作室、腾讯云国际与海外区域 COS，以及腾讯位于新加坡、香港的 IP。由 Tencent 规则的来源拆分而来，可与 Tencent 规则配合，海外服务走代理、大陆服务走直连。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | TencentGlobal |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [TencentGlobal.yaml](./TencentGlobal.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 109 |
| IP-CIDR | 9 |
| TOTAL | 118 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 微信海外版 | 9 | WeChat 官网、海外客户端与法律文档域名 |
| 跨境支付 | 6 | WeChat Pay 海外与香港、马来西亚站点，跨境支付与 Midasbuy 游戏充值 |
| 视频音乐与网文 | 5 | WeTV、JOOX、WebNovel |
| 游戏 | 8 | Level Infinite、Proxima Beta、Lightspeed、NIKKE 国际服等海外发行与工作室 |
| 腾讯云国际 | 68 | 腾讯云国际站、海外区域 COS 与海外节点 DNS 调度 |
| 海外安全、运营与地区官网 | 13 | 腾讯手机管家、电脑管家海外版、海外运营监控与香港、印尼、日本站点 |
| IP段 | 9 | 腾讯 AS132203 位于新加坡、香港的 IPv4 地址 |

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: TencentGlobal
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/TencentGlobal/TencentGlobal.yaml
      policy: TencentGlobal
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
> - [AdBlock](../AdBlock/README.md) 规则放在本规则之前。
> - 本规则放在 [Tencent](../Tencent/README.md)、[China](../China/README.md) 规则之前。

- 策略组 `TencentGlobal` 为示例名称，按实际配置替换为你自己的策略组。
- `TencentGlobal.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 TencentGlobal 流量被提前直连。
- 本规则由 [Tencent](../Tencent/README.md) 规则拆分而来，只收录腾讯的海外服务与海外 IP，可单独走代理。其余中国大陆服务留在 Tencent，可走直连。
- 本规则中的 `wetv.qq.com`、`ap-hongkong.myqcloud.com` 等子域名位于 Tencent 规则的 `qq.com`、`myqcloud.com` 之下，本规则需要放在 Tencent 规则之前，否则这些请求会先匹配 Tencent。
- 本规则与 [China](../China/README.md) 重叠 43 条域名（如 `myqcloud.com` 下的海外区域），9 个 IP 也都在 China 的 IPv4 段内，本规则需要放在 China 规则与 `geoip: CN` 之前。
- 本规则与 [Global](../Global/README.md) 重叠 37 条（海外区域 COS、`wetv.qq.com`、`nikke-en.com`、`webnovel.com`）与 6 个 IP，两者都走代理时顺序不影响结果。
- [AdBlock](../AdBlock/README.md) 中有 `htrace.wetvinfo.com`、`cndjs-1251973891.coshk.myqcloud.com` 两条本规则域名下的统计与广告子域名，AdBlock 放在本规则之前时会被拦截。
- 海外服务按域名名称与用途判断：微信海外版（WeChat）、跨境支付与 Midasbuy、WeTV、JOOX、WebNovel、Level Infinite 等海外游戏发行、腾讯云国际站与海外节点调度域名、海外地区官网等。国内微信客户端如访问 `wechat.com` 等域名，这部分请求也会走本规则的策略。
- 海外区域 COS 子域名参考 Global 规则中的腾讯海外服务补充。IP 为腾讯 AS132203 位于新加坡、香港的地址（RIPEstat 核对）。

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

### 📄 TencentGlobal.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/TencentGlobal/TencentGlobal.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/TencentGlobal/TencentGlobal.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/TencentGlobal/TencentGlobal.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/TencentGlobal/TencentGlobal.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/TencentGlobal/TencentGlobal.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/TencentGlobal/TencentGlobal.yaml
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/tencent.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Tencent.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/Tencent.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Tencent/Tencent.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Tencent/Tencent_Domain.list> |  |
