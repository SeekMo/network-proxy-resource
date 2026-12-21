#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、iab0x00 的 Talkatone 规则，生成四个客户端的 Talkatone 规则。

三个来源全部参与合并去重，按 GROUPS 归类，未列出的归入「其它依赖」。来源除 Talkatone 自身域名外，
还收录了 App 内广告、归因统计、IP 定位等第三方服务，这些服务也被其它 App 使用，归入单独的分组便于识别。
EXCLUDE_SUFFIX 中的域名不收录（写明原因）。IP 段为 Talkatone 服务器所在的托管商 /24 段，不收录托管商的整个 ASN。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Talkatone/Talkatone.list
  Stash：Stash/rules/Talkatone/Talkatone_Domain.yaml/.list、Talkatone_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_talkatone.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_talkatone.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_talkatone.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Talkatone 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Talkatone"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Talkatone 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_talkatone.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/talkatone.list",
    "QuixoticHeart_talkatone.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/talkatone.list",
    "iab0x00_Talkatone.txt": "https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Talkatone.txt",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "cohere.com",  # AI 公司 Cohere，已收录在 AI/Others 规则
    "crashlytics.com",  # Google Firebase 的崩溃统计 SDK，几乎所有 App 共用，已收录在 Google 规则（QuixoticHeart 收录）
    "tenor.com",  # Google 旗下的 GIF 服务，Gboard 等众多 App 共用，已收录在 Google 规则
}

# 分组 → 域名（含子域名），按顺序归类；未列出的归入「其它依赖」
GROUPS = [
    ("核心与官网", {"talkatone.com", "tktn.at", "tktn.be"}),
    ("广告与统计", {"agkn.com", "inmobi.com", "inner-active.mobi", "kochava.com", "mobilefuse.com"}),
    ("IP定位", {"ip-api.com"}),
]
REST = "其它依赖"


def in_set(d, s):
    p = d.split(".")
    return any(".".join(p[i:]) in s for i in range(len(p)))


def classify(d):
    for g, s in GROUPS:
        if in_set(d, s):
            return g
    return REST


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
            if fname.startswith("MetaCubeX"):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
                (suffix.add(s[2:].lower()) if s.startswith("+.") else exact.add(s.lower()))
                continue
            t, v = [x.strip() for x in s.split(",")[:2]]
            if t == "DOMAIN-SUFFIX":
                suffix.add(v.lower())
            elif t == "DOMAIN":
                exact.add(v.lower())
            elif t == "DOMAIN-KEYWORD":
                keyword.append(v.lower())
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                (v4 if n.version == 4 else v6).append(n)

    suffix = {d for d in suffix if not in_set(d, EXCLUDE_SUFFIX)}
    exact = {d for d in exact if not in_set(d, EXCLUDE_SUFFIX)}
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    order = [g for g, _ in GROUPS] + [REST]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    groups = [(g, buckets[g]) for g in order]
    groups += [
        ("关键词", [("K", k) for k in keyword]),
        ("IP段", [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)]),
    ]
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 Talkatone 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
