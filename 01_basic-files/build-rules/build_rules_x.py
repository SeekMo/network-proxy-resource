#!/usr/bin/env python3
"""同步 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的 Twitter 规则，生成四个客户端的 X（X/Twitter）规则。

四个来源全部参与合并去重，按 GROUPS 归类，未归类的新域名进入「其它」分组，便于发现后补进 GROUPS。
EXCLUDE_SUFFIX 中的域名不收录（写明原因）。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/X/X.list
  Stash：Stash/rules/X/X_Domain.yaml/.list（不含关键词）、X_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_x.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_x.py --updated 2026-12-18
  python3 01_basic-files/build-rules/build_rules_x.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py X 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "X"

# 来源文件名 → 原始地址（与 meta_rules.json 中 X 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_twitter.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/twitter.list",
    "ACL4SSR_Twitter.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Twitter.list",
    "LM-Firefly_Twitter.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Twitter.list",
    "blackmatrix7_Twitter.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Twitter/Twitter.list",
}

# 不收录的域名后缀
EXCLUDE_SUFFIX = {
    "grok.com",  # xAI 的 Grok，已收录在 AI/xAI，避免与 AI 规则的策略冲突
}

# 分组 → 域名后缀（按此顺序输出；来源中出现、此处未列出的域名归入「其它」）
GROUPS = [
    ("核心与生态", ["x.com", "twitter.com", "t.co", "twitter.jp", "twitter.biz", "twttr.com", "twttr.net",
                "twitterinc.com", "twittercommunity.com", "twitterflightschool.com", "twitteroauth.com",
                "twitterstat.us", "tweetdeck.com"]),
    ("媒体与CDN", ["twimg.com", "twimg.co", "twimg.org", "twvid.com", "twitpic.com", "cms-twdigitalassets.com",
                "twtrdns.net", "twitter.map.fastly.net"]),
    ("广告与统计", ["ads-twitter.com", "tellapart.com"]),
    ("Periscope与Vine", ["periscope.tv", "pscp.tv", "vine.co"]),
]


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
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
                n = ip.ip_network(v, strict=False)  # 规范化写错的网络地址（如 104.244.42.0/21）
                (v4 if n.version == 4 else v6).append(n)

    suffix -= EXCLUDE_SUFFIX
    exact -= EXCLUDE_SUFFIX
    suffix, exact = dedupe_domains(suffix, exact)
    doms = suffix | exact
    groups, seen = [], set()
    for g, names in GROUPS:
        es = [("S" if d in suffix else "D", d) for d in names if d in doms]
        seen.update(names)
        groups.append((g, es))
    rest = sorted(doms - seen, key=domain_sort_key)
    groups.append(("其它", [("S" if d in suffix else "D", d) for d in rest]))
    groups += [
        ("关键词", [("K", k) for k in dict.fromkeys(keyword)]),
        ("IP段", [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)]),
    ]
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 X（X/Twitter）规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
