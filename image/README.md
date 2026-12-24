# image

> **图片资源**
>
> 存放本仓库模块、插件、重写、覆写及客户端配置中引用的图标。按来源分为不同集合，每个集合一个目录，集合内再按风格分目录存放，即 `image/<集合>/<风格>/<分类>/`。不分风格的集合省略风格这一层，即 `image/<集合>/<分类>/`。

## 集合一览

点击集合名称可查看该集合的风格目录、分类统计、图标订阅与使用说明。

| 集合 | 来源 | 风格 |
| --- | --- | --- |
| <img src="./Qure/Qure.png" alt="Qure" width="24" height="24"> [Qure](./Qure/README.md) | [Koolson/Qure](https://github.com/Koolson/Qure) | 彩色、深灰色、白色、浅灰色 |
| <img src="./collection/other/Sticker.png" alt="collection" width="24" height="24"> [collection](./collection/README.md) | [BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules/tree/main/Icons/AppIcons) | App 原版彩色图标，不分风格 |

## 命名约定

- 文件名用英文、首字母大写的驼峰写法，与模块的应用目录同名，如 `YouTube.png` 对应 `YouTube/`。`iCloud`、`iQIYI` 等品牌名保留原有写法。
- 同一应用有多个样式时，所有样式都带编号，从 `_01` 开始，如 `TikTok_01.png`、`TikTok_02.png`，不保留无编号的 `TikTok.png`。只有一个样式时不加编号，以后新增第二个样式时，把原图标改为 `_01`，并同步修改引用它的链接。按颜色等特征区分的，也可以用特征作后缀，如 `BankA_Gold.png`。
- 同一集合的不同风格使用相同的分类与文件名，切换风格时只需替换路径中的风格目录名。
- 新增图标时先确认其来源、样式与尺寸是否与已有风格一致：一致就放进对应的分类目录，同一来源的新风格新建风格目录，并更新该集合的 README.md。新的来源则新建集合目录，编写该集合的 README.md，并在本页「集合一览」中补充一行。
- 每种风格都提供图标订阅 JSON，新增或删除图标后运行 `python3 01_basic-files/gen/gen_icon_json.py` 重新生成。
