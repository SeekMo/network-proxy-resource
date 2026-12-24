# collection

> **应用图标合集**
>
> 整理自 [BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules/tree/main/Icons/AppIcons) 的应用图标，以 App 原版彩色图标为主，不分风格。可通过图标订阅 JSON 批量导入代理客户端，也可单独引用某个图标。

## 集合信息

| 来源 | 风格 | 尺寸 | 格式 | 数量(个) |
| --- | --- | --- | --- | --- |
| [Icons/AppIcons](https://github.com/BOBOLAOSHIV587/Rules/tree/main/Icons/AppIcons) | App 原版彩色图标，多数带圆角底板 | 256 × 256 | PNG | 363 |
| 本仓库自制 | 彩色渐变，透明背景 | 256 × 256 | PNG | 6 |

## 分类统计

| 目录 | 数量(个) | 说明 | 图标订阅 |
| --- | --- | --- | --- |
| 全部图标 | 369 | 以下所有分类 | [collection_all.json](./collection_all.json) |
| [app/](./app/) | 343 | 应用与服务图标，如 Spotify、DeepSeek、Shadowrocket、运营商 | [collection_app.json](./collection_app.json) |
| [option/](./option/) | 14 | 功能图标，如 BoxSetting、FaceID_Black、GitToCDN、BankA_Gold | [collection_option.json](./collection_option.json) |
| [website/](./website/) | 9 | 网站类图标，如 Wikipedia、Scamalytics | [collection_website.json](./collection_website.json) |
| [other/](./other/) | 3 | 未归入其它分类的图标，如 Sticker、Limbo | [collection_other.json](./collection_other.json) |

## 使用说明

**批量导入**

在支持图标订阅（图标库）的客户端中，进入策略组的图标选择页面，添加下方订阅链接，即可从导入的图标中直接选用。只需要某一类时用对应分类的 JSON，列表更短、查找更方便。

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection/collection_all.json
```

GitHub Raw 无法访问时，可改用 jsDelivr CDN 地址：

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/image/collection/collection_all.json
```

**单独引用**

不支持图标订阅的客户端，或模块、插件、重写、覆写的文件头中，直接填写单个图标的地址：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/collection/app/Spotify.png
```

各客户端的写法见 [Qure 的使用说明](../Qure/README.md#使用说明)。

> [!NOTE]
> 地址区分大小写，需与文件名完全一致。新增或删除图标后，运行 `python3 01_basic-files/gen/gen_icon_json.py collection` 重新生成订阅 JSON，并同步更新本页的数量。

## 来源与版权

- 图标来自 [BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules)，该仓库采用 [MIT 许可](https://github.com/BOBOLAOSHIV587/Rules/blob/main/LICENSE)，Copyright (c) 2025 波波老师V587。
- 与上游相比，本仓库重新分类，去掉了重复图标，同一应用有多个样式时统一从 `_01` 开始编号，并统一为 256 × 256 的 PNG。
- `option/` 中的 6 个银行图标由本仓库自制，不是上游原图：`BankA` 为三根立柱的银行建筑，`BankB` 在立柱中间加入「¥」，`_Gold`、`_Red`、`_Blue` 依次为金色、红色、蓝色。
- 其余图标版权归原作者及对应品牌所有，本仓库仅收集整理，供学习交流与个人使用，请勿用于商业用途。
