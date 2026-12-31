# BlockHttpDNS

> **HTTPDNS拦截**
>
> 拦截国内 App 常用的 HTTPDNS 服务（含 BlockHttpDNS 规则的全部域名与 IP，以及按路径区分的解析接口），让 App 改用系统 DNS，域名解析交由代理客户端处理。少数按路径拦截的 HTTPS 接口需要 MITM。

## 模块信息

| 项目 | 内容 |
| --- | --- |
| 名称 | HTTPDNS拦截 |
| 图标 | <img src="../../../image/Qure/color/option/Server.png" alt="HTTPDNS拦截" width="48" height="48"> |
| 最后更新时间 | `2026-12-25` |
| 需要 MITM | 是 |
| 参考来源 | [fmz200/wool_scripts · blockHTTPDNS.module](https://github.com/fmz200/wool_scripts/blob/main/Surge/module/blockHTTPDNS.module) |

## 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 美团 | 6 | 美团 HTTPDNS，以及美团使用的腾讯云 DNSPod 解析接口 |
| 腾讯 | 12 | 微信、微信支付、酷狗与腾讯云 HTTPDNS（httpdns.pro、tencenthttpdns.cn 等） |
| 阿里巴巴 | 8 | 阿里云与夸克 HTTPDNS，以及淘宝、支付宝的 AMDC 调度接口 |
| 百度 | 5 | 百度与百度智能云 HTTPDNS |
| 华为 | 6 | 华为云与华为终端云 HTTPDNS |
| 网易 | 7 | 网易云音乐、LOFTER、网易云信等 HTTPDNS |
| 字节跳动 | 3 | 字节跳动 App 与火山引擎的 HTTPDNS |
| 手机厂商 | 6 | OPPO（HeyTap）、小米浏览器与小米推送的 HTTPDNS |
| 其它 App 与云服务 | 26 | 微博、B 站、快手、爱奇艺、京东、知乎、斗鱼、YY、陌陌、Keep、央视、作业帮、滴滴，以及金山云等 HTTPDNS |
| 关键词 | 2 | 域名中包含 httpdns、httpsdns 的请求，用于拦截来源尚未收录的新域名 |
| HTTPDNS 服务器 IP | 83 | 各家 HTTPDNS 服务器的 IPv4 / IPv6 地址（其中多数为微信 HTTPDNS 在各地的地址），App 常直接用写死的 IP 请求 HTTPDNS |
| 通用解析接口 | 5 | 直接访问任意 IP 的明文 HTTPDNS 请求（/d、/ss、/resolve、/v2/resolv、非标准端口的 /httpdns/），用于拦截尚未收录的服务器，已避开嘀嗒出行依赖的两个地址 |
| 淘宝调度接口 | 4 | 直接用 IP 访问的 AMDC 调度接口（域名 amdc.m.taobao.com 已由规则整个拦截） |
| 支付宝调度接口 | 13 | AMDC 下发的域名调度信息（主域名 amdc.alipay.com 已由规则整个拦截），域名接口需要 MITM |
| 腾讯云解析接口 | 13 | DNSPod HTTPDNS 的 /d 接口，拼多多、QQ 音乐等 App 使用 |
| 阿里云解析接口 | 2 | 阿里云 HTTPDNS 的 IPv6 地址（IPv4 的 203.107.1.0/24 已由规则整个拦截），需要 MITM |
| 微信 CDN 调度 | 2 | 微信获取 CDN 地址的接口 |
| 其它 App 解析接口 | 7 | 美团、微博、知乎、虎牙、YY、金山云的 HTTPDNS 接口 |
| 喜马拉雅解析接口 | 1 | 喜马拉雅 GSLB 的 HTTPDNS 接口，需要 MITM |
| 非标准端口接口 | 4 | 8053 端口的明文 HTTPDNS 接口（fmz200 收录），能否匹配取决于客户端是否处理非 80 端口的 HTTP 请求 |

## Egern

### 模块文件

| 文件 | 条目数(条) |
| --- | --- |
| [BlockHttpDNS.yaml](./BlockHttpDNS.yaml) | 215 |

### 使用说明

**一键安装**

在装有 Egern 的设备上点击 [安装到 Egern](https://egernapp.com/modules/new?name=HTTPDNS%E6%8B%A6%E6%88%AA&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FBlockHttpDNS%2FBlockHttpDNS.yaml)，按提示跳转到 Egern 即可安装（[URL Scheme 官方说明](https://egernapp.com/zh-CN/docs/url-scheme)）。若点击后打开的是网页而不是 Egern，可复制下方地址在 Safari 中打开：

```
egern:/modules/new?name=HTTPDNS%E6%8B%A6%E6%88%AA&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FBlockHttpDNS%2FBlockHttpDNS.yaml
```

**手动安装**

打开 Egern →「工具」→「模块」，添加下方任一模块链接，或写入配置文件的 `modules` 段：

```yaml
modules:
  - name: HTTPDNS拦截
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
    update_interval: 86400
    enabled: true
```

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
- 尚未在 Egern App 中实测。IPv6 地址的 MITM 主机名与非 80 端口的明文 HTTP 接口能否匹配，官方文档没有说明，其余域名、IP 规则不受影响。

## 模块链接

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

### 📄 BlockHttpDNS.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/module/BlockHttpDNS/BlockHttpDNS.yaml
```

</details>
