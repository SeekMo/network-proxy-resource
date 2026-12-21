#!/usr/bin/env python3
"""同步 MetaCubeX、LM-Firefly、blackmatrix7 的百度规则，生成四个客户端的 Baidu 规则。

三个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「百度其它」分组。
EXCLUDE_SUFFIX 中的域名不收录（已独立运营或出售的公司，写明原因）；中文域名转成 Punycode。来源中没有 IP 段。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Baidu/Baidu.list
  Stash：Stash/rules/Baidu/Baidu_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_baidu.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_baidu.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_baidu.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Baidu 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Baidu"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Baidu 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_baidu.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/baidu.list",
    "LM-Firefly_BaiDu.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/BaiDu.list",
    "blackmatrix7_Baidu.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Baidu/Baidu.list",
}

# 不收录的域名（含其子域名）：已从百度分拆独立运营或已出售的公司
EXCLUDE_SUFFIX = {
    "zuoyebang.com", "zuoyebang.cc", "zybang.com",  # 作业帮，已独立运营（百度仅为股东）
    "qianqian.com", "taihe.com", "ttplayer.com", "dmhmusic.com", "submusic.cn", "youyou.com", "youyou001.com",  # 太和音乐（千千音乐、千千静听），原百度音乐已出售
    "17swan.com", "37swan.com", "swan366.com",  # 悠洋游戏，原百度游戏已出售
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「百度其它」
GROUPS = [
    ("品牌顶级域", r"^baidu$"),
    ("金融与支付", r"dxm|duxiaoman|baifae|xianfae|baifubao|combofin|baidu-bank|baiduxiaodai|baihang|du-?xiaomai|wallet"),
    ("百度智能云", r"bce|bcebos|bdcloud|bdydns|bdycdn|yuncdn|baiduyun|jomo|antpcdn|duapp|xdrtc|yunjiasu|cdn|dns|clouda|bae"),
    ("网盘与文库", r"pcs|pan|netdisk|wenku"),
    ("贴吧", r"tieba"),
    ("hao123", r"hao123|hao222|hao360"),
    ("好看视频与小度", r"haokan|xiaodu|dueros|duer"),
    ("Apollo 与智能驾驶", r"apollo|yoojia|jidu"),
    ("核心与官网", r"baidu|bdstatic|bdimg|shifen|dwz|duurl|bdurl|mipcdn|smartapps|bdtjrcv|aipage|baiducontent"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "百度其它"


def excluded(d):
    p = d.split(".")
    return any(".".join(p[i:]) in EXCLUDE_SUFFIX for i in range(len(p)))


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

    suffix = {d for d in suffix if not excluded(d)}
    exact = {d for d in exact if not excluded(d)}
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
    args = parse_args("生成四个客户端的 Baidu 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
