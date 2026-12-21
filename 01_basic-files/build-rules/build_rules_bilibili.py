#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 的哔哩哔哩规则，生成四个客户端的 BiliBili 规则。

八个来源（大陆版、港澳台番剧 HMT、海外版 bilibili.tv）全部合并到一个规则中，使用时按需要切换策略。
按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「其它」分组。海外版的域名（INTL_SUFFIX、INTL_DOMAINS）
单独分组，IP 段按 INTL_NETS 分成海外与国内两组，便于识别。
EXCLUDE_SUFFIX 中的域名、EXCLUDE_NETS 中的 IP 不收录（写明原因）；PROCESS-NAME、USER-AGENT 不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/BiliBili/BiliBili.list
  Stash：Stash/rules/BiliBili/BiliBili_Domain.yaml/.list、BiliBili_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_bilibili.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_bilibili.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_bilibili.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py BiliBili 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "BiliBili"

# 来源文件名 → 原始地址（与 meta_rules.json 中 BiliBili 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_bilibili.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/bilibili.list",
    "QuixoticHeart_bilibili.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/bilibili.list",
    "LM-Firefly_BiliBili.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/BiliBili.list",
    "LM-Firefly_BiliBiliHMT.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Global-Services/BiliBiliHMT.list",
    "ACL4SSR_Bilibili.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Bilibili.list",
    "ACL4SSR_BilibiliHMT.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/BilibiliHMT.list",
    "blackmatrix7_BiliBili.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/BiliBili/BiliBili.list",
    "blackmatrix7_BiliBiliIntl.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/BiliBiliIntl/BiliBiliIntl.list",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "smtcdns.net",  # 腾讯云 CDN 调度域名，其它网站共用，已收录在 Tencent
    "mincdn.com",   # 同上，已收录在 Tencent
    "biliplus.com",  # 第三方非官方站点 BiliPlus，不属于哔哩哔哩
}

# 不收录的 IP：公共 DNS 与 HTTPDNS，其它 App 共用
EXCLUDE_NETS = [ip.ip_network(n) for n in ("119.29.29.29/32", "203.107.1.0/24")]  # DNSPod 公共 DNS、阿里云 HTTPDNS

# 海外版 bilibili.tv 的域名（含其子域名）与精确域名，归入「海外版」分组
INTL_SUFFIX = {"bilibili.tv", "biliintl.com", "biliintl.co", "bstarstatic.com", "dreamcast.hk"}
INTL_DOMAINS = {
    "p-bstarstatic.akamaized.net", "upos-bstar-mirrorakam.akamaized.net", "upos-bstar1-mirrorakam.akamaized.net",
}

# 海外 IP（RIPEstat 核对），归入「海外IP段」分组
INTL_NETS = [ip.ip_network(n) for n in (
    "103.151.150.0/23",                    # BILIBILI HK LIMITED（AS140633）
    "45.43.32.0/22", "128.1.62.0/24",      # Zenlayer（香港）
    "150.116.92.0/24", "164.52.33.0/24", "164.52.76.0/24",  # CDS Global Cloud（台湾、香港）
)]

GROUPS = [
    ("海外版", r"bilibili\.tv$|biliintl|bstar|dreamcast\.hk$"),
    ("支付", r"pay"),
    ("游戏", r"game|bigfun|dyhgames|sharejoy"),
    ("漫画", r"comic"),
    ("猫耳FM", r"maoer|missevan"),
    ("接口", r"biliapi"),
    ("CDN与视频", r"hdslb|bilivideo|bilicdn|biliimg|acgvideo|upos|ourdvsss|ksyungslb|00cdn|kunlun|yfcdn"),
    ("核心与官网", r"bilibili|^b23\.tv$|^acg\.tv$|^bili\d+\.cn$|^im9\.com$|^yo9\.com$|biligo|updream|huasheng"),
]
REST = "其它"


def under(d, sufs):
    p = d.split(".")
    return any(".".join(p[i:]) in sufs for i in range(len(p)))


def in_nets(n, nets):
    return any(n.version == x.version and n.subnet_of(x) for x in nets)


def bucket(suffix, exact, groups, rest):
    groups = [(g, re.compile(r)) for g, r in groups]
    order = [g for g, _ in groups] + [rest]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        g = next((g for g, rx in groups if rx.search(d)), rest)
        buckets[g].append(("S" if d in suffix else "D", d))
    return [(g, buckets[g]) for g in order]


def ip_group(name, v4, v6):
    return [(name, [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)])]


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
                if not in_nets(n, EXCLUDE_NETS):
                    (v4 if n.version == 4 else v6).append(n)
            # PROCESS-NAME、USER-AGENT 不收录

    suffix = {d for d in suffix if not under(d, EXCLUDE_SUFFIX)}
    exact = {d for d in exact if not under(d, EXCLUDE_SUFFIX)}
    # 来源中有的把精确域名写成 DOMAIN-SUFFIX（如 p-bstarstatic.akamaized.net），INTL_DOMAINS 统一按精确域名处理
    exact |= {d for d in suffix if d in INTL_DOMAINS}
    suffix -= INTL_DOMAINS
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    i4, i6 = [n for n in v4 if in_nets(n, INTL_NETS)], [n for n in v6 if in_nets(n, INTL_NETS)]
    v4, v6 = [n for n in v4 if not in_nets(n, INTL_NETS)], [n for n in v6 if not in_nets(n, INTL_NETS)]

    groups = (bucket(suffix, exact, GROUPS, REST) + [("关键词", [("K", k) for k in keyword])]
              + ip_group("海外IP段", i4, i6) + ip_group("IP段", v4, v6))
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 BiliBili 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
