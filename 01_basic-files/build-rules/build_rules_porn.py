#!/usr/bin/env python3
"""同步 MetaCubeX、ACL4SSR、LM-Firefly 的成人网站规则，生成四个客户端的 Porn 规则。

三个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「成人网站」分组。
EXCLUDE_SUFFIX 中的域名不收录（写明原因），EXTRA_SUFFIX 为手动补充；PROCESS-NAME 不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Porn/Porn.list
  Stash：Stash/rules/Porn/Porn_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_porn.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_porn.py --updated 2026-12-19
  python3 01_basic-files/build-rules/build_rules_porn.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Porn 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Porn"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Porn 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_category-porn.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-porn.list",
    "ACL4SSR_Porn.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Porn.list",
    "LM-Firefly_Porn.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Porn.list",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "10bet.com", "1xbet.cm", "1xbet.co.ke", "df-bet.com",  # 博彩网站，并非成人网站
}

# 来源缺失、手动补充的域名后缀
EXTRA_SUFFIX = {
    "xxx", "sex",  # ICM Registry 运营的成人专用顶级域（与来源中的 .adult、.porn 同属一家），来源未收录整个顶级域
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「成人网站」
GROUPS = [
    ("成人顶级域", r"^(adult|porn|sex|xxx)$"),
    ("第三方托管子域名", r"\.b-cdn\.net$|\.amazonaws\.com$"),
    ("直播", r"chaturbate|stripchat|stripst|bongacams|livejasmin|myfreecams|camsoda|cam4|flirt4free|imlive|xlovecam"),
    ("动漫与同人", r"hentai|comic|manga|doujin|dlsite|getchu|iwara|rule34|^ci-en\.|skeb|anime|hanime|jmcomic|furaffinity"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "成人网站"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def excluded(d):
    p = d.split(".")
    return any(".".join(p[i:]) in EXCLUDE_SUFFIX for i in range(len(p)))


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(EXTRA_SUFFIX), set(), [], [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
            if s.startswith("+."):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
                suffix.add(s[2:].lower())
                continue
            if "," not in s:
                exact.add(s.lower())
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
            # PROCESS-NAME 不收录

    suffix = {d for d in suffix if not excluded(d)}
    exact = {d for d in exact if not excluded(d)}
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    keyword = [k for k in keyword if not any(o != k and o in k for o in keyword)]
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
    args = parse_args("生成四个客户端的 Porn 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
