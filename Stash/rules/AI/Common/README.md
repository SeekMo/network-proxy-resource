# Common

> 各 AI 平台共用的第三方服务分流规则：Persona / Yoti 身份验证、Arkose / hCaptcha 人机验证、Stripe 支付、Intercom 客服、Datadog / Sentry / Statsig 等监控统计。从 AI 规则的「通用依赖」分组拆分，配合 OpenAI、Anthropic 等细分规则使用。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Common |
| 上级规则 | [AI](../README.md) |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Common_Domain.yaml](./Common_Domain.yaml)<br>[Common_Domain.list](./Common_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 31 |
| TOTAL | 32 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 通用依赖（登录验证/支付/客服/监控） | 32 | 多家 AI 平台共用的第三方服务：Persona / hCaptcha 等身份与人机验证、Stripe 支付、Intercom 客服、Datadog / Sentry / Statsig 等监控统计 |

## Stash

### 文件区别

- `Common_Domain.yaml` / `Common_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  common-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Common/Common_Domain.yaml
    path: ./rules/Common_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, common-domain, Common
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  common-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Common/Common_Domain.list
    path: ./rules/Common_Domain.list
    interval: 86400

rules:
  - RULE-SET, common-domain, Common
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
> - 本规则放在各 AI 厂商细分规则之后、其它分流规则之前，与各厂商规则一起放在 [LAN](../../LAN/README.md)、[AdBlock](../../AdBlock/README.md)、[BlockHttpDNS](../../BlockHttpDNS/README.md) 之后。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `Common` 为示例名称，按实际配置替换为你自己的策略组。
- 本规则是各 AI 厂商共用的第三方服务，单独引用意义不大：按厂商引用细分规则时，放在各厂商规则之后，策略指向主要使用的 AI 策略组（各厂商规则命中后不会再走到这里）。
- 本规则应与最常用的 AI 厂商规则走同一线路。Arkose、hCaptcha、PerimeterX（`px-cloud.net`）、Sift 等风控服务与 Persona、Yoti 身份验证会采集 IP 等信息给账号打风险分，Stripe 也会比对 IP 所在国与卡片、账单国家。本规则与厂商规则的出口 IP 不在同一国家时（如本规则走亚洲节点、OpenAI 走美国节点），可能出现验证反复失败、登录被拦、实名审核不通过或支付被拒。
- 同时使用多家 AI 且各走不同节点时，本规则只能与其中一家一致，建议优先跟需要付费或实名验证的那家。更省心的做法是所有 AI 共用一个策略组，直接引用 AI 集合规则。
- 这些服务也被大量非 AI 网站使用，引用后其它网站的 Stripe 支付、Sentry 监控、hCaptcha 验证等请求也会走同一策略组。只用一家 AI 时，也可以不引用本规则，或改用 AI 集合规则。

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

### 📄 Common_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Common/Common_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Common/Common_Domain.yaml
```

</details>

### 📄 Common_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Common/Common_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/Common/Common_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/Common/Common_Domain.list
```

</details>

## 数据来源

本规则由 `01_basic-files/build-rules/build_rules_ai_split.py` 从 [AI](../README.md) 规则中按分组拆分生成，不单独维护。数据来源见 AI 规则的「数据来源」。
