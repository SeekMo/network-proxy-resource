#!/usr/bin/env python3
"""为 image/collection_<序号>/ 生成图标订阅 JSON，供代理客户端批量导入。

每个集合生成：
  collection_<序号>.json              集合内全部图标
  collection_<序号>_<分类>.json       每个分类目录一份（如 app、option、region、website）
分类目录下的子目录（如 region/map）并入所属分类；没有图标的分类目录不生成文件；全集中同名图标只保留一个。
格式与 Koolson/Qure、luestr/IconResource 的图标订阅相同：{"name", "description", "icons": [{"name", "url"}]}。

用法：
  python3 01_basic-files/gen/gen_icon_json.py                  # 生成所有集合
  python3 01_basic-files/gen/gen_icon_json.py collection_01    # 只生成指定集合
"""
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_readme import ROOT, SRC  # noqa: E402

IMAGE = os.path.join(ROOT, "image")
EXTS = (".png", ".jpg", ".jpeg", ".svg", ".gif")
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


def build(coll):
    base = os.path.join(IMAGE, coll)
    title = coll.replace("collection_", "Collection ")
    total = []
    for cat in sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))):
        icons = icons_in(os.path.join(base, cat))
        if not icons:
            continue
        total += icons
        label = LABELS.get(cat, cat)
        write(os.path.join(base, f"{coll}_{cat}.json"), f"{title} - {label}", f"{label}图标", icons)
    seen, merged = set(), []
    for it in total:  # 不同分类下出现同名图标时，全集中只保留第一个，并提示检查是否重复存放
        if it["name"] in seen:
            print(f"[提示] {coll}：图标名 {it['name']} 重复，全集只保留第一个（{it['url']} 未收录）")
            continue
        seen.add(it["name"])
        merged.append(it)
    write(os.path.join(base, f"{coll}.json"), title, "全部图标", merged)


def main(argv):
    colls = argv or sorted(d for d in os.listdir(IMAGE) if d.startswith("collection_")
                           and os.path.isdir(os.path.join(IMAGE, d)))
    for c in colls:
        if not os.path.isdir(os.path.join(IMAGE, c)):
            print(f"[跳过] image/{c}/：目录不存在")
            continue
        build(c)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
