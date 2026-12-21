#!/usr/bin/env python3
"""同步 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的抖音规则，生成四个客户端的 DouYin 规则（抖音中国大陆版）。

MetaCubeX、blackmatrix7 为抖音专用规则，全部收录；ACL4SSR、LM-Firefly 为整个字节跳动的规则：
  - ACL4SSR 全部收录，去掉混入的快手域名（EXCLUDE_SUFFIX）。
  - LM-Firefly 按文件中的 `## >>` 产品分段，只收录 LM_SECTIONS 中与抖音相关的分段（字节跳动基础服务、抖音、
    火山版、今日头条、西瓜视频）；飞书、Lark、TikTok、CapCut、剪映、番茄小说、巨量引擎等其它产品不收录。
已在 TikTok、AI 规则中的海外服务（EXCLUDE_SUFFIX）不收录，避免与 TikTok 国际版混用。
按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「字节跳动其它」分组。中文域名转成 Punycode。
来源中唯一的 IP（114.246.10.65/32）属于北京联通公网段，无法核实归属，不收录；PROCESS-NAME、USER-AGENT 不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/DouYin/DouYin.list
  Stash：Stash/rules/DouYin/DouYin_Domain.yaml/.list

用法：
  python3 01_scripts/build_douyin_rules.py                       # 在线下载来源，UPDATED 取今天
  python3 01_scripts/build_douyin_rules.py --updated 2026-12-20
  python3 01_scripts/build_douyin_rules.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py DouYin 与 gen_root_readme.py 更新 README。
"""
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "DouYin"

# 来源文件名 → 原始地址（与 rules_meta.json 中 DouYin 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_douyin.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/douyin.list",
    "ACL4SSR_ByteDance.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/ByteDance.list",
    "LM-Firefly_ByteDance.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/ByteDance.list",
    "blackmatrix7_DouYin.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/DouYin/DouYin.list",
}

# LM-Firefly ByteDance.list 中收录的分段（`## > 字节跳动` 为文件开头的字节跳动基础服务段）
LM_SECTIONS = {"字节跳动", "抖音", "抖音火山版", "火山网", "今日头条", "西瓜视频"}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "gifshow.com", "kspkg.com",  # 快手的域名，混在 ACL4SSR 的字节跳动规则中
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「字节跳动其它」
GROUPS = [
    ("汽水音乐", r"qishui"),
    ("抖音火山版", r"huoshan|hotsoon|hst8|ieshs|ieshuo"),
    ("抖音", r"douyin|aweme|amemv|^dy|duoshan|ndcpp|huaxiong|kolbuyer|betastar|cookicut|activity-wbsj|ppkankan|nextvid|ulpay|lifexue|dou\.top"),
    ("西瓜视频", r"xigua|ixgvideo"),
    ("今日头条", r"toutiao|ttjisu|wtturl|jokecommunity|neihan|wukong|feiliao"),
    ("CDN与调度", r"cdn|cache|gslb|glb|dns|toscdn|pstatp|edge|^ttbyte|^zjbyte|bytelb"),
    ("字节跳动基础服务", r"byte|zijie|snssdk|ugapk|ugh5|ugsdk|ugurl|zlinkurl|feelgood"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "字节跳动其它"

TIKTOK_LIST = "Shadowrocket/rules/TikTok/TikTok.list"
AI_LISTS = ["Shadowrocket/rules/AI/AI.list"]


def norm(d):
    d = d.strip().lower().rstrip(".")
    return d if d.isascii() else d.encode("idna").decode()


def other_suffixes():
    """TikTok、AI 规则中的域名，DouYin 不重复收录。"""
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    out = set()
    for f in [TIKTOK_LIST] + AI_LISTS:
        for line in (root / f).read_text().splitlines():
            if line.startswith(("DOMAIN-SUFFIX,", "DOMAIN,")):
                out.add(line.split(",")[1].strip().lower())
    return out


def excluded(d, extra):
    p = d.split(".")
    return any(".".join(p[i:]) in EXCLUDE_SUFFIX or ".".join(p[i:]) in extra for i in range(len(p)))


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def lm_lines(lines):
    section = None
    for s in lines:
        if s.startswith("## "):
            section = s.lstrip("#> ").strip()
        elif not s.startswith("#") and section in LM_SECTIONS:
            yield s


def build_groups(src_dir):
    suffix, exact, keyword = set(), set(), []
    for fname, url in SOURCES.items():
        if fname.startswith("LM-Firefly"):
            lines = lm_lines(read_source(fname, url, src_dir, keep_comments=True))
        else:
            lines = read_source(fname, url, src_dir)
        for s in lines:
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
            # IP-CIDR（无法核实归属）、PROCESS-NAME、USER-AGENT 不收录

    extra = other_suffixes()
    suffix = {d for d in suffix if not excluded(d, extra)}
    exact = {d for d in exact if not excluded(d, extra)}
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    keyword = [k for k in keyword if not any(o != k and o in k for o in keyword)]
    order = [g for g, _ in GROUPS] + [REST]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    groups = [(g, buckets[g]) for g in order]
    groups.append(("关键词", [("K", k) for k in keyword]))
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 DouYin 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
