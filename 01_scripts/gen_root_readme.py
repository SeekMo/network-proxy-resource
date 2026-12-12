#!/usr/bin/env python3
"""生成仓库根目录的 README.md：汇总所有分流规则与模块 / 插件 / 重写 / 覆写。

规则与模块的条目数分别复用 gen_readme.py、gen_module_readme.py 的解析结果，
每个单元格链接到对应客户端目录下的 README。新增或修改规则、模块后重新运行即可。

用法：
  python3 01_scripts/gen_root_readme.py
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_readme import CLIENTS, MIRRORS, REPO, ROOT, SRC, all_rule_names, collect  # noqa: E402
from gen_module_readme import KINDS, ModuleFile, icon_src, install_links, locate, rel_dir  # noqa: E402

ORDER = ["Shadowrocket", "QuantumultX", "Loon", "Stash"]
assert sorted(ORDER) == sorted(CLIENTS) == sorted(KINDS)


def rule_cell(client, name):
    found = collect(client, name)
    if not found:
        return "—"
    rf, stat = found
    total = sum(rf[f].total for f in stat)
    return f"[{total} 条](./{client}/Rules/{name}/README.md)"


def module_cell(client, name, app):
    if app is None:
        return "—", None
    rel = f"{rel_dir(client, app)}/{name}.{KINDS[client][1]}"
    mf = ModuleFile(client, os.path.join(ROOT, rel))
    mitm = "（需 MITM）" if mf.hostnames else ""
    readme = f"./{rel_dir(client, app)}/README.md"
    click, _ = install_links(client, name, mf, SRC.format(p=rel))
    # Shadowrocket / Loon 只有自定义协议，GitHub 上无法点击，改为跳到 README 的使用说明
    install = f"[一键安装]({click})" if click else f"[安装说明]({readme}#使用说明)"
    return f"[{mf.total} 条]({readme}){mitm}<br>{install}", mf


def main():
    rules = all_rule_names()
    modules, _ = locate()
    head = "| 名称 | " + " | ".join(ORDER) + " |"
    sep = "| --- | " + " | ".join("---" for _ in ORDER) + " |"

    parts = [
        "# network-proxy-resource",
        "",
        "> 网络代理客户端的资源仓库，为 Shadowrocket、QuantumultX、Loon、Stash 提供分流规则，"
        "以及模块、插件、重写、覆写等资源。所有资源均为各客户端的原生格式，可直接远程引用。",
        "",
        "## 支持的客户端",
        "",
        "| 客户端 | 分流规则 | 模块类资源 |",
        "| --- | --- | --- |",
    ]
    parts += [f"| {c} | `{c}/Rules/` | {KINDS[c][2]}：`{c}/{KINDS[c][0]}/`（`.{KINDS[c][1]}`） |" for c in ORDER]
    parts.append("")

    parts += ["## 分流规则", ""]
    if rules:
        parts += ["点击条目数可查看该客户端的规则说明、使用方法与引用链接。", "", head, sep]
        parts += [f"| {n} | " + " | ".join(rule_cell(c, n) for c in ORDER) + " |" for n in rules]
    else:
        parts.append("暂无。")
    parts.append("")

    parts += ["## 模块 / 插件 / 重写 / 覆写", ""]
    if modules:
        parts += ["点击条目数可查看该客户端的说明与引用链接。QuantumultX、Stash 可点击「一键安装」直接添加；"
                  "Shadowrocket、Loon 的一键安装地址为自定义协议，GitHub 上无法点击，请进入「安装说明」复制后在 Safari 中打开。", "",
                  "| 图标 | 名称 | 说明 | " + " | ".join(ORDER) + " |",
                  "| :---: | --- | --- | " + " | ".join("---" for _ in ORDER) + " |"]
        for n in modules:
            cells, title, icon = [], "", ""
            for c in ORDER:
                cell, mf = module_cell(c, n, modules[n].get(c))
                cells.append(cell)
                if mf and not title:
                    title = mf.info.get("name", "")
                if mf and not icon and mf.info.get("icon"):
                    src = icon_src(mf.info["icon"], ROOT)
                    src = src if "://" in src else f"./{src}"
                    icon = f'<img src="{src}" alt="{title or n}" width="32" height="32">'
            parts.append(f"| {icon or '—'} | {n} | {title} | " + " | ".join(cells) + " |")
    else:
        parts.append("暂无。")
    parts.append("")

    branch_tpl = MIRRORS[0][3]
    parts += [
        "## 引用方式",
        "",
        "所有资源都可以通过以下地址远程引用，`<路径>` 为文件在仓库中的路径。各资源 README 中列出了完整链接与备用线路。",
        "",
        "| 线路 | 用途 | 地址格式 |",
        "| --- | --- | --- |",
    ]
    parts += [f"| {lb} | {role} | `{tpl.format(p='<路径>')}` |" for lb, role, _, tpl in MIRRORS]
    parts += [
        "",
        "## 目录结构",
        "",
        "```",
        "<客户端>/Rules/<规则名>/         分流规则文件 + README.md",
        "Shadowrocket/Module/<应用>/      Shadowrocket 模块 <模块名>.module",
        "QuantumultX/Rewrite/<应用>/      QuantumultX 重写 <模块名>.snippet",
        "Loon/Plugin/<应用>/              Loon 插件 <模块名>.lpx",
        "Stash/Override/<应用>/           Stash 覆写 <模块名>.stoverride",
        "CommonJS/<应用>/                 模块、插件、重写、覆写共用的 JS 脚本",
        "Icon/<应用>/                     模块、插件、重写、覆写中引用的图标",
        "01_scripts/                      README 生成脚本",
        "```",
        "",
        "## 说明",
        "",
        "- 同一规则或模块在四个客户端中使用相同的名称，条目保持一致；Stash 的 `domain` / `ipcidr` 规则集无法表达 `DOMAIN-KEYWORD` 等类型，这类条目只出现在其它三个客户端。",
        "- 本仓库只收录分流规则以及去广告、去追踪等用途的资源，不提供解锁会员、绕过付费等破解内容。",
        f"- 问题反馈与建议请提交 [Issue](https://github.com/{REPO}/issues)。",
    ]
    content = "\n".join(parts).rstrip("\n") + "\n"
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"[完成] README.md（分流规则 {len(rules)} 个，模块 {len(modules)} 个）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
