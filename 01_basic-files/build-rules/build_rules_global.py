#!/usr/bin/env python3
"""同步 blackmatrix7 的 Global 规则，生成四个客户端的 Global（国际代理）规则。

只同步 blackmatrix7；MetaCubeX、LM-Firefly、Loyalsoldier、ACL4SSR 的同类规则只列在 meta_rules.json
的数据来源中，不参与合并。去掉被上级后缀覆盖的子域名、聚合 IP 段；USER-AGENT 不收录。

输出（四个客户端相同的两个文件，Stash 另有 .yaml）：
  <客户端>/rules/Global/Global_Domain.list   域名、关键词（Stash 不含关键词）
  <客户端>/rules/Global/Global_IP.list       IPv4、IPv6 段

用法：
  python3 01_basic-files/build-rules/build_rules_global.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_global.py --updated 2026-12-17
  python3 01_basic-files/build-rules/build_rules_global.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Global 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Global"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Global 的 blackmatrix7 来源保持一致）
SOURCES = {
    "blackmatrix7_Global_Domain.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Global/Global_Domain.list",
    "blackmatrix7_Global.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Global/Global.list",
}


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
    for s in read_source("blackmatrix7_Global_Domain.list", SOURCES["blackmatrix7_Global_Domain.list"], src_dir):
        s = s.lower()
        (suffix.add(s[1:]) if s.startswith(".") else exact.add(s))
    for s in read_source("blackmatrix7_Global.list", SOURCES["blackmatrix7_Global.list"], src_dir):
        t, v = s.split(",")[:2]
        v = v.strip()
        if t == "DOMAIN-SUFFIX":
            suffix.add(v.lower())
        elif t == "DOMAIN":
            exact.add(v.lower())
        elif t == "DOMAIN-KEYWORD":
            keyword.append(v.lower())
        elif t in ("IP-CIDR", "IP-CIDR6"):
            n = ip.ip_network(v, strict=False)
            (v4 if n.version == 4 else v6).append(n)
        # USER-AGENT 不收录

    suffix, exact = dedupe_domains(suffix, exact)
    doms = sorted(suffix | exact, key=domain_sort_key)
    v4, v6 = list(ip.collapse_addresses(v4)), list(ip.collapse_addresses(v6))
    groups = [
        ("域名", [("S" if d in suffix else "D", d) for d in doms]),
        ("关键词", [("K", k) for k in dict.fromkeys(keyword)]),
        ("IPv4", [("4", str(n)) for n in v4]),
        ("IPv6", [("6", str(n)) for n in v6]),
    ]
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 Global 规则")
    groups = build_groups(args.src)
    for kind, types, beh in (("Domain", "DSK", "domain"), ("IP", "46", "ipcidr")):
        stem = f"{NAME}_{kind}"
        write_list(NAME, stem, only(groups, types), args.updated)
        write_stash(NAME, stem, groups, beh, args.updated)


if __name__ == "__main__":
    main()
