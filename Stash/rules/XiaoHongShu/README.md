# XiaoHongShu

> 小红书的分流规则，覆盖小红书主站与短链、CDN 与静态资源、国际版 RedNote、AI 搜索 App 点点，以及小红书使用的第三方风控服务。由 MetaCubeX、blackmatrix7 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | XiaoHongShu |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [XiaoHongShu_Domain.yaml](./XiaoHongShu_Domain.yaml)<br>[XiaoHongShu_Domain.list](./XiaoHongShu_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 13 |
| TOTAL | 13 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与官网 | 3 | xiaohongshu.com、短链 xhslink.com 与运营主体行吟信息（redelight.cn） |
| CDN与静态资源 | 3 | 小红书图片、视频与静态资源 CDN |
| RedNote 国际版 | 4 | 小红书国际版 RedNote |
| 点点 | 2 | 小红书旗下 AI 搜索 App 点点 |
| 第三方风控 | 1 | 数美科技风控服务（fengkongcloud.com） |

## Stash

### 文件区别

- `XiaoHongShu_Domain.yaml` / `XiaoHongShu_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  xiaohongshu-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
    path: ./rules/XiaoHongShu_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, xiaohongshu-domain, XiaoHongShu
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  xiaohongshu-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
    path: ./rules/XiaoHongShu_Domain.list
    interval: 86400

rules:
  - RULE-SET, xiaohongshu-domain, XiaoHongShu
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
> - 本规则放在 [China](../China/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `XiaoHongShu` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则与 [China](../China/README.md) 重叠 4 条（`xiaohongshu.com`、`xhscdn.com`、`xhscdn.net`、`fengkongcloud.com`），希望小红书走单独策略时，本规则需要放在 China 规则之前。
- [AdBlock](../AdBlock/README.md) 中有 `t-ads.xiaohongshu.com`、`apm-track.xiaohongshu.com`、`ads-img-qc.xhscdn.com` 等小红书的广告与统计子域名，AdBlock 放在本规则之前时这部分请求会被拦截。
- blackmatrix7 的来源中收录了 `fengkongcloud.com`，这是数美科技的风控服务，也被其它 App 使用，其它 App 的这部分请求同样会走本规则的策略。
- 本规则同时包含国内版小红书与国际版 RedNote（`rednote.com` 等），两者共用同一套账号与内容，按同一策略处理。
- 来源中没有 IP 段与关键词，Stash 版本只有 `XiaoHongShu_Domain` 一个规则集，条目与其它客户端一致。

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

### 📄 XiaoHongShu_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml
```

</details>

### 📄 XiaoHongShu_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/XiaoHongShu/XiaoHongShu_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/xiaohongshu.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/XiaoHongShu/XiaoHongShu.list> |  |
