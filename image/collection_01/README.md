# collection_01

> **彩色图标集**
>
> 整理自 Koolson/Qure 的 IconSet/Color，彩色圆角图标，样式与尺寸基本一致。可通过图标订阅 JSON 批量导入代理客户端，也可单独引用某个图标。

## 集合信息

| 项目 | 内容 |
| --- | --- |
| 来源 | [Koolson/Qure · IconSet/Color](https://github.com/Koolson/Qure/tree/master/IconSet/Color) |
| 风格 | 彩色圆角图标，透明背景 |
| 格式 | PNG |
| 主要尺寸 | 144 × 144（137 个） |
| 整理范围 | 只整理了 Color 目录；同项目的 [Dark](https://github.com/Koolson/Qure/tree/master/IconSet/Dark) 与 [mini](https://github.com/Koolson/Qure/tree/master/IconSet/mini) 目录暂未整理 |

## 分类统计

| 目录 | 数量(个) | 说明 |
| --- | --- | --- |
| [app/](./app/) | 76 | 应用与服务图标，如 YouTube、Telegram、ChatGPT、Meitu |
| [option/](./option/) | 34 | 策略组与功能图标，如 Proxy、Direct、Reject、AdBlock、Auto |
| [region/](./region/) | 24 | 国家与地区旗帜，如 HongKong、Japan、UnitedStates |
| [region/Map/](./region/Map/) | 6 | 地图图标，如 WorldMap、AsiaMap、ChinaMap |
| [website/](./website/) | 7 | 网站类图标，如 CryptoCurrency |

## 尺寸例外

以下图标与集合主要尺寸不同，客户端中会自动缩放显示，一般不影响使用：

| 尺寸 | 图标 |
| --- | --- |
| 1024 × 1024 | `app/AppStoreAPI.png`、`app/AppleProxy.png` |
| 400 × 400 | `app/Gaode.png` |
| 120 × 120 | `app/GoogleVoice.png` |
| 108 × 108 | `app/Bing.png`、`app/Bitcloud.png`、`app/ChatGPT_01.png`、`app/HBO.png`、`app/Netease.png`、`app/TwitterX.png` |

## 图标订阅

| 文件 | 图标数(个) | 内容 |
| --- | --- | --- |
| [collection_01.json](./collection_01.json) | 147 | 全部图标 |
| [collection_01_app.json](./collection_01_app.json) | 76 | `app/` 应用与服务 |
| [collection_01_option.json](./collection_01_option.json) | 34 | `option/` 策略组与功能 |
| [collection_01_region.json](./collection_01_region.json) | 30 | `region/` 国家与地区旗帜，含 `region/Map/` 地图 |
| [collection_01_website.json](./collection_01_website.json) | 7 | `website/` 网站类 |

JSON格式如下：

```json
{
  "name": "Collection 01 - 应用",
  "description": "应用图标",
  "icons": [
    { "name": "YouTube", "url": "https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection_01/app/YouTube.png" }
  ]
}
```

## 使用说明

**批量导入**

在支持图标订阅（图标库）的客户端中，进入策略组的图标选择页面，添加下方任一订阅链接，即可从导入的图标中直接选用。需要全部图标时用 `collection_01.json`，只需要某一类时用对应分类的 JSON，列表更短、查找更方便：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection_01/collection_01.json
```

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection_01/collection_01_app.json
```

GitHub Raw 无法访问时，可改用 jsDelivr CDN 地址，例如：

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/image/collection_01/collection_01.json
```

**单独引用**

不支持图标订阅的客户端，或模块、插件、重写、覆写的文件头中，直接填写单个图标的地址：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection_01/app/YouTube.png
```

| 客户端 | 写法 |
| --- | --- |
| Shadowrocket | `#!icon=<链接>` |
| QuantumultX | 重写资源中写 `#!icon=<链接>`，添加引用时写 `img-url = <链接>` |
| Loon | `#!icon = <链接>` |
| Stash | `icon: <链接>` |

> [!NOTE]
> 地址区分大小写，需与文件名完全一致。新增或删除图标后，运行 `python3 01_scripts/gen_icon_json.py collection_01` 重新生成订阅 JSON，并同步更新本页的统计。
