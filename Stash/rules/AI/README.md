# AI

> 整合各 AI 平台的分流规则：OpenAI、Anthropic、Google、xAI、Meta、Microsoft、Apple Intelligence、Perplexity、Mistral 等厂商的专用域名与自有 IP 段，以及它们共用的登录验证、支付、客服、监控服务。由原 OpenAI、Claude 两条规则与 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7、ddgksf2013、iab0x00、fmz200 的 AI 规则合并去重。只收录 AI 专用的子域名，不收录 googleapis.com、facebook.com、cloudflare.com 这类整站共用的域名。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | AI |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [AI_Domain.yaml](./AI_Domain.yaml)<br>[AI_IP.yaml](./AI_IP.yaml)<br>[AI_Domain.list](./AI_Domain.list)<br>[AI_IP.list](./AI_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 60 |
| DOMAIN-SUFFIX | 242 |
| IP-CIDR | 2 |
| IP-CIDR6 | 1 |
| TOTAL | 305 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| OpenAI（ChatGPT/Sora/Codex） | 28 | ChatGPT、Sora、OpenAI API，含 Azure / imgix 上的专用存储、LiveKit 实时语音、Arkose 专用验证 |
| Anthropic（Claude/Claude Code） | 25 | Claude 网页 / App / API、Claude Code、MCP，及 Anthropic 自有 IP 段 |
| Google（Gemini/AI Studio/Antigravity/NotebookLM/DeepMind/Jules/Labs） | 59 | Gemini、AI Studio、Antigravity、NotebookLM、DeepMind、Jules、Labs / Flow / Opal / Stitch 等专用域名与 API |
| xAI（Grok/Cursor） | 12 | Grok、x.ai、Grokipedia，以及 Cursor |
| Meta（Meta AI/Muse/Llama） | 18 | Meta AI、Muse、Llama 及其实时语音、图片生成接口 |
| Microsoft（Copilot/GitHub Copilot） | 14 | Microsoft Copilot、Edge 侧边栏 Copilot、GitHub Copilot、Azure AI Foundry |
| Apple（Apple Intelligence） | 7 | Apple Intelligence、Siri 与 ChatGPT 扩展所需的中继与验证域名 |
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
| [OpenAI](./OpenAI/README.md) | 28 | OpenAI（ChatGPT/Sora/Codex） |
| [Anthropic](./Anthropic/README.md) | 25 | Anthropic（Claude/Claude Code） |
| [Google](./Google/README.md) | 59 | Google（Gemini/AI Studio/Antigravity/NotebookLM/DeepMind/Jules/Labs） |
| [xAI](./xAI/README.md) | 12 | xAI（Grok/Cursor） |
| [Meta](./Meta/README.md) | 18 | Meta（Meta AI/Muse/Llama） |
| [Microsoft](./Microsoft/README.md) | 14 | Microsoft（Copilot/GitHub Copilot） |
| [Apple](./Apple/README.md) | 7 | Apple（Apple Intelligence） |
| [Others](./Others/README.md) | 110 | Perplexity、Mistral、Hugging Face、Poe、Cognition（Devin/Windsurf/DeepWiki）、JetBrains AI、国产AI海外版（Coze/Trae/Cici/Dola/Qwen/Qoder/Kimi/MiniMax）、其它AI服务 |
| [Common](./Common/README.md) | 32 | 通用依赖（登录验证/支付/客服/监控） |

## Stash

### 文件区别

- `AI_Domain.yaml` / `AI_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `AI_IP.yaml` / `AI_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  ai-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_Domain.yaml
    path: ./rules/AI_Domain.yaml
    interval: 86400

  ai-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_IP.yaml
    path: ./rules/AI_IP.yaml
    interval: 86400

rules:
  - RULE-SET, ai-domain, AI
  - RULE-SET, ai-ip, AI, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  ai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_Domain.list
    path: ./rules/AI_Domain.list
    interval: 86400

  ai-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_IP.list
    path: ./rules/AI_IP.list
    interval: 86400

rules:
  - RULE-SET, ai-domain, AI
  - RULE-SET, ai-ip, AI, no-resolve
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
> - 本规则放在 [LAN](../LAN/README.md)、[AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 之后，其它所有分流规则之前。X、Meta、Google、Apple、Microsoft、GitHub 等规则都会覆盖部分 AI 域名，放在后面时这部分请求会走其它策略。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `ai-domain` 建议放在 `ai-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `AI` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- `domain` 类型规则集不支持关键字与 `*mask*` 这类通配，因此 Stash 版本不含其它客户端中的 2 条 `DOMAIN-KEYWORD`（`openai`、`anthropic`）与 4 条 `DOMAIN-WILDCARD`（Apple Intelligence 的 3 条与 ChatGPT 的 `chatgpt-async-webps-prod-*.webpubsub.azure.com`）。如需要，可在配置的 `rules` 中单独添加，例如 `- DOMAIN-WILDCARD, *siri*.apple.com, AI`。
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

### 📄 AI_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_Domain.yaml
```

</details>

### 📄 AI_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_IP.yaml
```

</details>

### 📄 AI_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_Domain.list
```

</details>

### 📄 AI_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/AI/AI_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/AI/AI_IP.list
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
