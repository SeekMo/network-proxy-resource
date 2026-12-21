# image

> **图片资源**
>
> 存放本仓库模块、插件、重写、覆写及客户端配置中引用的图标。同一来源、样式与尺寸基本一致的图标放在同一个 `collection_<序号>/` 目录下。样式或尺寸不同的图标另建 `collection_02/`、`collection_03/` …… 存放，不与已有集合混放。

## 集合一览

点击集合名称可查看该集合的分类统计、图标订阅与使用说明。

| 集合 | 来源 | 风格 | 尺寸 | 数量(个) |
| --- | --- | --- | --- | --- |
| [collection_01](./collection_01/README.md) | [Koolson/Qure](https://github.com/Koolson/Qure/tree/master/IconSet/Color) · IconSet/Color | 彩色 | 144 × 144 | 147 |

## 命名约定

- 文件名用英文、首字母大写的驼峰写法，与模块的应用目录同名，如 `Meitu.png` 对应 `Meitu/Meitu_AdBlock`。
- 同一应用有多个样式时，在名称后加 `_01`、`_02` 区分，如 `TikTok.png`、`TikTok_01.png`。
- 新增图标时先确认其样式与尺寸是否与已有集合一致：一致就放进该集合的对应分类目录，不一致则新建 `collection_<序号>/`，编写该集合的 README.md，并在本页「集合一览」中补充一行。
- 每个集合都提供图标订阅 JSON，新增或删除图标后运行 `python3 01_basic-files/gen/gen_icon_json.py` 重新生成。
