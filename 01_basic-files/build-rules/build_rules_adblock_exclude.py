#!/usr/bin/env python3
"""同步 ACL4SSR BanAD 与 LM-Firefly Adblock，排除误拦条目后生成四个客户端的 AdBlock 规则。

输出（规则文件格式见 AGENTS.md「分流规则格式」）：
  Shadowrocket / Loon / QuantumultX : <客户端>/rules/AdBlock/AdBlock.list
  Stash                             : Stash/rules/AdBlock/AdBlock_Domain.yaml / .list、AdBlock_IP.yaml / .list

处理：两个来源合并去重，去掉 EXCLUDE_KEYWORD / EXCLUDE_SUFFIX 中会误拦正常服务的条目，
再去掉被上级后缀覆盖的子域名、聚合 IP 段。Loyalsoldier 的 reject 规则只列在 meta_rules.json
的数据来源中，不参与合并。

用法：
  python3 01_basic-files/build-rules/build_rules_adblock_exclude.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_adblock_exclude.py --updated 2026-12-17
  python3 01_basic-files/build-rules/build_rules_adblock_exclude.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py AdBlock 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "AdBlock"

# 来源文件名 → 原始地址（与 meta_rules.json 中 AdBlock 的 sources 保持一致）
SOURCES = {
    "BanAD.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/BanAD.list",
    "Adblock.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Adblock/Adblock.list",
}

# 会误拦正常服务的条目，同步时排除
EXCLUDE_KEYWORD = {
    "admobile",   # 命中 autocadmobile.com
    "adsystem",   # 命中 naiadsystems.com（amazon-adsystem.com 已有后缀条目）
    "adservice",  # 命中 geeksquadservices.org（googleadservices.com 已有后缀条目）
}
EXCLUDE_SUFFIX = {
    "lufax.com",      # 陆金所主域
    "gvt2.com",       # Google 基础设施域名
    "amplitude.com",  # 数据分析平台，产品官网同域
    "marketo.com",    # 营销平台，产品官网同域
}


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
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
            else:
                raise SystemExit(f"{fname} 中有未处理的规则类型：{s}")

    keyword = [k for k in dict.fromkeys(keyword) if k not in EXCLUDE_KEYWORD]
    suffix, exact = dedupe_domains(suffix - EXCLUDE_SUFFIX, exact - EXCLUDE_SUFFIX)
    doms = sorted(suffix | exact, key=domain_sort_key)
    v4, v6 = list(ip.collapse_addresses(v4)), list(ip.collapse_addresses(v6))
    groups = [
        ("广告与追踪域名", [("S" if d in suffix else "D", d) for d in doms]),
        ("广告关键词", [("K", k) for k in keyword]),
        ("广告 IP", [("4", str(n)) for n in v4] + [("6", str(n)) for n in v6]),
    ]
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 AdBlock 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated)
    write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated)


if __name__ == "__main__":
    main()
