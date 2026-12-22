#!/usr/bin/env python3
"""同步 MetaCubeX 的 IP 归属地检测规则，生成四个客户端的 IPGeo 规则。

来源为 geosite category-ip-geo-detect（来自 v2fly 社区域名库），收录查询出口 IP、归属地、IPv6 连通性与 DNS 泄漏的网站和接口，
全部收录，按 GROUPS（正则，按顺序匹配）归类，未命中的归入「IP 查询与归属地」。来源中只有域名，没有 IP 段与关键词。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/IPGeo/IPGeo.list
  Stash：Stash/rules/IPGeo/IPGeo_Domain.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_ipgeo.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_ipgeo.py --updated 2026-12-22
  python3 01_basic-files/build-rules/build_rules_ipgeo.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py IPGeo 与 gen_root_readme.py 更新 README。
"""
import re

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "IPGeo"

# 来源文件名 → 原始地址（与 meta_rules.json 中 IPGeo 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_category-ip-geo-detect.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-ip-geo-detect.list",
}

# 不使用 .cn 的国内站点：v2fly 源文件中标为 @cn 的域名，另加 ipip.net
CN_SITES = {
    "chaip.me", "cip.cc", "cz88.net", "getmyip.top", "ifconfig.cc", "ip.plus", "ip111.com", "ip123.top", "ip138.com",
    "ip77.net", "ip99.com", "ipchaxun.net", "ipip.net", "ipip.top", "ipjiance.com", "iplark.com", "ip.3322.net",
    "ip.kutool.com", "ip.plyz.net", "ip.taobao.com", "ipv6test.wcode.net", "mip.chinaz.com", "whois.pconline.com.cn",
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「IP 查询与归属地」
GROUPS = [
    ("国内查询站点", r"\.cn$|^(" + "|".join(re.escape(d) for d in sorted(CN_SITES)) + r")$"),
    ("IPv6 连通性测试", r"test-?ipv6|ipv6-?test|v6test|version6|^sixte\.st$|^ipv6ready\.me$"),
    ("DNS 泄漏与浏览器指纹", r"dnsleak|dnscheck|ipleak|whatileak|browserleaks|browserscan|webrtc|pixelscan|webbrowsertools|deviceinfo|^bash\.ws$|icanhazdns"),
    ("IP 记录短链", r"^iplogger\.|^grabify\.|^ipgrabb?er\.ru$|^(2no\.co|yip\.su|iplis\.ru|ezstat\.ru|wl\.gl)$"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "IP 查询与归属地"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def build_groups(src_dir):
    suffix, exact = set(), set()
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
            (suffix.add(s[2:].lower()) if s.startswith("+.") else exact.add(s.lower()))

    suffix, exact = dedupe_domains(suffix, exact)
    order = [REST] + [g for g, _ in GROUPS]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    return [(g, buckets[g]) for g in order if buckets[g]]


def main():
    args = parse_args("生成四个客户端的 IPGeo 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)


if __name__ == "__main__":
    main()
