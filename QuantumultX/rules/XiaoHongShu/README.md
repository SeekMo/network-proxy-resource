# XiaoHongShu

> 小红书的分流规则，覆盖小红书主站与短链、CDN 与静态资源、国际版 RedNote、AI 搜索 App 点点，以及小红书使用的第三方风控服务。由 MetaCubeX、blackmatrix7 的规则合并去重。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | XiaoHongShu |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [XiaoHongShu.list](./XiaoHongShu.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST-SUFFIX | 13 |
| TOTAL | 13 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 核心与官网 | 3 | xiaohongshu.com、短链 xhslink.com 与运营主体行吟信息（redelight.cn） |
| CDN与静态资源 | 3 | 小红书图片、视频与静态资源 CDN |
| RedNote 国际版 | 4 | 小红书国际版 RedNote |
| 点点 | 2 | 小红书旗下 AI 搜索 App 点点 |
| 第三方风控 | 1 | 数美科技风控服务（fengkongcloud.com） |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list, tag = XiaoHongShu, img-url = {ICON-URL}, force-policy = XiaoHongShu, update-interval = 604800, opt-parser = false, enabled = true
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

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `XiaoHongShu`，引用时请务必通过 `force-policy` 指定实际策略组。
- 本规则与 [China](../China/README.md) 重叠 4 条（`xiaohongshu.com`、`xhscdn.com`、`xhscdn.net`、`fengkongcloud.com`），希望小红书走单独策略时，本规则需要放在 China 规则之前。
- [AdBlock](../AdBlock/README.md) 中有 `t-ads.xiaohongshu.com`、`apm-track.xiaohongshu.com`、`ads-img-qc.xhscdn.com` 等小红书的广告与统计子域名，AdBlock 放在本规则之前时这部分请求会被拦截。
- blackmatrix7 的来源中收录了 `fengkongcloud.com`，这是数美科技的风控服务，也被其它 App 使用，其它 App 的这部分请求同样会走本规则的策略。
- 本规则同时包含国内版小红书与国际版 RedNote（`rednote.com` 等），两者共用同一套账号与内容，按同一策略处理。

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

### 📄 XiaoHongShu.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/XiaoHongShu/XiaoHongShu.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/xiaohongshu.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/XiaoHongShu/XiaoHongShu.list> |  |
