# Baidu

> 百度相关服务的分流规则，覆盖百度搜索与官网、百度智能云（含 CDN、云加速、DNS）、网盘与文库、贴吧、hao123、好看视频与小度、Apollo 与智能驾驶，以及度小满金融等。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Baidu |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [Baidu.list](./Baidu.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST-SUFFIX | 274 |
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

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Baidu/Baidu.list, tag = Baidu, img-url = {ICON-URL}, force-policy = Baidu, update-interval = 604800, opt-parser = false, enabled = true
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
> - [AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则之前。
> - 希望 hao123 海外站走代理时，[Global](../Global/README.md) 规则放在本规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `Baidu`，引用时请务必通过 `force-policy` 指定实际策略组。
- 本规则与 [China](../China/README.md) 有较多重叠（110 条，如 `baidu.com`、`bdstatic.com`、`hao123.com`），China 中还有 `DOMAIN-KEYWORD,baidu`，会匹配所有含 baidu 的域名。希望百度服务走单独策略时，本规则需要放在 China 规则之前。
- [Global](../Global/README.md) 中有 14 条 hao123 海外站的子域名（如 `jp.hao123.com`、`br.hao123.com`），本规则以 `hao123.com` 收录，放在 Global 之前时这些请求会先匹配本规则。希望 hao123 海外站走代理时，把 Global 放在本规则之前。
- [AdBlock](../AdBlock/README.md) 中有 280 多条本规则域名下的广告与统计子域名（如 `pos.baidu.com`、`hm.baidu.com`），AdBlock 放在本规则之前时这部分请求会被拦截。AdBlock 还收录了整个 `yunjiasu.com`（百度云加速），使用百度云加速的网站可能受影响。
- 来源中已从百度分拆独立运营或已出售的公司不收录：作业帮（`zuoyebang.com`、`zybang.com`）、太和音乐（千千音乐、千千静听，原百度音乐）、悠洋游戏（原百度游戏）。度小满由百度分拆，仍与百度共用账号体系，予以保留。
- LM-Firefly 中标为「作业帮」的分段实际主要是度小满的域名，按域名本身归入「金融与支付」。`baidu` 为百度的品牌顶级域，以 `DOMAIN-SUFFIX,baidu` 收录。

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

### 📄 Baidu.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Baidu/Baidu.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Baidu/Baidu.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Baidu/Baidu.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Baidu/Baidu.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/Baidu/Baidu.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/Baidu/Baidu.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/baidu.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/BaiDu.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Baidu/Baidu.list> |  |
