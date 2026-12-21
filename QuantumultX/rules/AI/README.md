# AI

> 整合各 AI 平台的分流规则：OpenAI、Anthropic、Google、xAI、Meta、Microsoft、Apple Intelligence、Perplexity、Mistral 等厂商的专用域名与自有 IP 段，以及它们共用的登录验证、支付、客服、监控服务。由原 OpenAI、Claude 两条规则与 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7、ddgksf2013、iab0x00、fmz200 的 AI 规则合并去重。只收录 AI 专用的子域名，不收录 googleapis.com、facebook.com、cloudflare.com 这类整站共用的域名。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | AI |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [AI.list](./AI.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 60 |
| HOST-SUFFIX | 242 |
| HOST-WILDCARD | 4 |
| HOST-KEYWORD | 2 |
| IP-CIDR | 2 |
| IP6-CIDR | 1 |
| TOTAL | 311 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| OpenAI（ChatGPT/Sora/Codex） | 30 | ChatGPT、Sora、OpenAI API，含 Azure / imgix 上的专用存储、LiveKit 实时语音、Arkose 专用验证 |
| Anthropic（Claude/Claude Code） | 26 | Claude 网页 / App / API、Claude Code、MCP，及 Anthropic 自有 IP 段 |
| Google（Gemini/AI Studio/Antigravity/NotebookLM/DeepMind/Jules/Labs） | 59 | Gemini、AI Studio、Antigravity、NotebookLM、DeepMind、Jules、Labs / Flow / Opal / Stitch 等专用域名与 API |
| xAI（Grok/Cursor） | 12 | Grok、x.ai、Grokipedia，以及 Cursor |
| Meta（Meta AI/Muse/Llama） | 18 | Meta AI、Muse、Llama 及其实时语音、图片生成接口 |
| Microsoft（Copilot/GitHub Copilot） | 14 | Microsoft Copilot、Edge 侧边栏 Copilot、GitHub Copilot、Azure AI Foundry |
| Apple（Apple Intelligence） | 10 | Apple Intelligence、Siri 与 ChatGPT 扩展所需的中继与验证域名 |
| Perplexity | 5 | Perplexity 及其图片、文件上传存储 |
| Mistral | 1 | Mistral AI（Le Chat、控制台、API） |
| Hugging Face | 3 | Hugging Face 模型仓库与 Spaces |
| Poe | 2 | Quora 旗下 Poe |
| Cognition（Devin/Windsurf/DeepWiki） | 7 | Devin、Windsurf（原 Codeium）、DeepWiki |
| JetBrains AI | 3 | JetBrains AI Assistant |
| 国产AI海外版（Coze/Trae/Cici/Dola/Qwen/Qoder/Kimi/MiniMax） | 15 | 字节 Coze / Trae / Cici / Dola、阿里 Qwen / Qoder、Kimi、MiniMax、快手可灵 Kling 的海外版 |
| 其它AI服务 | 74 | Midjourney、OpenRouter、Manus、Dify、Groq、Cohere、Together AI、ElevenLabs、Ollama、LangChain、Suno、Lovable、v0、Bolt、Tabbit 等其它 AI 产品与开发工具 |
| 通用依赖（登录验证/支付/客服/监控） | 32 | 多家 AI 平台共用的第三方服务：Persona / hCaptcha 等身份与人机验证、Stripe 支付、Intercom 客服、Datadog / Sentry / Statsig 等监控统计 |

### 细分规则

按厂商拆分出的细分规则，可单独引用。条目均来自本规则，点击名称查看。

| 规则 | 数量(条) | 包含分组 |
| --- | --- | --- |
| [OpenAI](./OpenAI/README.md) | 30 | OpenAI（ChatGPT/Sora/Codex） |
| [Anthropic](./Anthropic/README.md) | 26 | Anthropic（Claude/Claude Code） |
| [Google](./Google/README.md) | 59 | Google（Gemini/AI Studio/Antigravity/NotebookLM/DeepMind/Jules/Labs） |
| [xAI](./xAI/README.md) | 12 | xAI（Grok/Cursor） |
| [Meta](./Meta/README.md) | 18 | Meta（Meta AI/Muse/Llama） |
| [Microsoft](./Microsoft/README.md) | 14 | Microsoft（Copilot/GitHub Copilot） |
| [Apple](./Apple/README.md) | 10 | Apple（Apple Intelligence） |
| [Others](./Others/README.md) | 110 | Perplexity、Mistral、Hugging Face、Poe、Cognition（Devin/Windsurf/DeepWiki）、JetBrains AI、国产AI海外版（Coze/Trae/Cici/Dola/Qwen/Qoder/Kimi/MiniMax）、其它AI服务 |
| [Common](./Common/README.md) | 32 | 通用依赖（登录验证/支付/客服/监控） |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/AI.list, tag = AI, img-url = {ICON-URL}, force-policy = AI, update-interval = 604800, opt-parser = false, enabled = true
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
> - 本规则放在 [LAN](../LAN/README.md)、[AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 之后，其它所有分流规则之前。X、Meta、Google、Apple、Microsoft、GitHub 等规则都会覆盖部分 AI 域名，放在后面时这部分请求会走其它策略。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `AI`，引用时请务必通过 `force-policy` 指定实际策略组。
- QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。
- QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，AI 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。
- Apple 分组含 `*mask*.icloud.com`、`*mask*.apple-dns.net`（iCloud 专用代理）与 `*siri*.apple.com` 等通配规则，命中后 iCloud 专用代理与 Siri 流量也会走 AI 策略组。不使用 Apple Intelligence 的 ChatGPT 扩展时，可不在意这几条。
- 如需按厂商分别指定线路，可改用「细分规则」中的 OpenAI、Anthropic 等规则。本规则的「通用依赖」分组单独拆为 Common，按厂商引用时需在各厂商规则之后再引用 Common。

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

### 📄 AI.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/AI.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/AI.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/AI.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/AI.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/AI/AI.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/AI/AI.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/openai.list><br><https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/anthropic.list><br><https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/google-gemini.list><br><https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-ai-chat-!cn.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/ai.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/AI-Oversea.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/AI.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/OpenAI/OpenAI.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/QuantumultX/Anthropic/Anthropic.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Gemini/Gemini.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Clash/Jetbrains/Jetbrains.yaml><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Surge/Copilot/Copilot.list> |  |
| ddgksf2013 | <https://ddgksf2013.top/filter/Ai.yaml> |  |
| [iab0x00/ProxyRules](https://github.com/iab0x00/ProxyRules) | <https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/AI.txt><br><https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/AppleIntelligence.txt> |  |
| [fmz200/wool_scripts](https://github.com/fmz200/wool_scripts) | <https://raw.githubusercontent.com/fmz200/wool_scripts/main/Loon/rule/AI.list> |  |
| RIPEstat | <https://stat.ripe.net/data/whois/data.json?resource=160.79.104.0><br><https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS399358> | 用于核对 IP 段，未采集 |
