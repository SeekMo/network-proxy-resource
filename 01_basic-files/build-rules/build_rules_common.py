"""规则生成脚本（build_*_rules*.py）共用的读取、整理与输出函数。

条目统一表示为 (类型, 值)：D 精确域名、S 域名后缀、W 域名通配、K 域名关键词、4 IPv4 段、6 IPv6 段、A 自治系统号（IP-ASN）；
分组为 [(分组名, [(类型, 值), ...]), ...]，输出时每组前写 `# 分组名` 注释（README 的分类统计依赖它）。
各客户端格式见 AGENTS.md「分流规则格式」。
"""
import argparse
import datetime
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # 仓库根目录（本文件在 01_basic-files/build-rules/）

SR = {"D": "DOMAIN", "S": "DOMAIN-SUFFIX", "W": "DOMAIN-WILDCARD", "K": "DOMAIN-KEYWORD", "4": "IP-CIDR", "6": "IP-CIDR6", "A": "IP-ASN"}
QX = {"D": "HOST", "S": "HOST-SUFFIX", "W": "HOST-WILDCARD", "K": "HOST-KEYWORD", "4": "IP-CIDR", "6": "IP6-CIDR", "A": "IP-ASN"}
ORDER = "DSWK46A"
EGERN = {"D": "domain_set", "S": "domain_suffix_set", "W": "domain_wildcard_set", "K": "domain_keyword_set",
         "4": "ip_cidr_set", "6": "ip_cidr6_set", "A": "asn_set"}
STASH_TYPES = {"domain": "DS", "ipcidr": "46"}  # Stash 的 domain / ipcidr 规则集无法表达通配、关键词与 ASN


def parse_args(desc, sources=True):
    ap = argparse.ArgumentParser(description=desc)
    if sources:
        ap.add_argument("--src", help="已下载的来源目录（文件名同脚本 SOURCES 的键）；不填则在线下载")
    ap.add_argument("--updated", default=datetime.date.today().isoformat(), help="文件头的 UPDATED，默认今天")
    return ap.parse_args()


def read_source(fname, url, src_dir=None, keep_comments=False):
    """逐行返回来源文件中的规则（去掉空行与注释；keep_comments 为真时保留注释行，供按分段读取）。"""
    if src_dir:
        with open(os.path.join(src_dir, fname), encoding="utf-8") as fh:
            text = fh.read()
    else:
        with urllib.request.urlopen(url, timeout=60) as resp:
            text = resp.read().decode("utf-8")
    for s in text.splitlines():
        s = s.strip()
        if s and (keep_comments or not s.startswith("#")):
            yield s


def covered(d, sufs):
    """d 是否被 sufs 中更上级的后缀覆盖（不含 d 本身）。"""
    p = d.split(".")
    return any(".".join(p[i:]) in sufs for i in range(1, len(p)))


def dedupe_domains(suffix, exact):
    """去掉被上级后缀覆盖的后缀与精确域名，返回 (suffix, exact)。"""
    suffix = {d for d in suffix if not covered(d, suffix)}
    exact = {d for d in exact if d not in suffix and not covered(d, suffix)}
    return suffix, exact


def domain_sort_key(d):
    return d.split(".")[::-1], d


def only(groups, types):
    """只保留指定类型的条目，并去掉空分组。"""
    sg = [(g, [(t, v) for t, v in es if t in types]) for g, es in groups]
    return [(g, es) for g, es in sg if es]


def header(name, groups, m, updated, top=(), bottom=()):
    c = {}
    for _, es in groups:
        for t, _v in es:
            c[t] = c.get(t, 0) + 1
    cs = [(m[t], c[t]) for t in ORDER if t in c]
    return [f"# NAME: {name}", f"# UPDATED: {updated}", *top] + [f"# {k}: {n}" for k, n in cs] \
        + [f"# TOTAL: {sum(n for _, n in cs)}", *bottom, ""]


def write(rel, lines):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    total = sum(1 for x in lines if x.strip() and not x.lstrip().startswith("#") and not re.fullmatch(r"\w+:( true)?", x))
    print(f"[完成] {rel}  ({total} 条)")


def write_list(rule, stem, groups, updated, policy=None):
    """写 Shadowrocket / Loon / QuantumultX 的 <客户端>/rules/<rule>/<stem>.list 与 Egern/rules/<rule>/<stem>.yaml。
    policy 为 QuantumultX 每行的策略名，默认同 rule（rule 为 AI/OpenAI 这类二级目录时传入 OpenAI）。"""
    groups = [(g, es) for g, es in groups if es]
    policy = policy or rule
    for client in ("Shadowrocket", "Loon"):
        lines = header(stem, groups, SR, updated)
        for g, es in groups:
            lines.append(f"# {g}")
            lines += [f"{SR[t]},{v},no-resolve" if t in "46A" else f"{SR[t]},{v}" for t, v in es]
        write(f"{client}/rules/{rule}/{stem}.list", lines)
    lines = header(stem, groups, QX, updated,
                   bottom=[f"# POLICY: {policy}（在 filter_remote 中可用 force-policy 指定实际策略）"])
    for g, es in groups:
        lines.append(f"# {g}")
        lines += [f"{QX[t]},{v},{policy}" for t, v in es]
    write(f"QuantumultX/rules/{rule}/{stem}.list", lines)
    write_egern(rule, stem, groups, updated)


def egern_lines(stem, groups, updated):
    """Egern 规则集内容：条目按类型分到各 *_set 列表，每个列表内再用 `# 分组名` 注释分组。
    引用处（rule_set）没有 no_resolve 字段，含 IP 类条目时必须在文件顶部声明，对文件内所有 IP 类规则生效。"""
    groups = [(g, es) for g, es in groups if es]
    lines = header(stem, groups, SR, updated)
    if only(groups, "46A"):
        lines += ["no_resolve: true", ""]
    for t in ORDER:
        sg = only(groups, t)
        if not sg:
            continue
        lines.append(f"{EGERN[t]}:")
        for g, es in sg:
            lines.append(f"  # {g}")
            lines += [f"  - 'AS{v}'" if t == "A" else f"  - '{v}'" for _, v in es]
        lines.append("")
    return lines[:-1]


def write_egern(rule, stem, groups, updated):
    write(f"Egern/rules/{rule}/{stem}.yaml", egern_lines(stem, groups, updated))


def write_stash(rule, stem, groups, behavior, updated, name=None):
    """写 Stash/rules/<rule>/<stem>.yaml 与 .list；name 为文件头 NAME，默认同 stem。"""
    sg = only(groups, STASH_TYPES[behavior])
    item = lambda t, v: f"+.{v}" if t == "S" else v
    for ext, fmt in (("yaml", "yaml"), ("list", "text")):
        lines = header(name or stem, sg, SR, updated, top=[f"# BEHAVIOR: {behavior}", f"# FORMAT: {fmt}"])
        if fmt == "yaml":
            lines.append("payload:")
        for g, es in sg:
            if fmt == "yaml":
                lines.append(f"  # {g}")
                lines += [f"  - '{item(t, v)}'" for t, v in es]
            else:
                lines.append(f"# {g}")
                lines += [item(t, v) for t, v in es]
        write(f"Stash/rules/{rule}/{stem}.{ext}", lines)
