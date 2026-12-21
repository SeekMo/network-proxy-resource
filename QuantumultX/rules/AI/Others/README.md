# Others

> 主流厂商以外的 AI 服务分流规则：Perplexity、Mistral、Hugging Face、Poe、Cognition（Devin/Windsurf）、JetBrains AI、国产 AI 海外版，以及 Midjourney、OpenRouter、ElevenLabs 等其它 AI 产品与开发工具。从 AI 规则中按分组拆分。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Others |
| 上级规则 | [AI](../README.md) |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [Others.list](./Others.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 2 |
| HOST-SUFFIX | 108 |
| TOTAL | 110 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| Perplexity | 5 | Perplexity 及其图片、文件上传存储 |
| Mistral | 1 | Mistral AI（Le Chat、控制台、API） |
| Hugging Face | 3 | Hugging Face 模型仓库与 Spaces |
| Poe | 2 | Quora 旗下 Poe |
| Cognition（Devin/Windsurf/DeepWiki） | 7 | Devin、Windsurf（原 Codeium）、DeepWiki |
| JetBrains AI | 3 | JetBrains AI Assistant |
| 国产AI海外版（Coze/Trae/Cici/Dola/Qwen/Qoder/Kimi/MiniMax） | 15 | 字节 Coze / Trae / Cici / Dola、阿里 Qwen / Qoder、Kimi、MiniMax 的海外版 |
| 其它AI服务 | 74 | Midjourney、OpenRouter、Manus、Dify、Groq、Cohere、Together AI、ElevenLabs、Ollama、LangChain 等其它 AI 产品与开发工具 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/Others/Others.list, tag = Others, img-url = {ICON-URL}, force-policy = Others, update-interval = 604800, opt-parser = false, enabled = true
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

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `Others`，引用时请务必通过 `force-policy` 指定实际策略组。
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

### 📄 Others.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/Others/Others.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Others/Others.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Others/Others.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Others/Others.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/Others/Others.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/Others/Others.list
```

</details>

## 数据来源

本规则由 `01_basic-files/build-rules/build_rules_ai_split.py` 从 [AI](../README.md) 规则中按分组拆分生成，不单独维护。数据来源见 AI 规则的「数据来源」。
