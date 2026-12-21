# DouYin

> 抖音（中国大陆版）的分流规则，覆盖抖音主站与接口、抖音火山版、汽水音乐，以及抖音依赖的今日头条、西瓜视频共用域名，字节跳动国内基础服务、CDN 与调度域名。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，不含 TikTok 国际版。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | DouYin |
| 最后更新时间 | `2026-12-21` |
| 规则文件 | [DouYin.list](./DouYin.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST-SUFFIX | 362 |
| TOTAL | 362 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 汽水音乐 | 5 | 抖音旗下音乐 App 汽水音乐 |
| 抖音火山版 | 42 | 抖音火山版（原火山小视频）的域名 |
| 抖音 | 51 | 抖音主站、接口、图片与视频、直播、电商与支付域名 |
| 西瓜视频 | 17 | 抖音共用的西瓜视频内容与静态资源 |
| 今日头条 | 54 | 抖音共用的今日头条接口、图片与静态资源，以及内涵段子、悟空问答等旧产品域名 |
| CDN与调度 | 57 | 字节跳动国内 CDN、缓存节点与 DNS 调度域名 |
| 字节跳动基础服务 | 108 | 字节跳动国内的接口、图片、更新包、短链与活动域名 |
| 字节跳动其它 | 28 | 字节跳动的开源项目站点（Semi Design、VisActor）与其它国内域名 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/DouYin/DouYin.list, tag = DouYin, img-url = {ICON-URL}, force-policy = DouYin, update-interval = 604800, opt-parser = false, enabled = true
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
> - [AdBlock](../AdBlock/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `DouYin`，引用时请务必通过 `force-policy` 指定实际策略组。
- 本规则与 [China](../China/README.md) 有较多重叠（`douyin.com`、`snssdk.com`、`toutiao.com` 等），希望抖音走单独策略时，本规则需要放在 China 规则之前。
- [AdBlock](../AdBlock/README.md) 中有本规则域名下的广告与统计子域名（如 `ad.toutiao.com`、`ads*.zijieapi.com`、`analytics.snssdk.com`），AdBlock 放在本规则之前时这部分请求会被拦截。
- 本规则只收录抖音中国大陆版，以及抖音依赖的字节跳动国内基础服务、CDN 与调度域名、今日头条与西瓜视频的共用域名。TikTok 国际版见 [TikTok](../TikTok/README.md)，两个规则没有重叠。生成时会排除已在 TikTok、[AI](../AI/README.md) 规则中的域名。
- ACL4SSR、LM-Firefly 的来源是整个字节跳动的规则。LM-Firefly 只收录字节跳动基础服务、抖音、抖音火山版、今日头条、西瓜视频这几个分段，飞书、Lark、TikTok、CapCut、剪映、番茄小说、巨量引擎等其它产品不收录。其中字节跳动基础服务一段已扩充为字节跳动全部业务，只收录抖音系产品与字节跳动自有的 DNS、调度、CDN 域名，火山引擎云服务（也给其它公司使用）、飞书、Coze、豆包、测试环境与看不出归属的域名不收录。ACL4SSR 中混入的快手域名 `gifshow.com`、`kspkg.com` 也不收录。
- 来源中唯一的 IP `114.246.10.65/32` 属于北京联通公网段，无法核实是字节跳动的地址，不收录。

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

### 📄 DouYin.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/DouYin/DouYin.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/DouYin/DouYin.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/DouYin/DouYin.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/DouYin/DouYin.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/DouYin/DouYin.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/DouYin/DouYin.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/douyin.list> |  |
| [QuixoticHeart/rule-set](https://github.com/QuixoticHeart/rule-set) | <https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/douyin.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/ByteDance.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/ByteDance.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/DouYin/DouYin.list> |  |
