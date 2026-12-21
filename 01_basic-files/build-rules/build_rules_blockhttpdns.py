#!/usr/bin/env python3
"""同步 QuixoticHeart、MetaCubeX、VirgilClyne 的 HTTPDNS 规则，生成四个客户端的 BlockHttpDNS（拦截 HTTPDNS）规则。

三个来源全部参与合并去重。域名按 GROUPS（正则，按顺序匹配）归类，未命中的归入「其它 App 与云服务」；
IP 段统一放在「HTTPDNS 服务器 IP」分组。BROAD_NETS 中的宽泛网段不收录（写明原因），改用其它来源中的精确地址。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/BlockHttpDNS/BlockHttpDNS.list
  Stash：Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml/.list、BlockHttpDNS_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_blockhttpdns.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_blockhttpdns.py --updated 2026-12-21
  python3 01_basic-files/build-rules/build_rules_blockhttpdns.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py BlockHttpDNS 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "BlockHttpDNS"

# 来源文件名 → 原始地址（与 meta_rules.json 中 BlockHttpDNS 的 sources 保持一致）
SOURCES = {
    "QuixoticHeart_httpdns.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/httpdns.list",
    "MetaCubeX_category-httpdns-cn.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-httpdns-cn.list",
    "VirgilClyne_HTTPDNS.Block.list": "https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/ruleset/HTTPDNS.Block.list",
}

# 不收录的宽泛网段：QuixoticHeart 把单个 HTTPDNS 地址放宽成了整段腾讯云地址，会误拦同段的其它服务，
# 改用 VirgilClyne 中的精确地址（118.89.204.198/32、2402:4e00:1200:ed00:0:9089:6dac:96b6/128，知乎 HTTPDNS）
BROAD_NETS = {
    ip.ip_network("118.89.204.0/23"),
    ip.ip_network("2402:4e00:1200::/40"),
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「其它 App 与云服务」
GROUPS = [
    ("美团", r"meituan"),
    ("腾讯", r"qq\.com|weixin|qcloud|^httpdns\.pro$"),
    ("阿里巴巴", r"alicdn|aliyuncs|tbcache"),
    ("百度", r"baidu|bcelive|shifen"),
    ("华为", r"huaweicloud|dbankcloud|cdnhwc"),
    ("网易", r"163\.com|netease|yunxin"),
    ("手机厂商", r"oppomobile|heytapmobi|miui"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "其它 App 与云服务"
IP_GROUP = "HTTPDNS 服务器 IP"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def build_groups(src_dir):
    suffix, exact, v4, v6, dropped = set(), set(), [], [], []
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
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                if n in BROAD_NETS:
                    dropped.append(str(n))
                else:
                    (v4 if n.version == 4 else v6).append(n)
    if dropped:
        print(f"[跳过] 宽泛网段：{', '.join(dropped)}")

    suffix, exact = dedupe_domains(suffix, exact)
    order = [g for g, _ in GROUPS] + [REST]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    groups = [(g, buckets[g]) for g in order]
    groups.append((IP_GROUP, [("4", str(n)) for n in ip.collapse_addresses(v4)]
                   + [("6", str(n)) for n in ip.collapse_addresses(v6)]))
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 BlockHttpDNS 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
