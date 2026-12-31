#!/usr/bin/env python3
"""批量生成各客户端模块 / 插件 / 重写 / 覆写目录下的 README.md。

目录约定（<应用> 为按应用分组的目录，如 Meitu；<模块名> 取自文件名，如 Meitu_AdBlock）：
  Shadowrocket/module/<应用>/<模块名>.module
  Loon/plugin/<应用>/<模块名>.lpx
  QuantumultX/rewrite/<应用>/<模块名>.snippet
  Stash/override/<应用>/<模块名>.stoverride
  Egern/module/<应用>/<模块名>.yaml
每个 <应用> 目录目前只能放一个模块（README.md 一个目录只有一份），放了多个时会报错跳过。

名称、简介、更新时间、参考来源取自文件头（#!name / #!desc / #!date / #!reference，
Stash 为 name / desc / date 与注释行 #!reference:，Egern 为 name / description 与注释行 #!date: / #!reference:）；条目总数、分组、MITM 域名从文件解析。
分组取条目上方的注释，写成「# 分组名：说明」时会拆成分类与说明两列。
01_basic-files/meta/meta_modules.json 中可选的 notes.common / notes.<客户端> 会追加到「注意事项」。

用法：
  python3 01_basic-files/gen/gen_module_readme.py                   # 生成所有模块
  python3 01_basic-files/gen/gen_module_readme.py Meitu_AdBlock ... # 只生成指定模块（也可写应用目录名，如 Meitu）
"""
import json
import os
import re
import sys
from urllib.parse import quote
from collections import Counter, OrderedDict

sys.dont_write_bytecode = True  # 复用 gen_readme 时不生成 __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_readme import BACKUP, MIRROR_TIP, MIRRORS, PRIMARY, ROOT, SRC  # noqa: E402

META_FILE = os.path.join(ROOT, "01_basic-files", "meta", "meta_modules.json")

# 客户端: (目录, 扩展名, 叫法)
KINDS = OrderedDict([
    ("Shadowrocket", ("module", "module", "模块")),
    ("QuantumultX", ("rewrite", "snippet", "重写")),
    ("Loon", ("plugin", "lpx", "插件")),
    ("Stash", ("override", "stoverride", "覆写")),
    ("Egern", ("module", "yaml", "模块")),
])
TIP = MIRROR_TIP.replace("规则更新后", "文件更新后")

# Shadowrocket / Loon 中会统计条目的段落
COUNTED_SECTIONS = {"rule", "url rewrite", "rewrite", "script", "header rewrite", "body rewrite", "map local"}


# ---------------------------------------------------------------- 解析

class ModuleFile:
    def __init__(self, client, path):
        self.client = client
        self.path = path
        self.name = os.path.basename(path)
        self.info = {}
        self.types = Counter()
        self.groups = OrderedDict()   # 分组名 -> [数量, 说明]
        self.hostnames = []
        self._parse()

    @property
    def total(self):
        return sum(self.types.values())

    def _group(self, comment):
        if comment is None:
            return
        name, _, desc = comment.partition("：")
        g = self.groups.setdefault(name.strip(), [0, desc.strip()])
        g[0] += 1

    @staticmethod
    def _hosts(text):
        text = re.sub(r"%(APPEND|INSERT)%", "", text)
        return [h.strip() for h in text.split(",") if h.strip()]

    def _parse(self):
        with open(self.path, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        parse = {"Stash": self._parse_stash, "Egern": self._parse_egern, "QuantumultX": self._parse_qx}.get(self.client, self._parse_ini)
        parse(lines)

    def _header(self, s):
        m = re.match(r"#!\s*([\w-]+)\s*[=:]\s*(.*)$", s)
        if m:
            self.info.setdefault(m.group(1).lower(), m.group(2).strip())
            return True
        return False

    def _parse_ini(self, lines):
        """Shadowrocket .module / Loon .lpx"""
        section, comment = None, None
        for line in lines:
            s = line.strip()
            if not s or self._header(s):
                continue
            m = re.match(r"\[(.+)\]$", s)
            if m:
                section, comment = m.group(1).strip().lower(), None
                continue
            if s.startswith(("#", ";", "//")):
                comment = s.lstrip("#;/ ").strip()
                continue
            if section == "mitm":
                k, _, v = s.partition("=")
                if k.strip().lower() == "hostname":
                    self.hostnames += self._hosts(v)
                continue
            if section not in COUNTED_SECTIONS:
                continue
            if section == "rule":
                t = s.split(",", 1)[0].strip().upper()
            elif section == "script":
                m = re.search(r"type\s*=\s*([\w-]+)", s) or re.match(r"([\w-]+)\s", s)
                t = f"脚本 {m.group(1)}" if m else "脚本"
            else:
                parts = s.split()
                t = f"重写 {parts[-1] if len(parts) > 1 else ''}".strip()
            self.types[t] += 1
            self._group(comment)

    def _parse_qx(self, lines):
        comment = None
        for line in lines:
            s = line.strip()
            if not s or self._header(s):
                continue
            if s.startswith(("#", ";")):
                comment = s.lstrip("#; ").strip()
                continue
            k, _, v = s.partition("=")
            if k.strip().lower() == "hostname":
                self.hostnames += self._hosts(v)
                continue
            m = re.search(r"\surl\s+([\w-]+)", s)
            if not m:
                continue
            act = m.group(1)
            t = f"脚本 {act}" if act.startswith("script") else f"重写 {act}"
            self.types[t] += 1
            self._group(comment)

    def _parse_stash(self, lines):
        import yaml
        with open(self.path, encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        for k in ("name", "desc", "date", "icon"):
            if data.get(k) is not None:
                self.info[k] = str(data[k])
        http = data.get("http") or {}
        self.hostnames = [str(h) for h in http.get("mitm") or []]

        # 逐行解析以保留注释分组；只统计 rules 与 http 下的列表条目
        block, comment = None, None
        for line in lines:
            s = line.strip()
            if not s:
                continue
            if s.startswith("#"):
                if not self._header(s) and line.startswith(" "):
                    comment = s.lstrip("# ").strip()
                continue
            if not line.startswith(" "):
                block, comment = s.split(":", 1)[0], None
                continue
            m = re.match(r"\s{2}([\w-]+):\s*$", line)
            if m and block.split(".")[0] == "http":
                block, comment = f"http.{m.group(1)}", None
                continue
            if not s.startswith("- "):
                continue
            item = s[2:].strip().strip("'\"")
            if block == "rules":
                t = item.split(",", 1)[0].strip().upper()
            elif block == "http.url-rewrite":
                t = f"重写 {item.split()[-1]}"
            elif block == "http.script":
                t = "脚本"
            else:
                continue
            self.types[t] += 1
            self._group(comment)

    def _parse_egern(self, lines):
        import yaml
        with open(self.path, encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        for k, field in (("name", "name"), ("desc", "description"), ("icon", "icon")):
            if data.get(field) is not None:
                self.info[k] = str(data[field])
        self.hostnames = [str(h) for h in (data.get("mitm") or {}).get("hostnames") or []]

        # 逐行解析以保留注释分组；只统计各段的顶层列表条目（缩进 2 格），and 等逻辑规则的子条件不计
        block, comment, idx = None, None, 0
        for line in lines:
            s = line.strip()
            if not s:
                continue
            if s.startswith("#"):
                if not self._header(s) and line.startswith("  #"):
                    comment = s.lstrip("# ").strip()
                continue
            if not line.startswith(" "):
                block, comment, idx = s.split(":", 1)[0], None, 0
                continue
            m = re.match(r"  - (\w+):", line)
            if not m or block not in ("rules", "url_rewrites", "scriptings"):
                continue
            if block == "rules":
                t = {"ip_cidr": "IP-CIDR", "ip_cidr6": "IP-CIDR6"}.get(m.group(1), m.group(1).upper().replace("_", "-"))
            elif block == "url_rewrites":
                t = "重写 " + str(data[block][idx]["location"]).split("//", 1)[-1].strip("/")
            else:
                t = f"脚本 {m.group(1)}"
            idx += 1
            self.types[t] += 1
            self._group(comment)


# ---------------------------------------------------------------- 各客户端

def rel_dir(client, app):
    return f"{client}/{KINDS[client][0]}/{app}"


def link(tpl, client, app, fname):
    return tpl.format(p=f"{rel_dir(client, app)}/{fname}")


def locate():
    """扫描所有客户端，返回 ({模块名: {客户端: 应用目录}}, [错误信息])。"""
    found, errors = OrderedDict(), []
    for client, (folder, ext, _) in KINDS.items():
        base = os.path.join(ROOT, client, folder)
        if not os.path.isdir(base):
            continue
        for app in sorted(os.listdir(base)):
            d = os.path.join(base, app)
            if not os.path.isdir(d):
                continue
            files = sorted(f for f in os.listdir(d) if f.endswith(f".{ext}"))
            if len(files) > 1:
                errors.append(f"{rel_dir(client, app)}/ 下有多个 .{ext} 文件（{', '.join(files)}），一个目录只能放一个")
                continue
            for f in files:
                found.setdefault(f[: -len(ext) - 1], OrderedDict())[client] = app
    return OrderedDict(sorted(found.items())), errors


def qx_resource(name, mf, u):
    """QuantumultX [rewrite_remote] 中的一行（一键安装与手动配置共用的参数）。"""
    icon = mf.info.get("icon")
    return (f"{u}, tag={mf.info.get('name', name)}" + (f", img-url={icon}" if icon else "")
            + ", update-interval=604800, opt-parser=false, enabled=true")


def install_links(client, name, mf, u):
    """返回 (可在 GitHub 上点击的 https 安装链接或 None, 客户端 URL Scheme 安装地址)。"""
    if client == "Shadowrocket":
        return None, f"shadowrocket://install?module={u}"
    if client == "Loon":
        return None, f"loon://import?plugin={quote(u, safe='')}"
    if client == "QuantumultX":
        payload = quote(json.dumps({"rewrite_remote": [qx_resource(name, mf, u)]}, ensure_ascii=False), safe="")
        return (f"https://quantumult.app/x/open-app/add-resource?remote-resource={payload}",
                f"quantumult-x:///add-resource?remote-resource={payload}")
    if client == "Stash":
        return ("https://link.stash.ws/install-override/" + re.sub(r"^https://", "", u),
                f"stash://install-override?url={quote(u, safe='')}")
    if client == "Egern":
        q = f"name={quote(mf.info.get('name', name), safe='')}&url={quote(u, safe='')}"
        return f"https://egernapp.com/modules/new?{q}", f"egern:/modules/new?{q}"
    raise ValueError(client)


def usage_shadowrocket(name, mf, u):
    _, scheme = install_links("Shadowrocket", name, mf, u)
    return f"""**一键安装**

在装有 Shadowrocket 的 iPhone / iPad 上复制下方地址，粘贴到 Safari 地址栏打开，按提示跳转到 Shadowrocket 即可安装：

```
{scheme}
```

> [!NOTE]
> GitHub 不会把 `shadowrocket://` 这类自定义协议渲染成可点击的链接，需要复制后在 Safari 中打开。

**手动安装**

打开 Shadowrocket →「配置」→「模块」→ 右上角「+」，粘贴下方任一{KINDS['Shadowrocket'][2]}链接后保存，并确认已启用：

```
{u}
```"""


def usage_loon(name, mf, u):
    title = mf.info.get("name", name)
    _, scheme = install_links("Loon", name, mf, u)
    return f"""**一键安装**

在装有 Loon 的 iPhone / iPad 上复制下方地址，粘贴到 Safari 地址栏打开，按提示跳转到 Loon 即可安装（[URL Scheme 官方说明](https://nsloon.app/docs/Scheme/)，插件链接已按要求做 URL 编码）：

```
{scheme}
```

> [!NOTE]
> GitHub 不会把 `loon://` 这类自定义协议渲染成可点击的链接，需要复制后在 Safari 中打开。

**手动安装**

在 Loon →「配置」→「插件」中添加下方任一插件链接，或写入配置文件的 `[Plugin]` 段：

```ini
[Plugin]
{u}, tag = {title}, enabled = true
```"""


def usage_quantumultx(name, mf, u):
    title = mf.info.get("name", name)
    icon = mf.info.get("icon")
    img = f", img-url = {icon}" if icon else ""
    img_row = "\n| `img-url` | 重写图标链接，取自文件头的 `#!icon`，可替换为自己的图标 |" if icon else ""
    universal, scheme = install_links("QuantumultX", name, mf, u)
    return f"""**一键安装**

在装有 QuantumultX 的 iPhone / iPad 上点击 [安装到 QuantumultX]({universal})，即可添加本重写（[URL Scheme 官方说明](https://github.com/crossutility/Quantumult-X/blob/master/url-scheme.md)）。`add-resource` 只新增资源，不会覆盖已有配置。若点击后打开的是网页而不是 QuantumultX，可复制下方地址在 Safari 中打开：

```
{scheme}
```

**手动安装**

在配置文件的 `[rewrite_remote]` 段中引用：

```ini
[rewrite_remote]
{u}, tag = {title}{img}, update-interval = 604800, opt-parser = false, enabled = true
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 重写名称，按实际配置填写 |{img_row}
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本文件已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |"""


def usage_stash(name, mf, u):
    link, scheme = install_links("Stash", name, mf, u)
    return f"""**一键安装**

在装有 Stash 的设备上点击 [安装到 Stash]({link})，按提示跳转到 Stash 即可安装（[URL Scheme 官方说明](https://stash.wiki/faq/url-schema)）。也可以复制下方任一地址，在 Safari 中打开：

```
{link}
```

```
{scheme}
```

**手动安装**

在 Stash 的「覆写」页面中安装覆写，粘贴下方任一覆写链接，并确认已启用：

```
{u}
```

覆写中的 `rules` 会插入到主配置规则的前面，优先匹配。"""


def usage_egern(name, mf, u):
    title = mf.info.get("name", name)
    universal, scheme = install_links("Egern", name, mf, u)
    return f"""**一键安装**

在装有 Egern 的设备上点击 [安装到 Egern]({universal})，按提示跳转到 Egern 即可安装（[URL Scheme 官方说明](https://egernapp.com/zh-CN/docs/url-scheme)）。若点击后打开的是网页而不是 Egern，可复制下方地址在 Safari 中打开：

```
{scheme}
```

**手动安装**

打开 Egern →「工具」→「模块」，添加下方任一模块链接，或写入配置文件的 `modules` 段：

```yaml
modules:
  - name: {title}
    url: {u}
    update_interval: 86400
    enabled: true
```"""


USAGES = {
    "Shadowrocket": usage_shadowrocket,
    "QuantumultX": usage_quantumultx,
    "Loon": usage_loon,
    "Stash": usage_stash,
    "Egern": usage_egern,
}


# ---------------------------------------------------------------- README

def ref_link(url):
    m = re.match(r"https?://github\.com/([^/]+/[^/]+)(?:/blob/[^/]+/(.+))?", url)
    if not m:
        return f"<{url}>"
    text = m.group(1) + (f" · {os.path.basename(m.group(2))}" if m.group(2) else "")
    return f"[{text}]({url})"


def icon_src(icon, readme_dir):
    """本仓库 image/ 下的图标改用相对路径，推送前在本地和 GitHub 上都能直接显示。"""
    prefix = SRC.format(p="")
    if icon.startswith(prefix):
        local = os.path.join(ROOT, icon[len(prefix):])
        if os.path.isfile(local):
            return os.path.relpath(local, readme_dir)
    return icon


def build(client, app, name, meta):
    folder, ext, label = KINDS[client]
    fname = f"{name}.{ext}"
    path = os.path.join(ROOT, rel_dir(client, app), fname)
    mf = ModuleFile(client, path)
    title = mf.info.get("name", name)
    mitm = bool(mf.hostnames)

    parts = [f"# {name}", ""]
    quote = [f"> **{title}**"]
    if mf.info.get("desc"):
        quote += [">", f"> {mf.info['desc']}"]
    parts += quote + [""]

    parts += [f"## {label}信息", "", "| 项目 | 内容 |", "| --- | --- |",
              f"| 名称 | {title} |"]
    if mf.info.get("icon"):
        src = icon_src(mf.info["icon"], os.path.dirname(path))
        parts.append(f'| 图标 | <img src="{src}" alt="{title}" width="48" height="48"> |')
    parts += [f"| 最后更新时间 | `{mf.info.get('date', '未知')}` |",
              f"| 需要 MITM | {'是' if mitm else '否'} |"]
    if mf.info.get("reference"):
        parts.append(f"| 参考来源 | {ref_link(mf.info['reference'])} |")
    parts.append("")

    if mf.groups:
        parts += ["## 分类统计", "", "| 分类 | 数量(条) | 说明 |", "| --- | --- | --- |"]
        parts += [f"| {g} | {n} | {d} |" for g, (n, d) in mf.groups.items()]
        parts.append("")

    parts += [f"## {client}", "", f"### {label}文件", "", "| 文件 | 条目数(条) |", "| --- | --- |",
              f"| [{fname}](./{fname}) | {mf.total} |", ""]
    parts += ["### 使用说明", "", USAGES[client](name, mf, link(SRC, client, app, fname)), ""]
    if mitm:
        parts += ["### MITM", "",
                  "需要在客户端中开启 MITM，并安装、信任客户端生成的 CA 证书。以下域名已写在文件中，启用后自动合并，无需手动添加：",
                  "", "```", ", ".join(mf.hostnames), "```", ""]
    notes = [] if mitm else ["使用域名规则拦截，无需开启 MITM，也无需安装证书。"]
    notes += meta.get("notes", {}).get("common", []) + meta.get("notes", {}).get(client, [])
    if notes:
        parts += ["### 注意事项", ""] + [f"- {x}" for x in notes] + [""]

    parts += [f"## {label}链接", "", TIP, ""]
    parts += ["| 线路 | 用途 | 说明 |", "| --- | --- | --- |"]
    parts += [f"| {lb} | {role} | {desc} |" for lb, role, desc, _ in MIRRORS]
    parts += ["", f"### 📄 {fname}", ""]
    for lb, _, _, tpl in PRIMARY:
        parts += [f"**{lb}**", "", "```", link(tpl, client, app, fname), "```", ""]
    if BACKUP:
        parts += ["<details>", f"<summary>备用线路（{' / '.join(m[0] for m in BACKUP)}）</summary>", ""]
        for lb, _, _, tpl in BACKUP:
            parts += [f"**{lb}**", "", "```", link(tpl, client, app, fname), "```", ""]
        parts += ["</details>", ""]
    return "\n".join(parts).rstrip("\n") + "\n", mf


def all_names():
    return list(locate()[0])


def main(argv):
    metas = {}
    if os.path.isfile(META_FILE):
        with open(META_FILE, encoding="utf-8") as fh:
            metas = json.load(fh)
    modules, errors = locate()
    for e in errors:
        print(f"[错误] {e}")
    if argv:  # 参数可以是模块名，也可以是应用目录名
        names = [n for n in modules if n in argv or any(a in argv for a in modules[n].values())]
        for a in argv:
            if a not in names and not any(a in modules[n].values() for n in names):
                print(f"[错误] {a}：没有找到该模块或应用目录")
                errors.append(a)
    else:
        names = list(modules)
    if not names and not errors:
        print("没有找到任何模块")
        return 1
    for name in names:
        for client, (folder, ext, _) in KINDS.items():
            app = modules[name].get(client)
            if app is None:
                print(f"[跳过] {client}/{folder}/：没有 {name}.{ext}")
                continue
            content, mf = build(client, app, name, metas.get(name, {}))
            rel = rel_dir(client, app)
            with open(os.path.join(ROOT, rel, "README.md"), "w", encoding="utf-8") as fh:
                fh.write(content)
            summary = ", ".join(f"{t} {n}" for t, n in mf.types.items())
            print(f"[完成] {rel}/README.md  ({summary}, TOTAL {mf.total}, MITM {len(mf.hostnames)})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
