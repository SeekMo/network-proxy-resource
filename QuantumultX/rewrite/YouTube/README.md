# YouTube_AdBlock

> **YouTube去广告**
>
> 移除 YouTube 视频贴片广告、首页与搜索信息流广告、Shorts 广告及 Premium 推广入口。只去广告，不解锁后台播放、画中画等会员功能。需要 MITM，并屏蔽 YouTube 的 QUIC。

## 重写信息

| 项目 | 内容 |
| --- | --- |
| 名称 | YouTube去广告 |
| 图标 | <img src="../../../image/collection_01/app/YouTube.png" alt="YouTube去广告" width="48" height="48"> |
| 类型 | QuantumultX 重写 |
| 最后更新时间 | `2026-12-11` |
| 需要 MITM | 是 |
| 参考来源 | [Maasea/sgmodule](https://github.com/Maasea/sgmodule) |

## 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 播放初始化 | 1 | 拒绝 Onesie 预加载请求，让 App 改走可过滤广告的 v1/player 接口 |
| 广告统计 | 3 | 广告曝光、点击与播放质量上报 |
| 响应去广告 | 1 | 删除贴片广告位、信息流与搜索广告、Shorts 广告、Premium 推广入口 |

## QuantumultX

### 重写文件

| 文件 | 条目数(条) |
| --- | --- |
| [YouTube_AdBlock.snippet](./YouTube_AdBlock.snippet) | 5 |

### 使用说明

**一键安装**

在装有 QuantumultX 的 iPhone / iPad 上点击 [安装到 QuantumultX](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FYouTube%2FYouTube_AdBlock.snippet%2C%20tag%3DYouTube%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2Fcollection_01%2Fapp%2FYouTube.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D)，即可添加本重写（[URL Scheme 官方说明](https://github.com/crossutility/Quantumult-X/blob/master/url-scheme.md)）。`add-resource` 只新增资源，不会覆盖已有配置。若点击后打开的是网页而不是 QuantumultX，可复制下方地址在 Safari 中打开：

```
quantumult-x:///add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2Frewrite%2FYouTube%2FYouTube_AdBlock.snippet%2C%20tag%3DYouTube%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2Fimage%2Fcollection_01%2Fapp%2FYouTube.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D
```

**手动安装**

在配置文件的 `[rewrite_remote]` 段中引用：

```ini
[rewrite_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet, tag = YouTube去广告, img-url = https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection_01/app/YouTube.png, update-interval = 604800, opt-parser = false, enabled = true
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
*.googlevideo.com, youtubei.googleapis.com, www.youtube.com, s.youtube.com
```

### 注意事项

- 只移除广告，不解锁后台播放、画中画、下载等 YouTube Premium 功能；Premium 用户本身无广告，无需启用。
- 去广告依赖 MITM 解密 YouTube 的 HTTPS 请求，必须同时屏蔽 YouTube 的 QUIC（UDP），否则 App 会绕过 MITM，广告仍会出现。
- Onesie 预加载请求被拒绝后，App 会改走 `youtubei/v1/player` 接口获取播放信息，首次起播可能略慢。
- 启用后需完全退出 YouTube App（从后台划掉）再打开；已缓存的首页可能仍显示旧的广告卡片，下拉刷新即可。
- 响应体脚本放在本仓库 `common-js/YouTube/YouTube_AdBlock.js`，只处理 iOS 客户端使用的 protobuf 接口，不适用于网页版 YouTube 与 tvOS。
- QuantumultX 的重写资源不能包含分流规则，需自行在配置文件的 `[general]` 段加入 `udp_drop_list = 443` 屏蔽 QUIC。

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

### 📄 YouTube_AdBlock.snippet

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rewrite/YouTube/YouTube_AdBlock.snippet
```

</details>
