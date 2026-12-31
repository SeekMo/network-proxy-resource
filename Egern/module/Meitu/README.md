# Meitu_AdBlock

> **美图秀秀去广告**
>
> 拦截美图秀秀的自建广告平台 AdUI、穿山甲与阿里汇川广告 SDK 及统计上报。只拦截广告域名，不拦截 meitu.com 主域，无需 MITM。

## 模块信息

| 项目 | 内容 |
| --- | --- |
| 名称 | 美图秀秀去广告 |
| 图标 | <img src="../../../image/Qure/color/app/Meitu_01.png" alt="美图秀秀去广告" width="48" height="48"> |
| 最后更新时间 | `2026-12-31` |
| 需要 MITM | 否 |
| 参考来源 | [xxxjacc/SurgeModule · MeiTu-AdBlock.sgmodule](https://github.com/xxxjacc/SurgeModule/blob/main/MeiTu-AdBlock.sgmodule) |

## 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 美图自建广告平台 AdUI | 2 | 广告下发、曝光与点击上报 |
| 穿山甲（字节）广告 SDK | 2 | 竞价策略、广告配置、曝光上报与归因跳转 |
| 阿里汇川（神马）广告 SDK | 2 | 广告素材与落地页监测 |
| 美图统计上报 | 2 | App 使用数据与行为统计 |

## Egern

### 模块文件

| 文件 | 条目数(条) |
| --- | --- |
| [Meitu_AdBlock.yaml](./Meitu_AdBlock.yaml) | 8 |

### 使用说明

**一键安装**

在装有 Egern 的设备上点击 [安装到 Egern](https://egernapp.com/modules/new?name=%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FMeitu%2FMeitu_AdBlock.yaml)，按提示跳转到 Egern 即可安装（[URL Scheme 官方说明](https://egernapp.com/zh-CN/docs/url-scheme)）。若点击后打开的是网页而不是 Egern，可复制下方地址在 Safari 中打开：

```
egern:/modules/new?name=%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A&url=https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FEgern%2Fmodule%2FMeitu%2FMeitu_AdBlock.yaml
```

**手动安装**

打开 Egern →「工具」→「模块」，添加下方任一模块链接，或写入配置文件的 `modules` 段：

```yaml
modules:
  - name: 美图秀秀去广告
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/module/Meitu/Meitu_AdBlock.yaml
    update_interval: 86400
    enabled: true
```

### 注意事项

- 使用域名规则拦截，无需开启 MITM，也无需安装证书。
- 未拦截 `meitu.com` 主域：美图的账号、配置、编辑等正常功能都在该主域下，拦截会导致 App 功能异常。
- 开启后，其它 App 中的穿山甲（`tatstm.com`）广告也会被拦截。UC 浏览器信息流中来自 `uczzd.cn` 的图片可能无法加载，不需要时可关闭。
- 如仍有广告未被拦截，可在客户端中抓包，找到对应的广告域名后补充。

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

### 📄 Meitu_AdBlock.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/module/Meitu/Meitu_AdBlock.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/Meitu/Meitu_AdBlock.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/Meitu/Meitu_AdBlock.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/Meitu/Meitu_AdBlock.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Egern/module/Meitu/Meitu_AdBlock.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Egern/module/Meitu/Meitu_AdBlock.yaml
```

</details>
