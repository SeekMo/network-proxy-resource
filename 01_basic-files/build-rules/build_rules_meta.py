#!/usr/bin/env python3
"""同步 MetaCubeX、LM-Firefly、blackmatrix7 的 Facebook 规则，生成四个客户端的 Meta 规则。

三个来源全部参与合并去重。来源覆盖 Facebook、Messenger、Instagram、WhatsApp、Oculus / Meta Quest、
Meta 开源项目及大量品牌保护域名，因此按 Meta 公司命名。来源缺失的域名补在 EXTRA_SUFFIX。域名按 GROUPS 归类，未列出的归入「品牌保护与拼写变体」；
IP 段只保留落在 Meta 自有 ASN（AS32934）公告段内的条目，来源中混入的 AWS、IBM Cloud、Google、LINE 地址不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Meta/Meta.list
  Stash：Stash/rules/Meta/Meta_Domain.yaml/.list（不含关键词）、Meta_IP.yaml/.list（不含 ASN）

用法：
  python3 01_basic-files/build-rules/build_rules_meta.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_meta.py --updated 2026-12-18
  python3 01_basic-files/build-rules/build_rules_meta.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Meta 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "Meta"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Meta 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_facebook.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/facebook.list",
    "LM-Firefly_Facebook.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Facebook.list",
    "blackmatrix7_Facebook.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Facebook/Facebook.list",
}

# 不收录的域名后缀
EXCLUDE_SUFFIX = {
    "ip6.static.sl-reverse.com",  # IBM Cloud（SoftLayer）的反向解析域名，不属于 Meta
}

# 来源缺失、手动补充的域名后缀
EXTRA_SUFFIX = {
    "threads.net",  # Threads 主站，三个来源均未收录
    "threads.com",  # Threads 新主站（threads.net 已跳转到此）
}

# Meta 自有 ASN（AS32934）公告的 IPv4 段（RIPEstat announced-prefixes 聚合，2026-12-18 核对）。
# 来源中的 IP 段只有落在这些段内才收录；更新时用 RIPEstat 重新核对。
META_NETS = [ip.ip_network(n) for n in (
    "31.13.24.0/21", "31.13.64.0/18", "45.64.40.0/22", "57.141.0.0/24", "57.141.2.0/23", "57.141.4.0/23",
    "57.141.6.0/24", "57.141.8.0/24", "57.141.10.0/24", "57.141.12.0/23", "57.141.14.0/24", "57.141.16.0/22",
    "57.141.20.0/24", "57.141.22.0/24", "57.141.24.0/24", "57.144.0.0/14", "66.220.144.0/20", "69.63.176.0/20",
    "69.171.224.0/19", "74.119.76.0/22", "102.132.96.0/20", "103.4.96.0/22", "129.134.0.0/17", "157.240.0.0/17",
    "157.240.192.0/18", "163.70.128.0/17", "163.77.132.0/23", "163.77.136.0/23", "163.77.160.0/20",
    "173.252.64.0/18", "179.60.192.0/22", "185.60.216.0/22", "185.89.216.0/22", "204.15.20.0/22",
)]
META_ASN = {"32934"}  # 只收录 Meta 自有 ASN

# 分组 → 域名（按此顺序输出；来源中出现、此处未列出的域名归入「品牌保护与拼写变体」）
GROUPS = [
    ("Facebook", ["facebook.com", "facebook.net", "fb.com", "fb.me", "fb.gg", "fb.watch", "fbwat.ch", "fburl.com",
                  "facebookmail.com", "thefacebook.com", "tfbnw.net", "accountkit.com", "facebookpay.com"]),
    ("CDN与资源", ["fbcdn.com", "fbcdn.net", "fbcdn-a.akamaihd.net", "fbsbx.com", "fbsbx.net"]),
    ("Messenger", ["messenger.com", "m.me", "fbmessenger.com", "messengerdevelopers.com"]),
    ("Instagram", ["instagram.com", "cdninstagram.com", "instagr.am", "ig.me", "igcdn.com", "igsonar.com", "igtv.com",
                   "instagram-engineering.com", "instagram-press.com", "instagram-press.net", "instagram-brand.com",
                   "instagram-help.com", "instagrampartners.com"]),
    ("Threads", ["threads.com", "threads.net", "facebookthreads.net"]),
    ("WhatsApp", ["whatsapp.com", "whatsapp.net", "wa.me", "whatsappbrand.com"]),
    ("Meta与Oculus", ["meta.com", "oculus.com", "oculuscdn.com", "ocul.us", "oculusvr.com", "oculusrift.com",
                      "oculusconnect.com", "oculusforbusiness.com", "oculusblog.com", "oculusbrand.com",
                      "powersunitedvr.com"]),
    ("广告与统计", ["facebookads.com", "atdmt2.com", "atlasdmt.com", "atlasonepoint.com", "fbthirdpartypixel.com",
                    "fbthirdpartypixel.net", "fbthirdpartypixel.org", "liverail.com", "liverail.tv"]),
    ("开源与开发者", ["react.com", "reactjs.com", "reactjs.org", "recoiljs.org", "draftjs.org", "flow.org", "flowtype.org",
                      "flow.dev", "hhvm.com", "hacklang.org", "rocksdb.com", "rocksdb.net", "rocksdb.org",
                      "yogalayout.com", "componentkit.org", "buck.build", "buckbuild.com", "fasttext.cc", "botorch.org",
                      "pyrobot.org", "mcrouter.net", "mcrouter.org", "ogp.me", "opengraphprotocol.com",
                      "opengraphprotocol.org", "parse.com", "makeitopen.com", "atscaleconference.com", "f8.com"]),
    ("收购与其它业务", ["workplace.com", "workplaceusecases.com", "crowdtangle.com", "friendfeed.com", "friendfeed-api.com",
                        "friendfeed-media.com", "friendfeedmedia.com", "internet.org", "i.org", "freebasics.com",
                        "freebasics.net", "expresswifi.com", "terragraph.com", "redkix.com", "midentsolutions.com",
                        "faciometrics.com", "gameroom.com", "sportstream.com", "thefind.com", "nextstop.com"]),
]
REST = "品牌保护与拼写变体"


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6, asn, dropped = set(), set(), [], [], [], [], []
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
            elif t == "IP-ASN":
                if v in META_ASN:
                    asn.append(v)
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                if n.version == 6:
                    v6.append(n)
                elif any(n.subnet_of(m) for m in META_NETS):
                    v4.append(n)
                else:
                    dropped.append(str(n))
    if dropped:
        print(f"[跳过] 不在 Meta 自有段内的 IP：{len(dropped)} 条")

    suffix |= EXTRA_SUFFIX
    suffix -= EXCLUDE_SUFFIX
    exact -= EXCLUDE_SUFFIX
    suffix, exact = dedupe_domains(suffix, exact)
    doms = suffix | exact
    groups, seen = [], set()
    for g, names in GROUPS:
        groups.append((g, [("S" if d in suffix else "D", d) for d in names if d in doms]))
        seen.update(names)
    rest = sorted(doms - seen, key=domain_sort_key)
    groups.append((REST, [("S" if d in suffix else "D", d) for d in rest]))
    groups += [
        ("关键词", [("K", k) for k in dict.fromkeys(keyword)]),
        ("IP段", [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)]),
        ("自治系统", [("A", a) for a in dict.fromkeys(asn)]),
    ]
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 Meta 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
