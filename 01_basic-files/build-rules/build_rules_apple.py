#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、Loyalsoldier 的 Apple 规则，生成四个客户端的 Apple 规则。

四个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「品牌保护与其它」分组，EXCLUDE_SUFFIX 中的域名不收录（写明原因）。
中文域名统一转成 Punycode（来源中同时写了中文与 Punycode 两种形式，转换后去重）；PROCESS-NAME 不收录。
IP 段只保留落在 Apple 自有 ASN（AS714）公告段（APPLE_NETS / APPLE_NETS6）内的条目，来源中混入的 Verizon、Level 3 地址与未公告的旧 Claris 段不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Apple/Apple.list
  Stash：Stash/rules/Apple/Apple_Domain.yaml/.list、Apple_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_apple.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_apple.py --updated 2026-12-19
  python3 01_basic-files/build-rules/build_rules_apple.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Apple 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Apple"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Apple 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_apple.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/apple.list",
    "QuixoticHeart_apple.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/apple.list",
    "LM-Firefly_Apple.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Apple.list",
    "Loyalsoldier_apple.txt": "https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/apple.txt",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "crashlytics.com",  # Crashlytics 已归 Google（Firebase），已收录在 Google 规则
    "digicert.cn",  # 证书厂商 DigiCert 的中国站，不属于 Apple（QuixoticHeart 收录）
    "cp4.cloudflare.com",  # Cloudflare 的通用子域名，不是 Apple 专用（QuixoticHeart 收录）
}

# Apple 自有 ASN（AS714）公告的 IPv4 段（RIPEstat announced-prefixes 合并后的结果）
APPLE_NETS = [ip.ip_network(n) for n in (
    "17.0.0.0/8", "57.102.0.0/15", "65.199.22.0/23", "139.178.128.0/18", "144.178.0.0/18",
)]
# AS714 公告的 IPv6 段（RIPEstat 核对，各段下公告的是 /48 等更细的前缀）
APPLE_NETS6 = [ip.ip_network(n) for n in (
    "2403:300::/32", "2620:149::/32", "2a01:b740::/32", "2a01:b747::/32",
)]

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「品牌保护与其它」
GROUPS = [
    ("核心与官网", r"^(apple\.com|apple\.co|appleid\.com|me\.com|mac\.com|aaplimg\.com|apple-dns\.net|apple-dns\.com)$"),
    ("第三方CDN托管", r"\.(akadns\.net|edgekey\.net|akamaized\.net|omtrdc\.net|amazonaws\.com)$"),
    ("中国大陆域名", r"\.cn$"),
    ("iCloud", r"icloud|cloudkit"),
    ("App Store与媒体", r"itunes|mzstatic|appstore|app-store|apple\.news|applemusic|apple-music|music\.apple|appletv|apple-tv|apple\.tv|tvos|podcast|ibook|apple-books|applebooks|fitness|arcade"),
    ("系统与网络服务", r"cdn-apple|apple-cdn|apple-dns|appledns|apple-mapkit|apple-maps|ls-apple|push-apple|origin-apple|apple-livephotos|livephotos|apple-cloud|safebrowsing|apple-relay"),
    ("开发者", r"swift|xcode|webkit|testflight|developer|cocoa|researchkit|carekit|healthkit|homekit|arkit|insidear|webobjects|darwin|macos"),
    ("硬件与产品", r"iphone|ipad|ipod|imac|macbook|airpod|airport|homepod|watch|vision|faceid|faceshift|earpod|ecgapp|retina"),
    ("Beats", r"beats|monster|drdre|dre"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "品牌保护与其它"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def excluded(d):
    p = d.split(".")
    return any(".".join(p[i:]) in EXCLUDE_SUFFIX for i in range(len(p)))


def norm(d):
    d = d.strip().lower().rstrip(".")
    return d.encode("idna").decode() if not d.isascii() else d


def build_groups(src_dir):
    suffix, exact, v4, v6 = set(), set(), [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
            if fname.startswith("MetaCubeX"):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
                (suffix.add(norm(s[2:])) if s.startswith("+.") else exact.add(norm(s)))
                continue
            if fname.startswith("Loyalsoldier"):  # Surge DOMAIN-SET：.x 为后缀，否则为精确域名
                (suffix.add(norm(s[1:])) if s.startswith(".") else exact.add(norm(s)))
                continue
            t, v = [x.strip() for x in s.split(",")[:2]]
            if t == "DOMAIN-SUFFIX":
                suffix.add(norm(v))
            elif t == "DOMAIN":
                exact.add(norm(v))
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                if n.version == 4 and any(n.subnet_of(a) for a in APPLE_NETS):
                    v4.append(n)
                elif n.version == 6 and any(n.subnet_of(a) for a in APPLE_NETS6):
                    v6.append(n)
            # PROCESS-NAME 不收录

    suffix = {d for d in suffix if not excluded(d)}
    exact = {d for d in exact if not excluded(d)}
    suffix, exact = dedupe_domains(suffix, exact)
    order = [g for g, _ in GROUPS] + [REST]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    groups = [(g, buckets[g]) for g in order]
    groups.append(("IP段", [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)]))
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 Apple 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
