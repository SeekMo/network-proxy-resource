# IPGeo

> IP 归属地检测的分流规则，覆盖查询出口 IP 与归属地的网站和接口、IPv6 连通性测试、DNS 泄漏与浏览器指纹检测，以及国内的 IP 查询站点。用于让各类 IP 检测统一走指定策略，避免检测请求分散到不同出口。由 MetaCubeX 的规则同步。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | IPGeo |
| 最后更新时间 | `2026-12-22` |
| 规则文件 | [IPGeo.list](./IPGeo.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 122 |
| HOST-SUFFIX | 1583 |
| TOTAL | 1705 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| IP 查询与归属地 | 1579 | 查询出口 IP、归属地与 IP 信誉的网站和接口，如 ipinfo.io、ip-api.com、ipify.org、ip.sb、whoer.net |
| 国内查询站点 | 55 | 国内的 IP 查询站点与接口，如 ip138.com、ipip.net、ip.cn、cip.cc |
| IPv6 连通性测试 | 33 | test-ipv6.com 及其各地镜像等 IPv6 测试站点 |
| DNS 泄漏与浏览器指纹 | 24 | 检测 DNS 泄漏、WebRTC 泄漏与浏览器指纹的网站，如 dnsleaktest.com、ipleak.net、browserleaks.com |
| IP 记录短链 | 14 | 记录访问者 IP 的短链与追踪服务，如 iplogger.org、grabify.link |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/IPGeo/IPGeo.list, tag = IPGeo, img-url = {ICON-URL}, force-policy = IPGeo, update-interval = 604800, opt-parser = false, enabled = true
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
> - [AdBlock](../AdBlock/README.md)、[Talkatone](../Talkatone/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md)、[Global](../Global/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `IPGeo`，引用时请务必通过 `force-policy` 指定实际策略组。
- 检测网站看到的是本规则所用策略的出口 IP，只代表这一个策略。其它规则使用不同节点时，出口 IP 可能与检测结果不同。想核对某个策略的出口，可把本规则临时切换到该策略。
- 不少 App 与网站也会调用 `ipinfo.io`、`ip-api.com`、`ipify.org` 等接口判断所在地区。本规则走直连时，这些请求会暴露真实 IP。希望避免暴露时，把本规则指向代理策略，并尽量与主要使用的服务选同一节点。
- 本规则按域名匹配，无法覆盖服务自身的地区判断，也不包含 `cloudflare.com/cdn-cgi/trace` 这类挂在普通网站路径下的检测接口，它们走所属网站的策略。
- 「国内查询站点」中的 `ip138.com`、`ipip.net`、`ip.cn` 等同样走本规则的策略。想用它们查看直连出口时，可在本规则之前为需要的站点单独加直连规则。
- 本规则与 [China](../China/README.md) 重叠 43 条（`ip138.com`、`ipip.net`、`ip.cn` 等），与 [Global](../Global/README.md) 重叠 50 条（`ipinfo.io`、`ip.sb`、`ipify.org` 等）。放在它们后面时，这部分检测会走直连或其它策略，结果不一致。
- [Talkatone](../Talkatone/README.md) 中也有 `ip-api.com`，用于让 Talkatone 的地区检测与自身请求走同一节点。使用 Talkatone 规则时，把它放在本规则之前，此时所有对 `ip-api.com` 的请求都走 Talkatone 的策略。
- [AdBlock](../AdBlock/README.md) 覆盖了 `checkip.amazonaws.com`、`country.jimdo.com`、`ip.taobao.com`，AdBlock 放在本规则之前时，这 3 个接口会被拦截。
- 来源中有些条目是整站收录，如 `httpbin.org`（HTTP 调试）、`maxmind.com`（GeoIP 数据库下载）、`hackertarget.com`、`vpnmentor.com`，访问这些网站的其它内容也走本规则的策略。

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

### 📄 IPGeo.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/IPGeo/IPGeo.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/IPGeo/IPGeo.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/IPGeo/IPGeo.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/IPGeo/IPGeo.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/IPGeo/IPGeo.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/IPGeo/IPGeo.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-ip-geo-detect.list> |  |
