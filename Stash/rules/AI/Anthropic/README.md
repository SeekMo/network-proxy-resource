# Anthropic

> Anthropic 的 AI 服务分流规则：Claude 网页 / App / API、Claude Code、MCP，及 Anthropic 自有 IP 段。从 AI 规则中按分组拆分。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Anthropic |
| 上级规则 | [AI](../README.md) |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Anthropic_Domain.yaml](./Anthropic_Domain.yaml)<br>[Anthropic_IP.yaml](./Anthropic_IP.yaml)<br>[Anthropic_Domain.list](./Anthropic_Domain.list)<br>[Anthropic_IP.list](./Anthropic_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 18 |
| IP-CIDR | 2 |
| IP-CIDR6 | 1 |
| TOTAL | 25 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| Anthropic（Claude/Claude Code） | 25 | Claude 网页 / App / API、Claude Code、MCP，及 Anthropic 自有 IP 段 |

## Stash

### 文件区别

- `Anthropic_Domain.yaml` / `Anthropic_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Anthropic_IP.yaml` / `Anthropic_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  anthropic-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
    path: ./rules/Anthropic_Domain.yaml
    interval: 86400

  anthropic-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
    path: ./rules/Anthropic_IP.yaml
    interval: 86400

rules:
  - RULE-SET, anthropic-domain, Anthropic
  - RULE-SET, anthropic-ip, Anthropic, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  anthropic-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
    path: ./rules/Anthropic_Domain.list
    interval: 86400

  anthropic-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_IP.list
    path: ./rules/Anthropic_IP.list
    interval: 86400

rules:
  - RULE-SET, anthropic-domain, Anthropic
  - RULE-SET, anthropic-ip, Anthropic, no-resolve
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

> [!TIP]
> 使用本规则时，建议配合 [Common](../Common/README.md) 通用规则一起引用：放在本规则之后，策略与本规则相同。同时使用多家厂商规则时，[Common](../Common/README.md) 只需引用一次。

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - 本规则放在 [LAN](../../LAN/README.md)、[AdBlock](../../AdBlock/README.md)、[BlockHttpDNS](../../BlockHttpDNS/README.md) 之后，其它所有分流规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `anthropic-domain` 建议放在 `anthropic-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Anthropic` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- `domain` 类型规则集不支持关键字与通配，因此 Stash 版本不含其它客户端中的 1 条 `DOMAIN-KEYWORD`（`anthropic`）。如需要，可在配置的 `rules` 中单独添加，例如 `- DOMAIN-KEYWORD, anthropic, Anthropic`。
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

### 📄 Anthropic_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_Domain.yaml
```

</details>

### 📄 Anthropic_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_IP.yaml
```

</details>

### 📄 Anthropic_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_Domain.list
```

</details>

### 📄 Anthropic_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Anthropic/Anthropic_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Anthropic/Anthropic_IP.list
```

</details>

## 数据来源

本规则由 `01_basic-files/build-rules/build_rules_ai_split.py` 从 [AI](../README.md) 规则中按分组拆分生成，不单独维护。数据来源见 AI 规则的「数据来源」。
