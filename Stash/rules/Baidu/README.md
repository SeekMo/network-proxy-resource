# Baidu

> 百度相关服务的分流规则，覆盖百度搜索与官网、百度智能云（含 CDN、云加速、DNS）、网盘与文库、贴吧、hao123、好看视频与小度、Apollo 与智能驾驶，以及度小满金融等。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Baidu |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [Baidu_Domain.yaml](./Baidu_Domain.yaml)<br>[Baidu_Domain.list](./Baidu_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 274 |
| TOTAL | 274 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 品牌顶级域 | 1 | 百度的品牌顶级域 .baidu |
| 金融与支付 | 29 | 度小满、百付宝、百度钱包与百行等金融服务 |
| 百度智能云 | 96 | 百度智能云、BOS 存储、云加速、CDN 与 DNS 服务 |
| 网盘与文库 | 5 | 百度网盘存储（PCS）与文库 |
| 贴吧 | 2 | 百度贴吧 |
| hao123 | 5 | hao123 网址导航 |
| 好看视频与小度 | 5 | 好看视频与小度在家、小度 TV |
| Apollo 与智能驾驶 | 4 | Apollo 自动驾驶平台与百度有驾（yoojia.com） |
| 核心与官网 | 37 | baidu.com 等主站、静态资源、短网址与地区站点 |
| 百度其它 | 90 | 爱企查、飞桨、OpenRASP、移动应用分发等其它百度业务与品牌域名 |

## Stash

### 文件区别

- `Baidu_Domain.yaml` / `Baidu_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  baidu-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Baidu/Baidu_Domain.yaml
    path: ./rules/Baidu_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, baidu-domain, Baidu
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  baidu-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Baidu/Baidu_Domain.list
    path: ./rules/Baidu_Domain.list
    interval: 86400

rules:
  - RULE-SET, baidu-domain, Baidu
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
> - [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则之前。
> - 希望 hao123 海外站走代理时，[Global](../Global/README.md) 规则放在本规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `Baidu` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则与 [China](../China/README.md) 有较多重叠（110 条，如 `baidu.com`、`bdstatic.com`、`hao123.com`），China 中还有 `DOMAIN-KEYWORD,baidu`，会匹配所有含 baidu 的域名。希望百度服务走单独策略时，本规则需要放在 China 规则之前。
- [Global](../Global/README.md) 中有 14 条 hao123 海外站的子域名（如 `jp.hao123.com`、`br.hao123.com`），本规则以 `hao123.com` 收录，放在 Global 之前时这些请求会先匹配本规则。希望 hao123 海外站走代理时，把 Global 放在本规则之前。
- [AdBlock](../AdBlock/README.md) 中有 280 多条本规则域名下的广告与统计子域名（如 `pos.baidu.com`、`hm.baidu.com`），AdBlock 放在本规则之前时这部分请求会被拦截。AdBlock 还收录了整个 `yunjiasu.com`（百度云加速），使用百度云加速的网站可能受影响。
- 来源中已从百度分拆独立运营或已出售的公司不收录：作业帮（`zuoyebang.com`、`zybang.com`）、太和音乐（千千音乐、千千静听，原百度音乐）、悠洋游戏（原百度游戏）。度小满由百度分拆，仍与百度共用账号体系，予以保留。
- LM-Firefly 中标为「作业帮」的分段实际主要是度小满的域名，按域名本身归入「金融与支付」。`baidu` 为百度的品牌顶级域，以 `DOMAIN-SUFFIX,baidu` 收录。
- 来源中没有 IP 段与关键词，Stash 版本只有 `Baidu_Domain` 一个规则集，条目与其它客户端一致。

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

### 📄 Baidu_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Baidu/Baidu_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Baidu/Baidu_Domain.yaml
```

</details>

### 📄 Baidu_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Baidu/Baidu_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Baidu/Baidu_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Baidu/Baidu_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/baidu.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/BaiDu.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Baidu/Baidu.list> |  |
