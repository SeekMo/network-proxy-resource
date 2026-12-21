# TencentGlobal

> 腾讯海外服务的分流规则，覆盖微信海外版（WeChat）、跨境支付与 Midasbuy、WeTV、JOOX、WebNovel、海外游戏发行与工作室、腾讯云国际与海外区域 COS，以及腾讯位于新加坡、香港的 IP。由 Tencent 规则的来源拆分而来，可与 Tencent 规则配合，海外服务走代理、大陆服务走直连。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | TencentGlobal |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [TencentGlobal_Domain.yaml](./TencentGlobal_Domain.yaml)<br>[TencentGlobal_IP.yaml](./TencentGlobal_IP.yaml)<br>[TencentGlobal_Domain.list](./TencentGlobal_Domain.list)<br>[TencentGlobal_IP.list](./TencentGlobal_IP.list) |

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

## Stash

### 文件区别

- `TencentGlobal_Domain.yaml` / `TencentGlobal_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `TencentGlobal_IP.yaml` / `TencentGlobal_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  tencentglobal-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
    path: ./rules/TencentGlobal_Domain.yaml
    interval: 86400

  tencentglobal-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
    path: ./rules/TencentGlobal_IP.yaml
    interval: 86400

rules:
  - RULE-SET, tencentglobal-domain, TencentGlobal
  - RULE-SET, tencentglobal-ip, TencentGlobal, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  tencentglobal-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
    path: ./rules/TencentGlobal_Domain.list
    interval: 86400

  tencentglobal-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
    path: ./rules/TencentGlobal_IP.list
    interval: 86400

rules:
  - RULE-SET, tencentglobal-domain, TencentGlobal
  - RULE-SET, tencentglobal-ip, TencentGlobal, no-resolve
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
> - [AdBlock](../AdBlock/README.md) 规则放在本规则之前。
> - 本规则放在 [Tencent](../Tencent/README.md)、[China](../China/README.md) 规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `tencentglobal-domain` 建议放在 `tencentglobal-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `TencentGlobal` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则由 [Tencent](../Tencent/README.md) 规则拆分而来，只收录腾讯的海外服务与海外 IP，可单独走代理。其余中国大陆服务留在 Tencent，可走直连。
- 本规则中的 `wetv.qq.com`、`ap-hongkong.myqcloud.com` 等子域名位于 Tencent 规则的 `qq.com`、`myqcloud.com` 之下，本规则需要放在 Tencent 规则之前，否则这些请求会先匹配 Tencent。
- 本规则与 [China](../China/README.md) 重叠 43 条域名（如 `myqcloud.com` 下的海外区域），9 个 IP 也都在 China 的 IPv4 段内，本规则需要放在 China 规则与 `GEOIP,CN` 之前。
- 本规则与 [Global](../Global/README.md) 重叠 37 条（海外区域 COS、`wetv.qq.com`、`nikke-en.com`、`webnovel.com`）与 6 个 IP，两者都走代理时顺序不影响结果。
- [AdBlock](../AdBlock/README.md) 中有 `htrace.wetvinfo.com`、`cndjs-1251973891.coshk.myqcloud.com` 两条本规则域名下的统计与广告子域名，AdBlock 放在本规则之前时会被拦截。
- 海外服务按域名名称与用途判断：微信海外版（WeChat）、跨境支付与 Midasbuy、WeTV、JOOX、WebNovel、Level Infinite 等海外游戏发行、腾讯云国际站与海外节点调度域名、海外地区官网等。国内微信客户端如访问 `wechat.com` 等域名，这部分请求也会走本规则的策略。
- 海外区域 COS 子域名参考 Global 规则中的腾讯海外服务补充。IP 为腾讯 AS132203 位于新加坡、香港的地址（RIPEstat 核对）。
- Stash 版本拆成 `TencentGlobal_Domain` 与 `TencentGlobal_IP` 两个规则集，条目与其它客户端一致。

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

### 📄 TencentGlobal_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_Domain.yaml
```

</details>

### 📄 TencentGlobal_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_IP.yaml
```

</details>

### 📄 TencentGlobal_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_Domain.list
```

</details>

### 📄 TencentGlobal_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/TencentGlobal/TencentGlobal_IP.list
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
