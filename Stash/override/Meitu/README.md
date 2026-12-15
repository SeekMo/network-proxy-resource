# Meitu_AdBlock

> **美图秀秀去广告**
>
> 拦截美图秀秀的自建广告平台 AdUI、穿山甲与阿里汇川广告 SDK 及统计上报。只拦截广告域名，不拦截 meitu.com 主域，无需 MITM。

## 覆写信息

| 项目 | 内容 |
| --- | --- |
| 名称 | 美图秀秀去广告 |
| 图标 | <img src="../../../image/collection_01/app/Meitu.png" alt="美图秀秀去广告" width="48" height="48"> |
| 类型 | Stash 覆写 |
| 最后更新时间 | `2026-12-11` |
| 需要 MITM | 否 |
| 参考来源 | [xxxjacc/SurgeModule · MeiTu-AdBlock.sgmodule](https://github.com/xxxjacc/SurgeModule/blob/main/MeiTu-AdBlock.sgmodule) |

## 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 美图自建广告平台 AdUI | 2 | 广告下发、曝光与点击上报 |
| 穿山甲（字节）广告 SDK | 2 | 竞价策略、广告配置、曝光上报与归因跳转 |
| 阿里汇川（神马）广告 SDK | 2 | 广告素材与落地页监测 |
| 美图统计上报 | 2 | App 使用数据与行为统计 |

## Stash

### 覆写文件

| 文件 | 条目数(条) |
| --- | --- |
| [Meitu_AdBlock.stoverride](./Meitu_AdBlock.stoverride) | 8 |

### 使用说明

**一键安装**

在装有 Stash 的设备上点击 [安装到 Stash](https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/Meitu/Meitu_AdBlock.stoverride)，按提示跳转到 Stash 即可安装（[URL Scheme 官方说明](https://stash.wiki/faq/url-schema)）。也可以复制下方任一地址，在 Safari 中打开：

```
https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

```
stash://install-override?url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FStash%2Foverride%2FMeitu%2FMeitu_AdBlock.stoverride
```

**手动安装**

在 Stash 的「覆写」页面中安装覆写，粘贴下方任一覆写链接，并确认已启用：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

覆写中的 `rules` 会插入到主配置规则的前面，优先匹配。

### 注意事项

- 使用域名规则拦截，无需开启 MITM，也无需安装证书。
- 未拦截 `meitu.com` 主域：美图的账号、配置、编辑等正常功能都在该主域下，拦截会导致 App 功能异常。
- 开启后，其它 App 中的穿山甲（`tatstm.com`）广告也会被拦截；UC 浏览器信息流中来自 `uczzd.cn` 的图片可能无法加载，不需要时可关闭。
- 如仍有广告未被拦截，可在客户端中抓包，找到对应的广告域名后补充。

## 覆写链接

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

### 📄 Meitu_AdBlock.stoverride

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/override/Meitu/Meitu_AdBlock.stoverride
```

</details>
