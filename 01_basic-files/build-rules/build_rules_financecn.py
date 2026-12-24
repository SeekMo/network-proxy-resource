#!/usr/bin/env python3
"""同步 MetaCubeX 的国内金融域名（geosite category-finance@cn），生成四个客户端的 FinanceCN 规则。

来源全部收录，内容是 Visa、Mastercard、PayPal 等境外支付机构面向中国大陆的 .cn 站点；国内银行与银联由 BankCN 规则提供。
EXTRA_SUFFIX 是来源缺失、逐个核实归属后手工补充的国内支付、证券域名。
域名按 GROUPS（正则，按顺序匹配）归类，未命中的归入「其它」。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/FinanceCN/FinanceCN.list
  Stash：Stash/rules/FinanceCN/FinanceCN_Domain.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_financecn.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_financecn.py --updated 2026-12-24
  python3 01_basic-files/build-rules/build_rules_financecn.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py FinanceCN 与 gen_root_readme.py 更新 README。
"""
import re

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "FinanceCN"

# 来源文件名 → 原始地址（与 meta_rules.json 中 FinanceCN 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_category-finance@cn.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-finance%40cn.list",
}

# 来源缺失、手工补充的国内支付与证券域名（2026-12-24 按网站证书的企业名称核实）。
# 不要补充 netsunion.com：无法解析，不能确认归属
EXTRA_SUFFIX = {
    "1qianbao.com",    # 壹钱包（平安付）
    "cibfintech.com",  # 兴业数金
    "citics.com",      # 中信证券
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「其它」
GROUPS = [
    ("国内支付与证券", r"^(1qianbao|cibfintech|citics)\."),
    ("Visa", r"^visa|^(practicalmoneyskills|financialsoccer)\."),
    ("Mastercard", r"^(mastercard|priceless)"),
    ("PayPal 中国", r"paypal|^(anfutong|beibao|xoom|xn--bnq297cix3a)\."),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "其它"


def classify(d):
    return next((g for g, rx in GROUPS if rx.search(d)), REST)


def build_groups(src_dir):
    suffix, exact = set(EXTRA_SUFFIX), set()
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
            (suffix.add(s[2:].lower()) if s.startswith("+.") else exact.add(s.lower()))
    suffix, exact = dedupe_domains(suffix, exact)
    buckets = {g: [] for g in [g for g, _ in GROUPS] + [REST]}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    return [(g, es) for g, es in buckets.items() if es]


def main():
    args = parse_args("生成四个客户端的 FinanceCN 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)


if __name__ == "__main__":
    main()
