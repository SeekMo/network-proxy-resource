#!/usr/bin/env python3
"""为 image/<集合>/<风格>/ 生成图标订阅 JSON，供代理客户端批量导入。

每种风格在自己的目录下生成（以 Qure 集合的 color 风格为例）：
  Qure_color_all.json          该风格的全部图标
  Qure_color_<分类>.json       每个分类目录一份（如 app、option、region、website）
不分风格的集合（分类目录直接放在 image/<集合>/ 下，如 collection）在集合目录下生成 <集合>_all.json 与 <集合>_<分类>.json。
分类目录下的子目录（如 region/map）并入所属分类；没有图标的分类目录不生成文件；全集中同名图标只保留一个。
重新生成时，图标已全部移除的分类会删除对应的旧 JSON。
格式与 Koolson/Qure、luestr/IconResource 的图标订阅相同：{"name", "description", "icons": [{"name", "url"}]}。

用法：
  python3 01_basic-files/gen/gen_icon_json.py                  # 生成所有集合的所有风格
  python3 01_basic-files/gen/gen_icon_json.py Qure             # 只生成指定集合
  python3 01_basic-files/gen/gen_icon_json.py Qure/color       # 只生成指定集合的某种风格
"""
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_readme import ROOT, SRC  # noqa: E402

IMAGE = os.path.join(ROOT, "image")
EXTS = (".png", ".jpg", ".jpeg", ".svg", ".gif")
STYLES = {"color": "彩色", "dark": "深灰色", "iconSet": "白色", "mini": "浅灰色"}
LABELS = {"app": "应用", "option": "选项", "region": "地区", "website": "网站", "other": "其它"}


def icons_in(folder):
    items = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames.sort()
        for fn in sorted(filenames, key=str.lower):
            if fn.lower().endswith(EXTS):
                rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace(os.sep, "/")
                items.append({"name": os.path.splitext(fn)[0], "url": SRC.format(p=rel)})
    return items


def write(path, name, desc, icons):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"name": name, "description": desc, "icons": icons}, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"[完成] {os.path.relpath(path, ROOT)}（{len(icons)} 个）")


def subdirs(path):
    return sorted(d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d)))


def is_flat(coll):
    """集合目录下直接是分类目录（app、option 等）时，表示该集合不分风格。"""
    return any(d in LABELS for d in subdirs(os.path.join(IMAGE, coll)))


def build(coll, style=""):
    base = os.path.join(IMAGE, coll, style) if style else os.path.join(IMAGE, coll)
    prefix = f"{coll}_{style}" if style else coll
    title = f"{coll} {STYLES.get(style, style)}" if style else coll
    total, made = [], {f"{prefix}_all.json"}
    for cat in subdirs(base):
        icons = icons_in(os.path.join(base, cat))
        if not icons:
            continue
        total += icons
        label = LABELS.get(cat, cat)
        made.add(f"{prefix}_{cat}.json")
        write(os.path.join(base, f"{prefix}_{cat}.json"), f"{title} - {label}", f"{label}图标", icons)
    seen, merged = set(), []
    for it in total:  # 不同分类下出现同名图标时，全集中只保留第一个，并提示检查是否重复存放
        if it["name"] in seen:
            print(f"[提示] {os.path.relpath(base, IMAGE)}：图标名 {it['name']} 重复，全集只保留第一个（{it['url']} 未收录）")
            continue
        seen.add(it["name"])
        merged.append(it)
    write(os.path.join(base, f"{prefix}_all.json"), title, "全部图标", merged)
    for fn in os.listdir(base):
        if fn.startswith(f"{prefix}_") and fn.endswith(".json") and fn not in made:
            os.remove(os.path.join(base, fn))
            print(f"[删除] {fn}：该分类已没有图标")


def main(argv):
    for target in argv or subdirs(IMAGE):
        coll, _, style = target.strip("/").partition("/")
        if not os.path.isdir(os.path.join(IMAGE, coll, style)):
            print(f"[跳过] image/{target}/：目录不存在")
            continue
        if is_flat(coll):
            if style:
                print(f"[跳过] image/{target}/：{coll} 不分风格，请只写集合名")
            else:
                build(coll)
            continue
        for st in [style] if style else subdirs(os.path.join(IMAGE, coll)):
            build(coll, st)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
