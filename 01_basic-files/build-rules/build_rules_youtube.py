#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 的 YouTube 规则，生成四个客户端的 YouTube 规则。

五个来源全部参与合并去重，按 GROUPS 归类，未归类的新域名进入「其它」分组。整理时：
  - SHARED_SUFFIX 是 Google 其它服务共用的域名，留在 Google 规则，本规则只收录其中 YouTube 专用的子域名；
  - EXTRA_SUFFIX 是来源缺失、手动补充的域名；
  - IP 段为 Google（AS15169）中 YouTube 使用的段，Google 规则不再收录（见 build_rules_google.py 的 YOUTUBE_IPS）；
  - USER-AGENT 不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/YouTube/YouTube.list
  Stash：Stash/rules/YouTube/YouTube_Domain.yaml/.list（不含关键词）、YouTube_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_youtube.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_youtube.py --updated 2026-12-19
  python3 01_basic-files/build-rules/build_rules_youtube.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py YouTube 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "YouTube"

# 来源文件名 → 原始地址（与 meta_rules.json 中 YouTube 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_youtube.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/youtube.list",
    "QuixoticHeart_youtube.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/youtube.list",
    "LM-Firefly_YouTube.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Global-Services/YouTube.list",
    "ACL4SSR_YouTube.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/YouTube.list",
    "blackmatrix7_YouTube.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/YouTube/YouTube.list",
}

# Google 其它服务共用的域名：不收录整条后缀，留在 Google 规则（YouTube 专用的子域名如 yt3.ggpht.com 仍收录）
SHARED_SUFFIX = {
    "ggpht.com", "ggpht.cn",  # 同时承载 Google Play、Google Photos 等的图片
    "gvt1.com", "gvt2.com",   # Chrome、Play 商店等的更新下载与网络探测
    "video.google.com",       # Google 视频搜索
}

# 来源缺失、手动补充的域名后缀
EXTRA_SUFFIX = {
    "xn--ngstr-lra8j.com",  # YouTube 视频流的备用域名（来自 Google 来源中的 YouTube 条目），Google 规则不收录
}

# 分组 → 精确列表或正则，按顺序匹配；未命中的归入「其它」
GROUPS = [
    ("核心与生态", {"youtube.com", "youtu.be", "yt.be", "youtube", "youtube-nocookie.com", "youtube-3rd-party.com",
                "withyoutube.com", "youtubekids.com", "youtubegaming.com", "youtubeeducation.com",
                "youtubefanfest.com", "youtubemobilesupport.com"}),
    ("视频与CDN", {"googlevideo.com", "xn--ngstr-lra8j.com", "ytimg.com", "yt3.ggpht.com", "yt3.googleusercontent.com"}),
    ("接口", re.compile(r"\.googleapis\.com$|\.l\.google\.com$")),
    ("YouTube Go", re.compile(r"^youtubego\.")),
    ("各国站点", re.compile(r"^youtube\.")),
]
REST = "其它"


def classify(d):
    for g, rule in GROUPS:
        if (d in rule) if isinstance(rule, set) else rule.search(d):
            return g
    return REST


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(EXTRA_SUFFIX), set(), [], [], []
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
                n = ip.ip_network(v, strict=False)
                (v4 if n.version == 4 else v6).append(n)
            # USER-AGENT 不收录

    suffix -= SHARED_SUFFIX
    exact -= SHARED_SUFFIX
    suffix, exact = dedupe_domains(suffix, exact)
    order = [g for g, _ in GROUPS] + [REST]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    groups = [(g, buckets[g]) for g in order]
    groups += [
        ("关键词", [("K", k) for k in dict.fromkeys(keyword)]),
        ("IP段", [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)]),
    ]
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 YouTube 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
