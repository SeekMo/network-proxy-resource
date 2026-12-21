#!/usr/bin/env python3
"""同步 MetaCubeX、blackmatrix7 的小红书规则，生成四个客户端的 XiaoHongShu 规则。

两个来源全部参与合并去重，按 GROUPS 归类，未列出的归入「其它」。来源除小红书自身域名外，还收录了第三方风控服务
数美科技（fengkongcloud.com），该服务也被其它 App 使用，归入单独的分组便于识别。来源中没有 IP 段与关键词。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/XiaoHongShu/XiaoHongShu.list
  Stash：Stash/rules/XiaoHongShu/XiaoHongShu_Domain.yaml/.list、XiaoHongShu_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_xiaohongshu.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_xiaohongshu.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_xiaohongshu.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py XiaoHongShu 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "XiaoHongShu"

# 来源文件名 → 原始地址（与 meta_rules.json 中 XiaoHongShu 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_xiaohongshu.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/xiaohongshu.list",
    "blackmatrix7_XiaoHongShu.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/XiaoHongShu/XiaoHongShu.list",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = set()

# 分组 → 域名（含子域名），按顺序归类；未列出的归入「其它」
GROUPS = [
    ("核心与官网", {"xiaohongshu.com", "xhslink.com", "redelight.cn"}),
    ("CDN与静态资源", {"xhscdn.com", "xhscdn.net", "xhsrcdn.com"}),
    ("RedNote 国际版", {"rednote.com", "rednote.com.my", "rednotecdn.com", "rnote.com"}),
    ("点点", {"askdiandian.com", "diandianlife.top"}),
    ("第三方风控", {"fengkongcloud.com"}),
]
REST = "其它"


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
    args = parse_args("生成四个客户端的 XiaoHongShu 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
