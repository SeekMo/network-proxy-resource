# TencentGlobal

> 腾讯海外服务的分流规则，覆盖微信海外版（WeChat）、跨境支付与 Midasbuy、WeTV、JOOX、WebNovel、海外游戏发行与工作室、腾讯云国际与海外区域 COS，以及腾讯位于新加坡、香港的 IP。由 Tencent 规则的来源拆分而来，可与 Tencent 规则配合，海外服务走代理、大陆服务走直连。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | TencentGlobal |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [TencentGlobal.list](./TencentGlobal.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST-SUFFIX | 109 |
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

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/TencentGlobal/TencentGlobal.list, tag = TencentGlobal, img-url = {ICON-URL}, force-policy = TencentGlobal, update-interval = 604800, opt-parser = false, enabled = true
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
> - [AdBlock](../AdBlock/README.md) 规则放在本规则之前。
> - 本规则放在 [Tencent](../Tencent/README.md)、[China](../China/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `TencentGlobal`，引用时请务必通过 `force-policy` 指定实际策略组。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，TencentGlobal 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。
- 本规则由 [Tencent](../Tencent/README.md) 规则拆分而来，只收录腾讯的海外服务与海外 IP，可单独走代理。其余中国大陆服务留在 Tencent，可走直连。
- 本规则中的 `wetv.qq.com`、`ap-hongkong.myqcloud.com` 等子域名位于 Tencent 规则的 `qq.com`、`myqcloud.com` 之下，本规则需要放在 Tencent 规则之前，否则这些请求会先匹配 Tencent。
- 本规则与 [China](../China/README.md) 重叠 43 条域名（如 `myqcloud.com` 下的海外区域），9 个 IP 也都在 China 的 IPv4 段内，本规则需要放在 China 规则与 `GEOIP,CN` 之前。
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

### 📄 TencentGlobal.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/TencentGlobal/TencentGlobal.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TencentGlobal/TencentGlobal.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TencentGlobal/TencentGlobal.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TencentGlobal/TencentGlobal.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/TencentGlobal/TencentGlobal.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/TencentGlobal/TencentGlobal.list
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
