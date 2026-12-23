# Qure

<p align="center">
  <a href="https://github.com/Koolson/Qure"><img src="./Qure_Logo.png" alt="Qure + Quantumult X" width="600"></a>
</p>

> **Qure 图标集**
>
> 整理自 [Koolson/Qure](https://github.com/Koolson/Qure)，提供彩色、深灰色、白色、浅灰色四种风格，背景透明。可通过图标订阅 JSON 批量导入代理客户端，也可单独引用某个图标。

## 集合信息

| 目录 | 来源 | 风格 | 尺寸 | 数量(个) |
| --- | --- | --- | --- | --- |
| [color/](./color/) | [IconSet/Color](https://github.com/Koolson/Qure/tree/master/IconSet/Color) | 彩色，本仓库默认使用 | 144 × 144 | 148 |
| [dark/](./dark/) | [IconSet/Dark](https://github.com/Koolson/Qure/tree/master/IconSet/Dark) | 深灰色，适合浅色背景 | 108 × 108 | 93 |
| [iconSet/](./iconSet/) | [IconSet](https://github.com/Koolson/Qure/tree/master/IconSet) | 白色，适合深色背景 | 108 × 108 | 95 |
| [mini/](./mini/) | [IconSet/mini](https://github.com/Koolson/Qure/tree/master/IconSet/mini) | 浅灰色，四周留白较多 | 144 × 144 | 101 |

以 `color/` 为基准，其它三种风格只收录 `color/` 中有对应图标的部分，分类与文件名完全一致。切换风格时，把地址中的 `color` 换成 `dark`、`iconSet` 或 `mini` 即可。

> [!NOTE]
> 上游的 Dark、IconSet、mini 没有提供全部图标，如 `ChatGPT`、`Claude`、`Gemini`、`GitHub`、`CryptoCurrency` 只有彩色版本，切换前请先确认对应目录中有该图标。

## 分类统计

| 目录 | color | dark | iconSet | mini | 说明 |
| --- | --- | --- | --- | --- | --- |
| `app/` | 76 | 44 | 44 | 48 | 应用与服务图标，如 YouTube、Telegram、Netflix |
| `option/` | 34 | 29 | 31 | 31 | 策略组与功能图标，如 Proxy、Direct、Reject、AdBlock、Auto |
| `region/` | 25 | 17 | 17 | 18 | 国家与地区旗帜，如 HongKong、Japan、UnitedStates |
| `region/map/` | 6 | 2 | 2 | 3 | 地图图标，如 ChinaMap、UnitedStatesMap |
| `website/` | 7 | 1 | 1 | 1 | 网站类图标，如 CryptoCurrency、Pornhub |

## 图标订阅

每种风格的订阅文件放在各自的目录下，括号内为图标数。

| 内容 | color | dark | iconSet | mini |
| --- | --- | --- | --- | --- |
| 全部图标 | [Qure_color_all.json](./color/Qure_color_all.json)（148） | [Qure_dark_all.json](./dark/Qure_dark_all.json)（93） | [Qure_iconSet_all.json](./iconSet/Qure_iconSet_all.json)（95） | [Qure_mini_all.json](./mini/Qure_mini_all.json)（101） |
| 应用与服务 | [Qure_color_app.json](./color/Qure_color_app.json)（76） | [Qure_dark_app.json](./dark/Qure_dark_app.json)（44） | [Qure_iconSet_app.json](./iconSet/Qure_iconSet_app.json)（44） | [Qure_mini_app.json](./mini/Qure_mini_app.json)（48） |
| 策略组与功能 | [Qure_color_option.json](./color/Qure_color_option.json)（34） | [Qure_dark_option.json](./dark/Qure_dark_option.json)（29） | [Qure_iconSet_option.json](./iconSet/Qure_iconSet_option.json)（31） | [Qure_mini_option.json](./mini/Qure_mini_option.json)（31） |
| 国家与地区 | [Qure_color_region.json](./color/Qure_color_region.json)（31） | [Qure_dark_region.json](./dark/Qure_dark_region.json)（19） | [Qure_iconSet_region.json](./iconSet/Qure_iconSet_region.json)（19） | [Qure_mini_region.json](./mini/Qure_mini_region.json)（21） |
| 网站类 | [Qure_color_website.json](./color/Qure_color_website.json)（7） | [Qure_dark_website.json](./dark/Qure_dark_website.json)（1） | [Qure_iconSet_website.json](./iconSet/Qure_iconSet_website.json)（1） | [Qure_mini_website.json](./mini/Qure_mini_website.json)（1） |

`region` 订阅包含 `region/map/` 中的地图图标。JSON 格式如下：

```json
{
  "name": "Qure 彩色 - 应用",
  "description": "应用图标",
  "icons": [
    { "name": "YouTube", "url": "https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/color/app/YouTube.png" }
  ]
}
```

## 使用说明

**批量导入**

在支持图标订阅（图标库）的客户端中，进入策略组的图标选择页面，添加下方任一订阅链接，即可从导入的图标中直接选用。只需要某一类时用对应分类的 JSON，列表更短、查找更方便。

彩色：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/color/Qure_color_all.json
```

深灰色：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/dark/Qure_dark_all.json
```

白色：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/iconSet/Qure_iconSet_all.json
```

浅灰色：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/mini/Qure_mini_all.json
```

GitHub Raw 无法访问时，可改用 jsDelivr CDN 地址，例如：

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/image/Qure/color/Qure_color_all.json
```

**单独引用**

不支持图标订阅的客户端，或模块、插件、重写、覆写的文件头中，直接填写单个图标的地址：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/color/app/YouTube.png
```

| 客户端 | 写法 |
| --- | --- |
| Shadowrocket | `#!icon=<链接>` |
| QuantumultX | 重写资源中写 `#!icon=<链接>`，添加引用时写 `img-url = <链接>` |
| Loon | `#!icon = <链接>` |
| Stash | `icon: <链接>` |

> [!NOTE]
> 地址区分大小写，需与文件名完全一致。新增或删除图标后，运行 `python3 01_basic-files/gen/gen_icon_json.py Qure` 重新生成订阅 JSON，并同步更新本页的数量。

## 来源与版权

- 图标与本页的 Qure Logo 来自 [Koolson/Qure](https://github.com/Koolson/Qure)，转载请注明出处。
- 图标版权归原作者及对应品牌所有，本仓库仅收集整理，供学习交流与个人使用，请勿用于商业用途。
