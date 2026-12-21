#!/usr/bin/env python3
"""同步 MetaCubeX、LM-Firefly、blackmatrix7 的 GitHub 规则，生成四个客户端的 GitHub 规则。

三个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「品牌、活动与其它」分组。
EXCLUDE_SUFFIX 中的域名（含子域名）不收录（写明原因）。来源中没有 IP 段。
GitHub 从 Microsoft 规则中拆出：build_rules_microsoft.py 用本脚本的 is_github() 排除这些域名，两个规则互不重复。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/GitHub/GitHub.list
  Stash：Stash/rules/GitHub/GitHub_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_github.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_github.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_github.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py GitHub 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "GitHub"

# 来源文件名 → 原始地址（与 meta_rules.json 中 GitHub 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_github.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/github.list",
    "LM-Firefly_Github.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Github.list",
    "blackmatrix7_GitHub.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/GitHub/GitHub.list",
}

# 不收录的域名（含其子域名）：已在 AI/Microsoft 规则中的 GitHub Copilot 域名
EXCLUDE_SUFFIX = {
    "githubcopilot.com",
    "copilotprodattachments.blob.core.windows.net",
    "production-copilot-host-westus.webpubsub.azure.com",
}

# 属于 GitHub 的域名（Microsoft 规则据此排除，与本规则的来源保持一致）
GITHUB_RX = re.compile(
    r"github|^npm|\.npm\.|npm\.community$|^ghcr\.io$|^ghe\.com$|^git\.io$|^gh\.io$|myoctocat|octocaptcha"
    r"|dependabot|^atom\.io$|opensource\.guide$|^repo\.new$|rawgit|^productionresultssa\d+\.blob\.core\.windows\.net$"
)


def is_github(d):
    return bool(GITHUB_RX.search(d))


# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「品牌、活动与其它」
GROUPS = [
    ("第三方托管", r"\.(amazonaws\.com|aliyuncs\.com|fastly\.net|arkoselabs\.com|windows\.net)$|rawgit"),
    ("主站与服务", r"^(github\.com|github\.dev|githubapp\.com|githubpreview\.dev|ghe\.com|github\.ai|gh\.io|git\.io|repo\.new|githubstatus\.com|githubsupport\.com)$"),
    ("静态资源与用户内容", r"^(githubassets\.com|githubusercontent\.com|github\.io|ghcr\.io)$"),
    ("npm", r"npm"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "品牌、活动与其它"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def excluded(d):
    p = d.split(".")
    return any(".".join(p[i:]) in EXCLUDE_SUFFIX for i in range(len(p)))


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
                (v4 if n.version == 4 else v6).append(n)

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
    args = parse_args("生成四个客户端的 GitHub 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
