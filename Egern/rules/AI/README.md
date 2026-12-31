# AI

> 整合各 AI 平台的分流规则：OpenAI、Anthropic、Google、xAI、Meta、Microsoft、Apple Intelligence、Perplexity、Mistral 等厂商的专用域名与自有 IP 段，以及它们共用的登录验证、支付、客服、监控服务。由原 OpenAI、Claude 两条规则与 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7、ddgksf2013、iab0x00、fmz200 的 AI 规则合并去重。只收录 AI 专用的子域名，不收录 googleapis.com、facebook.com、cloudflare.com 这类整站共用的域名。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | AI |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [AI.yaml](./AI.yaml) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 60 |
| DOMAIN-SUFFIX | 242 |
| DOMAIN-WILDCARD | 4 |
| DOMAIN-KEYWORD | 2 |
| IP-CIDR | 2 |
| IP-CIDR6 | 1 |
| TOTAL | 311 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| OpenAI（ChatGPT/Sora/Codex） | 30 | ChatGPT、Sora、OpenAI API，含 Azure / imgix 上的专用存储、LiveKit 实时语音、Arkose 专用验证 |
| Anthropic（Claude/Claude Code） | 26 | Claude 网页 / App / API、Claude Code、MCP，及 Anthropic 自有 IP 段 |
| Google（Gemini/AI Studio/Antigravity/NotebookLM/DeepMind/Jules/Labs） | 59 | Gemini、AI Studio、Antigravity、NotebookLM、DeepMind、Jules、Labs / Flow / Opal / Stitch 等专用域名与 API |
| Meta（Meta AI/Muse/Llama） | 18 | Meta AI、Muse、Llama 及其实时语音、图片生成接口 |
| Microsoft（Copilot/GitHub Copilot） | 14 | Microsoft Copilot、Edge 侧边栏 Copilot、GitHub Copilot、Azure AI Foundry |
| Apple（Apple Intelligence） | 10 | Apple Intelligence、Siri 与 ChatGPT 扩展所需的中继与验证域名 |
| Perplexity | 5 | Perplexity 及其图片、文件上传存储 |
| 通用依赖（登录验证/支付/客服/监控） | 32 | 多家 AI 平台共用的第三方服务：Persona / hCaptcha 等身份与人机验证、Stripe 支付、Intercom 客服、Datadog / Sentry / Statsig 等监控统计 |
| xAI（Grok/Cursor） | 12 | Grok、x.ai、Grokipedia，以及 Cursor |
| Mistral | 1 | Mistral AI（Le Chat、控制台、API） |
| Hugging Face | 3 | Hugging Face 模型仓库与 Spaces |
| Poe | 2 | Quora 旗下 Poe |
| Cognition（Devin/Windsurf/DeepWiki） | 7 | Devin、Windsurf（原 Codeium）、DeepWiki |
| JetBrains AI | 3 | JetBrains AI Assistant |
| 国产AI海外版（Coze/Trae/Cici/Dola/Qwen/Qoder/Kimi/MiniMax） | 15 | 字节 Coze / Trae / Cici / Dola、阿里 Qwen / Qoder、Kimi、MiniMax、快手可灵 Kling 的海外版 |
| 其它AI服务 | 74 | Midjourney、OpenRouter、Manus、Dify、Groq、Cohere、Together AI、ElevenLabs、Ollama、LangChain、Suno、Lovable、v0、Bolt、Tabbit 等其它 AI 产品与开发工具 |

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

## Egern

### 使用说明

在配置文件的 `rules` 中引用：

```yaml
rules:
  - rule_set:
      name: AI
      match: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/AI/AI.yaml
      policy: AI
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
> - 本规则放在 [LAN](../LAN/README.md)、[AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 之后，其它所有分流规则之前。X、Meta、Google、Apple、Microsoft、GitHub 等规则都会覆盖部分 AI 域名，放在后面时这部分请求会走其它策略。

- 策略组 `AI` 为示例名称，按实际配置替换为你自己的策略组。
- `AI.yaml` 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。
- Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 AI 流量被提前直连。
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

### 📄 AI.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/AI/AI.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AI/AI.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AI/AI.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AI/AI.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/rules/AI/AI.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/rules/AI/AI.yaml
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
