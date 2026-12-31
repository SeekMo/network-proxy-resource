#!/usr/bin/env python3
"""生成仓库根目录的 README.md：汇总所有分流规则与模块 / 插件 / 重写 / 覆写。

规则与模块的条目数分别复用 gen_readme.py、gen_module_readme.py 的解析结果，
每个单元格链接到对应客户端目录下的 README。新增或修改规则、模块后重新运行即可。

「特别感谢」自动汇总：meta_rules.json 各规则的 sources（标了 "thanks": false 的不列）、
各模块文件头的 #!reference，以及下方 ICON_THANKS 中的图标来源。

用法：
  python3 01_basic-files/gen/gen_root_readme.py
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_readme import CLIENTS, META_FILE, MIRRORS, REPO, ROOT, SRC, all_rule_names, collect, source_name  # noqa: E402
from gen_module_readme import KINDS, ModuleFile, icon_src, install_links, locate, rel_dir  # noqa: E402

ORDER = ["Shadowrocket", "QuantumultX", "Loon", "Stash", "Egern"]
assert sorted(ORDER) == sorted(CLIENTS) == sorted(KINDS)

# image/ 下各图标集合的来源（集合没有元数据文件，在此登记）
ICON_THANKS = [
    "[Koolson/Qure](https://github.com/Koolson/Qure)",
    "[BOBOLAOSHIV587/Rules](https://github.com/BOBOLAOSHIV587/Rules)",
]

DISCLAIMER = [
    "- 本仓库的规则、模块、脚本与图标仅供学习研究与个人使用，不保证其合法性、准确性、完整性与有效性，请自行判断是否使用。",
    "- 本仓库只收录分流规则以及去广告、去追踪等用途的资源，不提供解锁会员、绕过付费等破解内容。请勿将任何内容用于商业或非法用途，由此产生的后果由使用者自行承担。",
    "- 使用本仓库资源导致的任何直接或间接损失（包括但不限于隐私泄露、账号异常、数据丢失），本仓库概不负责。",
    "- 部分内容参考或整理自「特别感谢」中列出的项目，版权归原作者所有。图标的版权归原作者及对应品牌所有，本仓库仅收集整理，用于代理客户端中的策略组与模块展示。",
    "- 如认为本仓库的内容侵犯了您的权利，请通过 [Issue](https://github.com/{repo}/issues) 联系并提供相关证明，核实后将及时删除。",
]


def github_link(url):
    """GitHub 地址（含 blob / tree 路径）转为仓库主页链接；非 GitHub 地址返回 None。"""
    m = re.match(r"https?://github\.com/([^/]+)/([^/#?]+)", url)
    return f"[{m.group(1)}/{m.group(2)}](https://github.com/{m.group(1)}/{m.group(2)})" if m else None


def unique(items):
    seen, out = set(), []
    for it in items:
        if it and it not in seen:
            seen.add(it)
            out.append(it)
    return out


def thanks(rules, modules):
    with open(META_FILE, encoding="utf-8") as fh:
        meta = json.load(fh)
    rule_src = unique(source_name(s) for n in rules for s in meta.get(n, {}).get("sources", [])
                      if s.get("thanks", True))
    mod_src = []
    for n in sorted(modules):
        for c in ORDER:
            app = modules[n].get(c)
            if app:
                mf = ModuleFile(c, os.path.join(ROOT, rel_dir(c, app), f"{n}.{KINDS[c][1]}"))
                ref = mf.info.get("reference")
                if ref:
                    mod_src.append(github_link(ref) or f"<{ref}>")
    mod_src = unique(mod_src)
    lines = ["## 特别感谢", "", "本仓库的规则、模块与图标参考或整理自以下项目，感谢各位作者的分享！", ""]
    for label, items in (("分流规则", rule_src), ("模块 / 插件 / 重写 / 覆写", mod_src), ("图标", ICON_THANKS)):
        if items:
            lines.append(f"- **{label}**：" + " · ".join(items))
    return lines + [""]


def rule_cell(client, name):
    found = collect(client, name)
    if not found:
        return "—"
    rf, stat = found
    total = sum(rf[f].total for f in stat)
    return f"[{total} 条](./{client}/rules/{name}/README.md)"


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
        "> 网络代理客户端的资源仓库，为 Shadowrocket、QuantumultX、Loon、Stash、Egern 提供分流规则，"
        "以及模块、插件、重写、覆写等资源。所有资源均为各客户端的原生格式，可直接远程引用。",
        "",
        "## 支持的客户端",
        "",
        "| 客户端 | 分流规则 | 模块类资源 |",
        "| --- | --- | --- |",
    ]
    parts += [f"| {c} | `{c}/rules/` | {KINDS[c][2]}：`{c}/{KINDS[c][0]}/`（`.{KINDS[c][1]}`） |" for c in ORDER]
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
        parts += ["点击条目数可查看该客户端的说明与引用链接。QuantumultX、Stash、Egern 可点击「一键安装」直接添加。"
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
        "<客户端>/rules/<规则名>/         分流规则文件 + README.md",
        "<客户端>/rules/AI/<厂商>/        AI 细分规则（由 AI 规则按厂商拆分生成）",
        "Shadowrocket/module/<应用>/      Shadowrocket 模块 <模块名>.module",
        "QuantumultX/rewrite/<应用>/      QuantumultX 重写 <模块名>.snippet",
        "Loon/plugin/<应用>/              Loon 插件 <模块名>.lpx",
        "Stash/override/<应用>/           Stash 覆写 <模块名>.stoverride",
        "Egern/module/<应用>/             Egern 模块 <模块名>.yaml",
        "common-js/<应用>/                模块、插件、重写、覆写共用的 JS 脚本",
        "image/<集合>/<风格>/             图标等图片资源，按来源与风格分组（见 image/README.md）",
        "01_basic-files/                  规则文件与 README 生成脚本、元数据（见 01_basic-files/README.md）",
        "```",
        "",
        "## 说明",
        "",
        "- 同一规则或模块在五个客户端中使用相同的名称，条目保持一致。Stash 的 `domain` / `ipcidr` 规则集无法表达 `DOMAIN-KEYWORD` 等类型，这类条目只出现在其它四个客户端。",
        f"- 问题反馈与建议请提交 [Issue](https://github.com/{REPO}/issues)。",
        "",
    ]
    parts += thanks(rules, modules)
    parts += ["## 免责声明", ""] + [ln.format(repo=REPO) for ln in DISCLAIMER]
    content = "\n".join(parts).rstrip("\n") + "\n"
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"[完成] README.md（分流规则 {len(rules)} 个，模块 {len(modules)} 个）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
