#!/usr/bin/env python3
"""同步 MetaCubeX 的国内银行域名（geosite category-bank-cn），生成四个客户端的 BankCN 规则。

来源全部收录；EXTRA_SUFFIX 是来源缺失、逐个核实归属后手工补充的国内银行域名。
域名按 GROUPS（正则，按顺序匹配）归类，未命中的归入「其它」。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/BankCN/BankCN.list
  Stash：Stash/rules/BankCN/BankCN_Domain.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_bankcn.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_bankcn.py --updated 2026-12-24
  python3 01_basic-files/build-rules/build_rules_bankcn.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后重新运行 build_rules_china.py（China 会排除本规则的域名），再运行 gen_readme.py BankCN China 与 gen_root_readme.py 更新 README。
"""
import re

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "BankCN"

# 来源文件名 → 原始地址（与 meta_rules.json 中 BankCN 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_category-bank-cn.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-bank-cn.list",
}

# 来源缺失、手工补充的国内银行域名（2026-12-24 按网站证书的企业名称或官网核实）。
# 不要补充 95555.com、95558.com、95568.com、95577.com、95580.com、95595.com：看不出属于对应银行，多为待售或停放的域名，
# 直连会向陌生网站暴露真实 IP；95533.com 无法解析，不能确认归属
EXTRA_SUFFIX = {
    "aibank.com",          # 百信银行
    "bankofshanghai.com",  # 上海银行
    "bjrcb.com",           # 北京农商银行
    "cqcbank.com",         # 重庆银行
    "cqrcb.com",           # 重庆农商银行
    "czbank.com",          # 浙商银行
    "grcbank.com",         # 广州农商银行
    "qdccb.com",           # 青岛银行
    "srcb.com",            # 上海农商银行
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「其它」
GROUPS = [
    ("城商行与农商行", r"^(bankofbeijing|bankofshanghai|bosc|bocd|bsb|njcb|whccb|cdrcb|cdrcbank|qdccb|cqcbank|cqrcb|srcb|bjrcb|grcbank)\."),
    ("民营与互联网银行", r"webank|^(wbweilicai|mybank|aibank|xwbank|z-bank|yillionbank|suningbank|kcbebank|shrbank|ms-bank|csxbank|fbank"
                 r"|zgcbank|onebank|wegobank|kshbank|xa-bank|newupbank|ymbank|wxsbank)\."),
    ("银联与支付清算", r"unionpay|^(95516|chinapay|chinaums|cup|cup62)\."),
    ("工商银行", r"^icbc|^(95588|dccnet)\."),
    ("中国银行", r"^boc|^bank-?of-?china\."),
    ("建设银行", r"^ccb"),
    ("招商银行", r"cignacmb|^cmb(-|china|img|t\.|uat|url)|^cmf|^8008205555\."),
    ("中信集团", r"citic|^(xn--fiq64b$|clsa\.|csc108\.|cfc108\.|chinaamc\.|joying\.)"),
    ("外资银行", r"^(hsbc|citibank)"),
    ("其它全国性银行", r"^(abchina|bankcomm|psbc|spdb|cebbank|hxb|cmbc|cgbchina|95508|cib|czbank)\."),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
# 输出顺序：全国性银行在前
OUTPUT = ["工商银行", "中国银行", "建设银行", "招商银行", "中信集团", "其它全国性银行", "城商行与农商行", "民营与互联网银行", "外资银行",
          "银联与支付清算", "其它"]
REST = OUTPUT[-1]


def classify(d):
    return next((g for g, rx in GROUPS if rx.search(d)), REST)


def build_groups(src_dir):
    suffix, exact = set(EXTRA_SUFFIX), set()
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
            (suffix.add(s[2:].lower()) if s.startswith("+.") else exact.add(s.lower()))
    suffix, exact = dedupe_domains(suffix, exact)
    buckets = {g: [] for g in OUTPUT}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    return [(g, es) for g, es in buckets.items() if es]


def main():
    args = parse_args("生成四个客户端的 BankCN 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)


if __name__ == "__main__":
    main()
