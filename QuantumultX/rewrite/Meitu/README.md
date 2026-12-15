# Meitu_AdBlock

> **美图秀秀去广告**
>
> 拦截美图秀秀的自建广告平台 AdUI、穿山甲与阿里汇川广告 SDK 及统计上报。只拦截广告域名，不拦截 meitu.com 主域。

## 重写信息

| 项目 | 内容 |
| --- | --- |
| 名称 | 美图秀秀去广告 |
| 图标 | <img src="../../../image/collection_01/app/Meitu.png" alt="美图秀秀去广告" width="48" height="48"> |
| 类型 | QuantumultX 重写 |
| 最后更新时间 | `2026-12-11` |
| 需要 MITM | 是 |
| 参考来源 | [xxxjacc/SurgeModule · MeiTu-AdBlock.sgmodule](https://github.com/xxxjacc/SurgeModule/blob/main/MeiTu-AdBlock.sgmodule) |

## 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 美图自建广告平台 AdUI | 2 | 广告下发、曝光与点击上报 |
| 穿山甲（字节）广告 SDK | 2 | 竞价策略、广告配置、曝光上报与归因跳转 |
| 阿里汇川（神马）广告 SDK | 2 | 广告素材与落地页监测 |
| 美图统计上报 | 2 | App 使用数据与行为统计 |

## QuantumultX

### 重写文件

| 文件 | 条目数(条) |
| --- | --- |
| [Meitu_AdBlock.snippet](./Meitu_AdBlock.snippet) | 8 |

### 使用说明

**一键安装**

在装有 QuantumultX 的 iPhone / iPad 上点击 [安装到 QuantumultX](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FMeitu%2FMeitu_AdBlock.snippet%2C%20tag%3D%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2Fcollection_01%2Fapp%2FMeitu.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D)，即可添加本重写（[URL Scheme 官方说明](https://github.com/crossutility/Quantumult-X/blob/master/url-scheme.md)）。`add-resource` 只新增资源，不会覆盖已有配置。若点击后打开的是网页而不是 QuantumultX，可复制下方地址在 Safari 中打开：

```
quantumult-x:///add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FMeitu%2FMeitu_AdBlock.snippet%2C%20tag%3D%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2Fcollection_01%2Fapp%2FMeitu.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D
```

**手动安装**

在配置文件的 `[rewrite_remote]` 段中引用：

```ini
[rewrite_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet, tag = 美图秀秀去广告, img-url = https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection_01/app/Meitu.png, update-interval = 604800, opt-parser = false, enabled = true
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
meiba.com, *.meiba.com, meitubase.com, *.meitubase.com, tatstm.com, *.tatstm.com, bdurl.net, *.bdurl.net, uczzd.cn, *.uczzd.cn, content-understand-strategy.sm.cn, meitustat.com, *.meitustat.com, stat.meitudata.com, *.stat.meitudata.com
```

### 注意事项

- 未拦截 `meitu.com` 主域：美图的账号、配置、编辑等正常功能都在该主域下，拦截会导致 App 功能异常。
- 开启后，其它 App 中的穿山甲（`tatstm.com`）广告也会被拦截；UC 浏览器信息流中来自 `uczzd.cn` 的图片可能无法加载，不需要时可关闭。
- 如仍有广告未被拦截，可在客户端中抓包，找到对应的广告域名后补充。

## 重写链接

> [!TIP]
> 各线路内容相同，**GitHub Raw** 与 **jsDelivr CDN** 为主用地址，任选其一即可；无法访问时，展开「备用线路」切换。Fastly / GCore / Cloudflare 为 jsDelivr 的其它 CDN 节点，jsDelivr 整体不可用时可使用 GHProxy。CDN 有缓存，文件更新后可能需要一段时间才会同步。

| 线路 | 用途 | 说明 |
| --- | --- | --- |
| GitHub Raw | 主用 | GitHub 源站，更新最及时 |
| jsDelivr CDN | 主用 | jsDelivr 默认节点 |
| Fastly | 备用 | jsDelivr 的 Fastly 节点 |
| GCore | 备用 | jsDelivr 的 G-Core 节点 |
| Cloudflare | 备用 | jsDelivr 的 Cloudflare 节点 |
| GHProxy | 备用 | 第三方 GitHub 代理，稳定性无保证 |

### 📄 Meitu_AdBlock.snippet

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/Meitu/Meitu_AdBlock.snippet
```

</details>
