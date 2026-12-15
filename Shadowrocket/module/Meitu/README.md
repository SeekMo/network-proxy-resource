# Meitu_AdBlock

> **美图秀秀去广告**
>
> 拦截美图秀秀的自建广告平台 AdUI、穿山甲与阿里汇川广告 SDK 及统计上报。只拦截广告域名，不拦截 meitu.com 主域，无需 MITM。

## 模块信息

| 项目 | 内容 |
| --- | --- |
| 名称 | 美图秀秀去广告 |
| 图标 | <img src="../../../image/collection_01/app/Meitu.png" alt="美图秀秀去广告" width="48" height="48"> |
| 类型 | Shadowrocket 模块 |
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

## Shadowrocket

### 模块文件

| 文件 | 条目数(条) |
| --- | --- |
| [Meitu_AdBlock.module](./Meitu_AdBlock.module) | 8 |

### 使用说明

**一键安装**

在装有 Shadowrocket 的 iPhone / iPad 上复制下方地址，粘贴到 Safari 地址栏打开，按提示跳转到 Shadowrocket 即可安装：

```
shadowrocket://install?module=https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

> [!NOTE]
> GitHub 不会把 `shadowrocket://` 这类自定义协议渲染成可点击的链接，需要复制后在 Safari 中打开。

**手动安装**

打开 Shadowrocket →「配置」→「模块」→ 右上角「+」，粘贴下方任一模块链接后保存，并确认已启用：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

### 注意事项

- 使用域名规则拦截，无需开启 MITM，也无需安装证书。
- 未拦截 `meitu.com` 主域：美图的账号、配置、编辑等正常功能都在该主域下，拦截会导致 App 功能异常。
- 开启后，其它 App 中的穿山甲（`tatstm.com`）广告也会被拦截；UC 浏览器信息流中来自 `uczzd.cn` 的图片可能无法加载，不需要时可关闭。
- 如仍有广告未被拦截，可在客户端中抓包，找到对应的广告域名后补充。

## 模块链接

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

### 📄 Meitu_AdBlock.module

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Shadowrocket/module/Meitu/Meitu_AdBlock.module
```

</details>
