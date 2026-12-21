# Apple

> Apple 的 AI 服务分流规则：Apple Intelligence、Siri 与 ChatGPT 扩展所需的中继与验证域名。从 AI 规则中按分组拆分。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Apple |
| 上级规则 | [AI](../README.md) |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Apple.list](./Apple.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 6 |
| HOST-SUFFIX | 1 |
| HOST-WILDCARD | 3 |
| TOTAL | 10 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| Apple（Apple Intelligence） | 10 | Apple Intelligence、Siri 与 ChatGPT 扩展所需的中继与验证域名 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/Apple/Apple.list, tag = Apple, img-url = {ICON-URL}, force-policy = Apple, update-interval = 604800, opt-parser = false, enabled = true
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

> [!TIP]
> 使用本规则时，建议配合 [Common](../Common/README.md) 通用规则一起引用：放在本规则之后，策略与本规则相同。同时使用多家厂商规则时，[Common](../Common/README.md) 只需引用一次。

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在 [LAN](../../LAN/README.md)、[AdBlock](../../AdBlock/README.md)、[BlockHttpDNS](../../BlockHttpDNS/README.md) 之后，其它所有分流规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `Apple`，引用时请务必通过 `force-policy` 指定实际策略组。
- 本规则含 `*mask*.icloud.com`、`*mask*.apple-dns.net`（iCloud 专用代理）与 `*siri*.apple.com` 等通配规则，命中后 iCloud 专用代理与 Siri 流量也会走 Apple 策略组。不使用 Apple Intelligence 的 ChatGPT 扩展时，可不在意这几条。
- 本规则不含 AI 规则中的「通用依赖」分组（Stripe 支付、Intercom 客服、Arkose / hCaptcha / Persona 验证、Datadog / Sentry 监控等多家共用的第三方服务），这部分单独拆为 [Common](../Common/README.md)。Common 与本规则走不同线路时，登录验证、支付等请求的出口 IP 不一致，可能触发风控，详见 Common 的注意事项。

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

### 📄 Apple.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/Apple/Apple.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Apple/Apple.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Apple/Apple.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Apple/Apple.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Apple/Apple.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/Apple/Apple.list
```

</details>

## 数据来源

本规则由 `01_basic-files/build-rules/build_rules_ai_split.py` 从 [AI](../README.md) 规则中按分组拆分生成，不单独维护。数据来源见 AI 规则的「数据来源」。
