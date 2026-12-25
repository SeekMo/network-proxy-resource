# BlockHttpDNS

> **HTTPDNS拦截**
>
> 拦截国内 App 常用的 HTTPDNS 服务（含 BlockHttpDNS 规则的全部域名与 IP，以及按路径区分的解析接口），让 App 改用系统 DNS，域名解析交由代理客户端处理。少数按路径拦截的 HTTPS 接口需要 MITM。

## 重写信息

| 项目 | 内容 |
| --- | --- |
| 名称 | HTTPDNS拦截 |
| 图标 | <img src="../../../image/Qure/color/option/Server.png" alt="HTTPDNS拦截" width="48" height="48"> |
| 最后更新时间 | `2026-12-25` |
| 需要 MITM | 是 |
| 参考来源 | [Moli-X/Resources · HTTPDNS.Block.conf](https://github.com/Moli-X/Resources/blob/main/QuantumultX/Rewrite/HTTPDNS.Block.conf) |

## 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 通用解析接口 | 5 | 直接访问任意 IP 的明文 HTTPDNS 请求（/d、/ss、/resolve、/v2/resolv、非标准端口的 /httpdns/），用于拦截尚未收录的服务器，已避开嘀嗒出行依赖的两个地址 |
| 淘宝调度接口 | 4 | 直接用 IP 访问的 AMDC 调度接口（域名 amdc.m.taobao.com 已由规则整个拦截） |
| 支付宝调度接口 | 13 | AMDC 下发的域名调度信息（主域名 amdc.alipay.com 已由规则整个拦截），域名接口需要 MITM |
| 腾讯云解析接口 | 13 | DNSPod HTTPDNS 的 /d 接口，拼多多、QQ 音乐等 App 使用 |
| 阿里云解析接口 | 2 | 阿里云 HTTPDNS 的 IPv6 地址（IPv4 的 203.107.1.0/24 已由规则整个拦截），需要 MITM |
| 微信 CDN 调度 | 2 | 微信获取 CDN 地址的接口 |
| 其它 App 解析接口 | 7 | 美团、微博、知乎、虎牙、YY、金山云的 HTTPDNS 接口 |
| 喜马拉雅解析接口 | 1 | 喜马拉雅 GSLB 的 HTTPDNS 接口，需要 MITM |
| 非标准端口接口 | 4 | 8053 端口的明文 HTTPDNS 接口（fmz200 收录），能否匹配取决于客户端是否处理非 80 端口的 HTTP 请求 |

## QuantumultX

### 重写文件

| 文件 | 条目数(条) |
| --- | --- |
| [BlockHttpDNS.snippet](./BlockHttpDNS.snippet) | 51 |

### 使用说明

**一键安装**

在装有 QuantumultX 的 iPhone / iPad 上点击 [安装到 QuantumultX](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FBlockHttpDNS%2FBlockHttpDNS.snippet%2C%20tag%3DHTTPDNS%E6%8B%A6%E6%88%AA%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2FQure%2Fcolor%2Foption%2FServer.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D)，即可添加本重写（[URL Scheme 官方说明](https://github.com/crossutility/Quantumult-X/blob/master/url-scheme.md)）。`add-resource` 只新增资源，不会覆盖已有配置。若点击后打开的是网页而不是 QuantumultX，可复制下方地址在 Safari 中打开：

```
quantumult-x:///add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FBlockHttpDNS%2FBlockHttpDNS.snippet%2C%20tag%3DHTTPDNS%E6%8B%A6%E6%88%AA%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2FQure%2Fcolor%2Foption%2FServer.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D
```

**手动安装**

在配置文件的 `[rewrite_remote]` 段中引用：

```ini
[rewrite_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet, tag = HTTPDNS拦截, img-url = https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/color/option/Server.png, update-interval = 604800, opt-parser = false, enabled = true
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 重写名称，按实际配置填写 |
| `img-url` | 重写图标链接，取自文件头的 `#!icon`，可替换为自己的图标 |
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本文件已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |

### MITM

需要在客户端中开启 MITM，并安装、信任客户端生成的 CA 证书。以下域名已写在文件中，启用后自动合并，无需手动添加：

```
amdc-sibling.alipay.com.cn, gslbali.ximalaya.com, 119.29.29.29, 2401:b180:2000:30::1c, 2401:b180:2000:20::10
```

### 注意事项

- 本模块已包含 [BlockHttpDNS](../../rules/BlockHttpDNS/README.md) 规则的全部域名、关键词与 IP（随规则一起生成），另加规则无法表达、需按路径拦截的解析接口。使用本模块后不必再引用 BlockHttpDNS 规则，同时引用也不会冲突（同为 `REJECT`）。
- 拦截后 App 会改用系统 DNS，由代理客户端统一解析，首次加载可能略慢。个别 App 在 HTTPDNS 失败后不会回退，会有部分内容加载不出来（如美团的 `202.90.110.46`），遇到时可停用本模块，改用 BlockHttpDNS 规则，并按其 README 的说明放行。
- 「通用解析接口」按路径拦截直接访问任意 IP 的明文 HTTPDNS 请求，不限定具体服务器。个别 App 的正常接口若恰好使用相同的 IP 加路径形式，也会被拦截，遇到异常时可停用本模块排查。嘀嗒出行依赖的 `119.29.29.90`、`119.28.28.90` 已避开。
- MITM 只用于支付宝备用调度域名 `amdc-sibling.alipay.com.cn`、喜马拉雅 `gslbali.ximalaya.com`，以及腾讯云 `119.29.29.29`、阿里云两个 IPv6 地址的 HTTPS 接口，需安装并信任证书。其余接口为明文 HTTP，无需 MITM。支付宝主调度域名 `amdc.alipay.com` 与微信 `dns.weixin.qq.com` 已由域名规则整个拦截，不需要 MITM。
- QuantumultX 的重写资源不能包含分流规则，本重写只有按路径拦截的部分。拦截 HTTPDNS 域名与 IP 还需在 `[filter_remote]` 中引用 [BlockHttpDNS](../../rules/BlockHttpDNS/README.md) 规则，并设置 `force-policy = REJECT`。

## 重写链接

> [!TIP]
> 各线路内容相同，**GitHub Raw** 与 **jsDelivr CDN** 为主用地址，任选其一即可。无法访问时，展开「备用线路」切换。Fastly / GCore / Cloudflare 为 jsDelivr 的其它 CDN 节点，jsDelivr 整体不可用时可使用 GHProxy。CDN 有缓存，文件更新后可能需要一段时间才会同步。

| 线路 | 用途 | 说明 |
| --- | --- | --- |
| GitHub Raw | 主用 | GitHub 源站，更新最及时 |
| jsDelivr CDN | 主用 | jsDelivr 默认节点 |
| Fastly | 备用 | jsDelivr 的 Fastly 节点 |
| GCore | 备用 | jsDelivr 的 G-Core 节点 |
| Cloudflare | 备用 | jsDelivr 的 Cloudflare 节点 |
| GHProxy | 备用 | 第三方 GitHub 代理，稳定性无保证 |

### 📄 BlockHttpDNS.snippet

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet
```

</details>
