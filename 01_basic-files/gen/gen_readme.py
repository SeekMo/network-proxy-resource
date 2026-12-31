#!/usr/bin/env python3
"""按规则名批量生成各客户端规则目录下的 README.md。

目录约定：<客户端>/rules/<规则名>/
  Shadowrocket / Loon / QuantumultX : <规则名>.list
  Stash                             : <规则名>_Domain.yaml / .list（behavior: domain）
                                      <规则名>_IP.yaml / .list（behavior: ipcidr）
  Egern                             : <规则名>.yaml（Egern 规则集，条目按类型分在各 *_set 列表中）
一个规则目录拆成多个规则文件时（如 China 的 China_Domain / China_IPv4 / China_IPv6），在 meta_rules.json 的
files 中按引用顺序登记文件名（不含扩展名）与规则名称：[{"name": "China_Domain", "tag": "国内直连域名"}, ...]；
五个客户端都用这些文件名，Stash 另按文件头的 # BEHAVIOR: 区分 domain / ipcidr。
细分规则放在上级规则目录下（如 AI 的 <客户端>/rules/AI/OpenAI/），规则名写成 AI/OpenAI，文件名、标题与示例策略用最后一段
（OpenAI）；上级规则的 README 会列出细分规则，细分规则的 README 指向上级规则的数据来源。

规则统计直接从规则文件解析；规则描述、分类说明来自 01_basic-files/meta/meta_rules.json，
其中可选的 notes.<客户端> 会追加到该客户端 README 的「注意事项」末尾，
可选的 order（规则顺序要点，五个客户端共用）以 GitHub 红色警示块 [!CAUTION] 显示在「注意事项」最前面，
可选的 sources（[{name, usage, urls, note, link}]）生成「数据来源」一节（表格列出来源、地址与备注，
usage 仅作维护备注，不写入 README；note 写入「备注」列，只给仅作参考、未采集的来源填写），可选的 sources_note 写在表格上方，说明哪些来源参与合并、哪些只作参考。
最后更新时间取规则文件头部的 `# UPDATED:`。

用法：
  python3 01_basic-files/gen/gen_readme.py              # 生成所有规则
  python3 01_basic-files/gen/gen_readme.py AI ...       # 只生成指定规则
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # 仓库根目录（本文件在 01_basic-files/gen/）
META_FILE = os.path.join(ROOT, "01_basic-files", "meta", "meta_rules.json")

REPO, BRANCH = "SeekMo/network-proxy-resource", "main"
ICON = "{ICON-URL}"
CLIENTS = ["Shadowrocket", "QuantumultX", "Loon", "Stash", "Egern"]

# Egern 规则集的列表名 → 统计用的类型名（与文件头一致）
EGERN_SETS = {
    "domain_set": "DOMAIN", "domain_suffix_set": "DOMAIN-SUFFIX", "domain_wildcard_set": "DOMAIN-WILDCARD",
    "domain_keyword_set": "DOMAIN-KEYWORD", "ip_cidr_set": "IP-CIDR", "ip_cidr6_set": "IP-CIDR6", "asn_set": "IP-ASN",
}

# (名称, 用途, 说明, 地址模板)；{p} 为仓库内的文件路径
MIRRORS = [
    ("GitHub Raw", "主用", "GitHub 源站，更新最及时", f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{{p}}"),
    ("jsDelivr CDN", "主用", "jsDelivr 默认节点", f"https://cdn.jsdelivr.net/gh/{REPO}@{BRANCH}/{{p}}"),
    ("Fastly", "备用", "jsDelivr 的 Fastly 节点", f"https://fastly.jsdelivr.net/gh/{REPO}@{BRANCH}/{{p}}"),
    ("GCore", "备用", "jsDelivr 的 G-Core 节点", f"https://gcore.jsdelivr.net/gh/{REPO}@{BRANCH}/{{p}}"),
    ("Cloudflare", "备用", "jsDelivr 的 Cloudflare 节点", f"https://testingcf.jsdelivr.net/gh/{REPO}@{BRANCH}/{{p}}"),
    ("GHProxy", "备用", "第三方 GitHub 代理，稳定性无保证", f"https://gh-proxy.com/https://raw.githubusercontent.com/{REPO}/{BRANCH}/{{p}}"),
]
SRC = MIRRORS[0][3]
PRIMARY = [m for m in MIRRORS if m[1] == "主用"]
BACKUP = [m for m in MIRRORS if m[1] == "备用"]

MIRROR_TIP = (
    "> [!TIP]\n"
    "> 各线路内容相同，**GitHub Raw** 与 **jsDelivr CDN** 为主用地址，任选其一即可。"
    "无法访问时，展开「备用线路」切换。Fastly / GCore / Cloudflare 为 jsDelivr 的其它 CDN 节点，"
    "jsDelivr 整体不可用时可使用 GHProxy。CDN 有缓存，规则更新后可能需要一段时间才会同步。"
)


# ---------------------------------------------------------------- 解析

class RuleFile:
    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        self.types = Counter()
        self.groups = OrderedDict()
        self.updated = None
        self.behavior = None
        self.no_resolve = False
        self._parse()

    @property
    def total(self):
        return sum(self.types.values())

    def _parse(self):
        cur = egern = None
        with open(self.path, encoding="utf-8") as fh:
            for line in fh:
                s = line.strip()
                if not s or s == "payload:":
                    continue
                if s == "no_resolve: true":  # Egern：对文件内所有 IP 类规则生效
                    self.no_resolve = True
                    continue
                if re.fullmatch(r"\w+_set:", line.rstrip()):  # Egern 规则集的类型列表
                    egern, cur = EGERN_SETS[s[:-1]], None
                    continue
                m = re.match(r"#\s*([A-Z][A-Z0-9-]*):\s*(.*)$", s)
                if m:  # 文件头元信息
                    key, val = m.groups()
                    if key == "UPDATED":
                        self.updated = val
                    elif key == "BEHAVIOR":
                        self.behavior = val
                    continue
                if s.startswith("#"):  # 分组注释
                    cur = s.lstrip("# ").strip()
                    self.groups.setdefault(cur, 0)
                    continue
                s = s.lstrip("- ").strip("'\"")
                if egern:
                    t = egern
                elif self.behavior == "domain":
                    if s.startswith("+."):
                        t = "DOMAIN-SUFFIX"
                    elif s.startswith(".") or "*" in s:
                        t = "DOMAIN-WILDCARD"
                    else:
                        t = "DOMAIN"
                elif self.behavior == "ipcidr":
                    t = "IP-CIDR6" if ":" in s else "IP-CIDR"
                else:
                    t = s.split(",", 1)[0].strip()
                    if t.startswith("IP") and s.rstrip().endswith("no-resolve"):
                        self.no_resolve = True
                self.types[t] += 1
                self.groups[cur] = self.groups.get(cur, 0) + 1


# ---------------------------------------------------------------- 各客户端

def source_name(s):
    """来源名称：有 link 字段时用它；否则从 GitHub Raw 地址推出仓库主页；都没有则不加链接。"""
    link = s.get("link")
    if not link:
        for u in s["urls"]:
            m = re.match(r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/", u)
            if m:
                link = f"https://github.com/{m.group(1)}/{m.group(2)}"
                break
    return f"[{s['name']}]({link})" if link else s["name"]


def url(tpl, client, name, fname):
    return tpl.format(p=f"{client}/rules/{name}/{fname}")


_META = None


def load_meta():
    global _META
    if _META is None:
        with open(META_FILE, encoding="utf-8") as fh:
            _META = json.load(fh)
    return _META


def leaf(name):
    """规则名的最后一段：AI/OpenAI → OpenAI。"""
    return name.rsplit("/", 1)[-1]


def stems(client, name, meta=None):
    """规则文件名（不含扩展名），按引用顺序排列。"""
    meta = load_meta().get(name, {}) if meta is None else meta
    if meta.get("files"):
        return [f["name"] for f in meta["files"]]
    base = leaf(name)
    return [f"{base}_Domain", f"{base}_IP"] if client == "Stash" else [base]


def units(client, name, rf, meta):
    """README 中逐个引用的规则集：[{stem, tag, files}]，files 为该规则集存在的文件（yaml 在前）。"""
    tags = {f["name"]: f.get("tag", leaf(name)) for f in meta.get("files", [])}
    out = []
    for st in stems(client, name, meta):
        fs = [f for f in rf if os.path.splitext(f)[0] == st]
        if fs:
            out.append({"stem": st, "tag": tags.get(st, meta.get("tag", leaf(name))), "files": fs})
    return out


def collect(client, name):
    """返回 (规则文件列表, 用于统计的文件列表)；目录或文件不存在时返回 None。"""
    d = os.path.join(ROOT, client, "rules", name)
    if not os.path.isdir(d):
        return None
    sts = stems(client, name)
    if client == "Stash":
        files = [f"{st}.{ext}" for ext in ("yaml", "list") for st in sts]
        files = [f for f in files if os.path.isfile(os.path.join(d, f))]
        yamls = {os.path.splitext(f)[0] for f in files if f.endswith(".yaml")}
        stat = [f for f in files if f.endswith(".yaml") or os.path.splitext(f)[0] not in yamls]
    else:
        ext = "yaml" if client == "Egern" else "list"
        files = [f"{st}.{ext}" for st in sts if os.path.isfile(os.path.join(d, f"{st}.{ext}"))]
        stat = files
    if not files:
        return None
    parsed = {f: RuleFile(os.path.join(d, f)) for f in files}
    return parsed, stat


# 客户端内置策略：示例中写这些时视为固定策略，不再提示「策略组为示例名称」
BUILTIN_POLICIES = {"DIRECT", "REJECT"}


def policy_of(name, meta):
    """返回 (策略, 规则名称, 是否固定策略)：策略与规则名称取 meta_rules.json 的 policy / tag，未写时都用规则名作示例；
    policy 为 DIRECT 等内置策略时视为固定策略（如 LAN、China），否则视为示例策略组（如 Global 的 PROXY）；
    可用 policy_fixed 覆盖（如 AdBlock 示例写 REJECT，但实际会换成「广告拦截」等策略组，设为 false）。
    position_note 为 false 时不输出「建议放在 GEOIP,CN 之前」的通用位置说明（由 notes 自行说明）。"""
    policy = meta.get("policy", leaf(name))
    return policy, meta.get("tag", leaf(name)), meta.get("policy_fixed", policy in BUILTIN_POLICIES)


def is_domain(r):
    return r.behavior == "domain" if r.behavior else not any(t.startswith("IP") or t == "GEOIP" for t in r.types)


def code_list(fs):
    return " / ".join(f"`{f}`" for f in fs)


def order_note(rf, us):
    """多个规则文件时：说明哪些是域名规则、哪些是 IP 规则，以及引用顺序。"""
    dom = [u["files"][0] for u in us if is_domain(rf[u["files"][0]])]
    ips = [u["files"][0] for u in us if not is_domain(rf[u["files"][0]])]
    if len(us) < 2 or not dom or not ips:
        return []
    return [f"{code_list(dom)} 为域名规则，{code_list(ips)} 为 IP 规则，可按需引用。同时引用时域名规则放在 IP 规则之前，"
            "大部分请求在域名阶段即可命中，不会触发 DNS 解析。"]


def common_notes(name, rf, us, fixed, policy):
    """Shadowrocket / Loon 共用：策略组示例、no-resolve、多文件引用顺序。"""
    notes = [] if fixed else [f"策略组 `{policy}` 为示例名称，按实际配置替换为你自己的策略组。"]
    nr = [u["files"][0] for u in us if rf[u["files"][0]].no_resolve]
    if nr:
        notes.append(f"{'、'.join(f'`{f}`' for f in nr)} 中的 IP 类规则已带 `no-resolve`，不会因匹配 IP 规则而额外触发 DNS 解析。")
    return notes + order_note(rf, us)


def companion_tip(meta):
    """meta_rules.json 的 companions（如 AI/Common）：在使用说明末尾提示建议配合使用的规则，不写进示例，避免复制时重复引用。"""
    comps = meta.get("companions", [])
    if not comps:
        return ""
    links = "、".join(f"[{leaf(c)}](../{leaf(c)}/README.md)" for c in comps)
    return (f"\n\n> [!TIP]\n> 使用本规则时，建议配合 {links} 通用规则一起引用：放在本规则之后，策略与本规则相同。"
            f"同时使用多家厂商规则时，{links} 只需引用一次。")


def section_shadowrocket(name, rf, meta):
    policy, _, fixed = policy_of(name, meta)
    us = units("Shadowrocket", name, rf, meta)
    lines = "\n".join(f"RULE-SET,{url(SRC, 'Shadowrocket', name, u['files'][0])},{policy}" for u in us)
    usage = f"""在配置文件的 `[Rule]` 段中引用，最后一项为{'策略' if fixed else '策略组名称'}：

```ini
[Rule]
{lines}
```"""
    notes = common_notes(name, rf, us, fixed, policy)
    if not fixed and meta.get("position_note", True):
        notes.append(f"建议放在 `GEOIP,CN` 及 `FINAL` 之前，避免 {leaf(name)} 流量被提前直连。")
    return None, usage, notes


def section_loon(name, rf, meta):
    policy, _, fixed = policy_of(name, meta)
    us = units("Loon", name, rf, meta)
    lines = "\n".join(f"{url(SRC, 'Loon', name, u['files'][0])}, policy = {policy}, tag = {u['tag']}, enabled = true" for u in us)
    usage = f"""在配置文件的 `[Remote Rule]` 段中引用，`policy` 为{'策略' if fixed else '策略组名称'}，`tag` 为规则名称：

```ini
[Remote Rule]
{lines}
```"""
    notes = common_notes(name, rf, us, fixed, policy)
    if not fixed and meta.get("position_note", True):
        notes.append(f"建议放在 `GEOIP,CN` 等国内直连规则之前，避免 {leaf(name)} 流量被提前直连。")
    return None, usage, notes


NO_RESOLVE_QX = ("QuantumultX 的规则语法不支持 `no-resolve` 参数（[官方示例配置](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)"
                 "中 IP 规则只支持 `force-cellular`、`multi-interface`、`via-interface` 等附加参数），因此规则文件中的 IP 类规则不带 `no-resolve`。")


def section_quantumultx(name, rf, meta):
    policy, _, fixed = policy_of(name, meta)
    us = units("QuantumultX", name, rf, meta)
    lines = "\n".join(f"{url(SRC, 'QuantumultX', name, u['files'][0])}, tag = {u['tag']}, img-url = {ICON}, force-policy = {policy}, "
                      "update-interval = 604800, opt-parser = false, enabled = true" for u in us)
    usage = f"""在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
{lines}
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 规则名称{'' if fixed else '，按实际配置填写'} |
| `img-url` | 规则图标链接，`{ICON}` 为占位符，按实际配置替换 |
| `force-policy` | {f'强制使用的策略，会替换规则文件内每行指定的策略，本规则固定为 `{policy}`' if fixed else '强制使用的策略组，会替换规则文件内每行指定的策略，按实际配置替换'} |
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本规则已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |"""
    one = "本文件" if len(us) == 1 else "各规则文件"
    notes = [f"QuantumultX 远程分流规则要求每行带策略名，{one}统一使用 `{leaf(name)}`，引用时请务必通过 `force-policy` 指定"
             + (f"为 `{policy}`。" if fixed else "实际策略组。")]
    types = Counter()
    for f in rf:
        types.update(rf[f].types)
    has_ip = any(t.startswith("IP") or t == "GEOIP" for t in types)
    if len(us) > 1:
        notes += order_note(rf, us)
        if has_ip:
            notes.append(NO_RESOLVE_QX)
    elif has_ip:
        notes += [
            NO_RESOLVE_QX,
            f"QuantumultX 会先匹配域名规则，命中即走对应策略，不做 DNS 解析。只有域名规则全部未命中、轮到 `ip-cidr` / `geoip` 等 IP 规则时，才会解析出真实 IP 再匹配。本文件中域名规则排在 IP 规则之前，{leaf(name)} 相关域名请求会先命中域名规则，不会走到 IP 规则。IP 段主要用于匹配直接以 IP 发起的连接。",
        ]
    return None, usage, notes


def section_stash(name, rf, meta):
    policy, _, fixed = policy_of(name, meta)
    us = units("Stash", name, rf, meta)
    has = lambda st, ext: f"{st}.{ext}" in rf
    base = leaf(name)
    pid = lambda st: (f"{base}-{st[len(base):].lstrip('_')}" if st.startswith(base) and st != base else st).lower()
    beh = {u["stem"]: rf[u["files"][0]].behavior or "classical" for u in us}

    def block(ext, fmt):
        providers, rules = [], []
        for u in us:
            st = u["stem"]
            if not has(st, ext):
                continue
            providers.append(f"""  {pid(st)}:
    type: http
    behavior: {beh[st]}
    format: {fmt}
    url: {url(SRC, "Stash", name, f"{st}.{ext}")}
    path: ./rules/{st}.{ext}
    interval: 86400""")
            rules.append(f"  - RULE-SET, {pid(st)}, {policy}" + (", no-resolve" if beh[st] == "ipcidr" else ""))
        return "```yaml\nrule-providers:\n" + "\n\n".join(providers) + "\n\nrules:\n" + "\n".join(rules) + "\n```"

    fmts = [(ext, fmt, title) for ext, fmt, title in (("yaml", "yaml", "YAML 格式"), ("list", "text", "TEXT 格式"))
            if any(has(u["stem"], ext) for u in us)]
    intro = "在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。"
    if len(fmts) > 1:
        intro += "YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。"
    usage = [intro, ""]
    for i, (ext, fmt, title) in enumerate(fmts):
        if i == 0:
            if len(fmts) > 1:
                usage += [f"**{title}**", ""]
            usage += [block(ext, fmt), ""]
        else:
            usage += [f"<details>\n<summary><b>{title}</b>（点击展开）</summary>", "", block(ext, fmt), "", "</details>", ""]
    usage.append("""参数说明：

| 参数 | 说明 |
| --- | --- |
| `type` | 规则集来源，远程文件为 `http` |
| `behavior` | 规则集类型，必须与文件内容一致：域名文件为 `domain`，IP 文件为 `ipcidr` |
| `format` | 文件格式：`.yaml` 文件（首行 `payload:`）填 `yaml`，`.list` 文件（每行一条）填 `text` |
| `url` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `path` | 规则集在本地的缓存路径，每个规则集需唯一 |
| `interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |""")

    diff = []
    files_of = lambda b: " / ".join(f"`{u['stem']}.{e}`" for u in us if beh[u["stem"]] == b
                                    for e in ("yaml", "list") if has(u["stem"], e))
    if "domain" in beh.values():
        diff.append(f"{files_of('domain')}：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。")
    if "ipcidr" in beh.values():
        diff.append(f"{files_of('ipcidr')}：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。")
    if len(fmts) > 1:
        diff.append("`.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。")
    diff.append("相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。")

    notes = []
    doms = [f"`{pid(u['stem'])}`" for u in us if beh[u["stem"]] == "domain"]
    ips = [f"`{pid(u['stem'])}`" for u in us if beh[u["stem"]] == "ipcidr"]
    if len(us) > 1 and meta.get("files"):
        notes += [
            f"共 {len(us)} 个规则集，可按需引用，`behavior` 必须与各文件类型一致，不能写成 `classical`。",
            f"同时引用时 {' / '.join(doms)} 建议放在 {' / '.join(ips)} 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。",
        ]
    elif len(us) > 1:
        notes += [
            "域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。",
            f"{doms[0]} 建议放在 {ips[0]} 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。",
        ]
    else:
        notes.append("`behavior` 必须与文件类型一致，不能写成 `classical`。")
    if not fixed:
        notes.append(f"策略组 `{policy}` 为示例名称，按实际配置替换为你自己的策略组"
                     + ("。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。" if meta.get("position_note", True) else "。"))
    return diff, "\n".join(usage).rstrip(), notes


def section_egern(name, rf, meta):
    policy, _, fixed = policy_of(name, meta)
    us = units("Egern", name, rf, meta)
    lines = "\n".join(f"""  - rule_set:
      name: {u['tag']}
      match: {url(SRC, 'Egern', name, u['files'][0])}
      policy: {policy}
      update_interval: 86400""" for u in us)
    usage = f"""在配置文件的 `rules` 中引用：

```yaml
rules:
{lines}
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `name` | 规则名称，用于日志与调试，可省略 |
| `match` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `policy` | {f'策略，本规则固定为 `{policy}`' if fixed else '策略组名称，按实际配置替换'} |
| `update_interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |"""
    notes = [] if fixed else [f"策略组 `{policy}` 为示例名称，按实际配置替换为你自己的策略组。"]
    nr = [u["files"][0] for u in us if rf[u["files"][0]].no_resolve]
    if nr:
        notes.append(f"{'、'.join(f'`{f}`' for f in nr)} 顶部已声明 `no_resolve: true`，对文件内所有 IP 类规则生效，不会因匹配 IP 规则而额外触发 DNS 解析。"
                     "Egern 的 `rule_set` 引用处没有 `no_resolve` 字段，无需另外填写。")
    notes += order_note(rf, us)
    if not fixed and meta.get("position_note", True):
        notes.append(f"Egern 的规则严格从上到下匹配，建议放在 `geoip: CN` 及 `default` 之前，避免 {leaf(name)} 流量被提前直连。")
    return None, usage, notes


SECTIONS = {
    "Shadowrocket": section_shadowrocket,
    "QuantumultX": section_quantumultx,
    "Loon": section_loon,
    "Stash": section_stash,
    "Egern": section_egern,
}


# ---------------------------------------------------------------- README

TYPE_ORDER = [
    "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-WILDCARD", "DOMAIN-KEYWORD",
    "HOST", "HOST-SUFFIX", "HOST-WILDCARD", "HOST-KEYWORD",
    "IP-CIDR", "IP-CIDR6", "IP6-CIDR", "IP-ASN", "GEOIP",
]


def sort_types(types):
    rank = {t: i for i, t in enumerate(TYPE_ORDER)}
    return OrderedDict(sorted(types.items(), key=lambda kv: rank.get(kv[0], len(rank))))


def stats_table(types):
    rows = ["| 类型 | 数量(条) |", "| --- | --- |"]
    rows += [f"| {t} | {n} |" for t, n in sort_types(types).items()]
    rows.append(f"| TOTAL | {sum(types.values())} |")
    return "\n".join(rows)


def groups_table(groups, notes):
    rows = ["| 分类 | 数量(条) | 说明 |", "| --- | --- | --- |"]
    rows += [f"| {g} | {n} | {notes.get(g, '')} |" for g, n in groups.items()]
    return "\n".join(rows)


def build(client, name, meta):
    found = collect(client, name)
    if not found:
        return None
    rf, stat = found
    types, groups = Counter(), OrderedDict()
    for f in stat:
        types.update(rf[f].types)
        for g, n in rf[f].groups.items():
            if g is not None:
                groups[g] = groups.get(g, 0) + n
    updated = max((rf[f].updated for f in stat if rf[f].updated), default="未知")
    diff, usage, notes = SECTIONS[client](name, rf, meta)
    notes = notes + meta.get("notes", {}).get(client, [])

    parent = name.rsplit("/", 1)[0] if "/" in name else None
    parts = [f"# {leaf(name)}", ""]
    if meta.get("description"):
        parts += [f"> {meta['description']}", ""]
    parts += ["## 规则信息", "", "| 项目 | 内容 |", "| --- | --- |",
              f"| 名称 | {leaf(name)} |",
              *([f"| 上级规则 | [{leaf(parent)}](../README.md) |"] if parent else []),
              f"| 最后更新时间 | `{updated}` |",
              "| 规则文件 | " + "<br>".join(f"[{f}](./{f})" for f in rf) + " |", ""]
    parts += ["## 规则统计", "", stats_table(types), ""]
    if groups:
        parts += ["### 分类统计", "", groups_table(groups, meta.get("groups", {})), ""]
    subs = children_table(client, name)
    if subs:
        parts += ["### 细分规则", "", f"按厂商拆分出的细分规则，可单独引用。条目均来自本规则，点击名称查看。", "", subs, ""]

    parts += [f"## {client}", ""]
    if diff:
        parts += ["### 文件区别", ""] + [f"- {x}" for x in diff] + [""]
    parts += ["### 使用说明", "", usage + companion_tip(meta), "", "### 注意事项", ""]
    if meta.get("order"):
        parts += ["> [!CAUTION]", "> **规则顺序**", ">"] + [f"> - {x}" for x in meta["order"]] + [""]
    parts += [f"- {x}" for x in notes] + [""]

    parts += ["## 规则链接", "", MIRROR_TIP, ""]
    parts += ["| 线路 | 用途 | 说明 |", "| --- | --- | --- |"]
    parts += [f"| {label} | {role} | {desc} |" for label, role, desc, _ in MIRRORS]
    parts.append("")
    for f in rf:
        parts += [f"### 📄 {f}", ""]
        for label, _, _, tpl in PRIMARY:
            parts += [f"**{label}**", "", "```", url(tpl, client, name, f), "```", ""]
        if BACKUP:
            names = " / ".join(m[0] for m in BACKUP)
            parts += ["<details>", f"<summary>备用线路（{names}）</summary>", ""]
            for label, _, _, tpl in BACKUP:
                parts += [f"**{label}**", "", "```", url(tpl, client, name, f), "```", ""]
            parts += ["</details>", ""]

    if parent:
        parts += ["## 数据来源", "", f"本规则由 `01_basic-files/build-rules/build_rules_ai_split.py` 从 [{leaf(parent)}](../README.md) 规则中按分组拆分生成，"
                  f"不单独维护。数据来源见 {leaf(parent)} 规则的「数据来源」。", ""]
    elif meta.get("sources"):
        parts += ["## 数据来源", "", "更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。", ""]
        note = meta.get("sources_note")
        if note:  # 说明哪些来源参与合并、哪些只作参考
            parts += ["".join(note) if isinstance(note, list) else note, ""]
        parts += ["| 来源 | 地址 | 备注 |", "| --- | --- | --- |"]
        for s in meta["sources"]:
            links = "<br>".join(f"<{u}>" for u in s["urls"])
            parts.append(f"| {source_name(s)} | {links} | {s.get('note', '')} |")
        parts.append("")
    return "\n".join(parts).rstrip("\n") + "\n", types


def has_rule_files(d):
    return any(f.endswith((".list", ".yaml")) for f in os.listdir(d))


def child_names(name):
    """上级规则目录下的细分规则名（如 AI/OpenAI），五个客户端取并集。"""
    names = set()
    for c in CLIENTS:
        d = os.path.join(ROOT, c, "rules", name)
        if os.path.isdir(d):
            names.update(f"{name}/{n}" for n in os.listdir(d)
                         if os.path.isdir(os.path.join(d, n)) and has_rule_files(os.path.join(d, n)))
    order = load_meta().get(name, {}).get("children", [])
    rank = lambda n: order.index(leaf(n)) if leaf(n) in order else len(order)
    return sorted(names, key=lambda n: (rank(n), n.lower()))


def children_table(client, name):
    rows = []
    for child in child_names(name):
        found = collect(client, child)
        if not found:
            continue
        rf, stat = found
        total = sum(rf[f].total for f in stat)
        groups = list(OrderedDict.fromkeys(g for f in stat for g in rf[f].groups if g))
        rows.append(f"| [{leaf(child)}](./{leaf(child)}/README.md) | {total} | {'、'.join(groups)} |")
    return "\n".join(["| 规则 | 数量(条) | 包含分组 |", "| --- | --- | --- |"] + rows) if rows else ""


# 规则列表（根目录 README 等）中固定排在最前面的规则，按使用时的先后顺序；其余按名称字母顺序（不区分大小写）
PINNED_RULES = ["LAN", "AdBlock", "BlockHttpDNS", "China", "Global"]


def all_rule_names():
    names = set()
    for c in CLIENTS:
        d = os.path.join(ROOT, c, "rules")
        if os.path.isdir(d):
            names.update(n for n in os.listdir(d) if os.path.isdir(os.path.join(d, n)))
    out = []
    pinned = [n for n in PINNED_RULES if n in names]
    for n in pinned + sorted(names - set(pinned), key=str.lower):
        out += [n] + child_names(n)
    return out


def main(argv):
    with open(META_FILE, encoding="utf-8") as fh:
        metas = json.load(fh)
    names = argv or all_rule_names()
    if not names:
        print("没有找到任何规则目录")
        return 1
    failed = False
    for name in names:
        meta = metas.get(name, {})
        if not meta:
            print(f"[提示] {name}：meta_rules.json 中没有该规则的描述，README 将不含简介和分类说明")
        done = 0
        for client in CLIENTS:
            res = build(client, name, meta)
            if res is None:
                print(f"[跳过] {client}/rules/{name}/：目录或规则文件不存在")
                continue
            content, types = res
            path = os.path.join(ROOT, client, "rules", name, "README.md")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(content)
            done += 1
            summary = ", ".join(f"{t} {n}" for t, n in sort_types(types).items())
            print(f"[完成] {client}/rules/{name}/README.md  ({summary}, TOTAL {sum(types.values())})")
        if not done:
            print(f"[错误] {name}：没有任何客户端的规则文件")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
