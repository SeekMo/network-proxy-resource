#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、blackmatrix7 的 PayPal 规则，生成四个客户端的 PayPal 规则。

四个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「品牌保护与拼写变体」分组。
中文域名统一转成 Punycode（来源中同时写了中文与 Punycode 两种形式，转换后去重）；USER-AGENT 不收录。来源中没有 IP 段。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/PayPal/PayPal.list
  Stash：Stash/rules/PayPal/PayPal_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_paypal.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_paypal.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_paypal.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py PayPal 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "PayPal"

# 来源文件名 → 原始地址（与 meta_rules.json 中 PayPal 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_paypal.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/paypal.list",
    "QuixoticHeart_paypal.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/paypal.list",
    "LM-Firefly_PayPal.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/PayPal.list",
    "blackmatrix7_PayPal.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/PayPal/PayPal.list",
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「品牌保护与拼写变体」
GROUPS = [
    ("第三方托管", r"\.amazonaws\.com$"),
    ("中国大陆业务", r"\.cn$|anfutong|beibao"),
    ("核心与官网", r"^(paypal\.com|paypalobjects\.com|paypal\.me|paypalme\.com|pypl\.com|paypal-status\.com|paypal-community\.com|paypalcommunity\.com|paypal\.[a-z]{2}|paypal\.com\.[a-z]{2})$"),
    ("Braintree", r"braintree|briantree"),
    ("Venmo", r"venmo"),
    ("Xoom", r"xoom"),
    ("PayPal Credit", r"billmelater|bill-safe|bml\.info|paypalcredit|loanbuilder|swift(capital|financial|bank)"),
    ("收购与开发者", r"simility|paydiant|card\.io|krakenjs|paypal-engineering|devtools-paypal|paypal-labs|paypallabs|paypal-innovationlab|paypalgivingfund"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "品牌保护与拼写变体"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def norm(d):
    d = d.strip().lower().rstrip(".")
    return d if d.isascii() else d.encode("idna").decode()


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
            if fname.startswith("MetaCubeX"):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
                (suffix.add(norm(s[2:])) if s.startswith("+.") else exact.add(norm(s)))
                continue
            t, v = [x.strip() for x in s.split(",")[:2]]
            if t == "DOMAIN-SUFFIX":
                suffix.add(norm(v))
            elif t == "DOMAIN":
                exact.add(norm(v))
            elif t == "DOMAIN-KEYWORD":
                keyword.append(v.lower())
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                (v4 if n.version == 4 else v6).append(n)
            # USER-AGENT 不收录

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
    args = parse_args("生成四个客户端的 PayPal 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
