#!/usr/bin/env python3
"""同步 MetaCubeX、ACL4SSR、Loyalsoldier、blackmatrix7 的国内规则，生成四个客户端的 China 规则。

MetaCubeX 只取 geoip 的大陆地址段；MetaCubeX geosite cn 与 QuixoticHeart cn 的域名列表约 11 万条，
合并后规则体积会增加数十倍；QuixoticHeart cncidr 多出的 IP 段多为海外机房地址与 Hurricane Electric 隧道 /64。
这三份只列为参考来源（写在 meta_rules.json），不参与合并。

输出（四个客户端相同的三个文件，Stash 另有 .yaml）：
  <客户端>/rules/China/China_Domain.list   国内顶级域名、关键词、国内服务域名
  <客户端>/rules/China/China_IPv4.list     中国大陆 IPv4 段 + 直连服务 IPv4
  <客户端>/rules/China/China_IPv6.list     中国大陆 IPv6 段 + 直连服务 IPv6

处理：
  - 域名：合并后去掉被上级后缀覆盖的条目，排除 SKIP_SUFFIX / SKIP_KEYWORD；USER-AGENT 不收录。
    已在 BankCN 规则中的域名自动排除（EXCLUDE_LISTS），由该规则提供；.cn 等顶级域名后缀保留。
    更新 BankCN 后需要重新生成 China。FinanceCN 不排除，两者允许重叠。
  - IP：各来源的大陆地址段合并聚合；域名列表里附带的服务 IP 去掉私有地址与已被大陆地址段覆盖的，
    其余单独成「直连服务」分组；被直连服务大段覆盖的大陆小段不再重复列出。

用法：
  python3 01_basic-files/build-rules/build_rules_china.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_china.py --updated 2026-12-16
  python3 01_basic-files/build-rules/build_rules_china.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py China 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import os

from build_rules_common import ROOT, covered, dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "China"

# 来源文件名 → 原始地址（与 meta_rules.json 中 China 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_geoip_cn.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/cn.list",
    "ACL4SSR_ChinaDomain.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaDomain.list",
    "ACL4SSR_ChinaIp.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaIp.list",
    "ACL4SSR_ChinaIpV6.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/ChinaIpV6.list",
    "Loyalsoldier_cncidr.txt": "https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/cncidr.txt",
    "blackmatrix7_China.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/China/China.list",
    "blackmatrix7_China_Domain.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/China/China_Domain.list",
    "blackmatrix7_ChinaIPs.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/ChinaIPs/ChinaIPs.list",
}
IP_SOURCES = ["MetaCubeX_geoip_cn.list", "ACL4SSR_ChinaIp.list", "ACL4SSR_ChinaIpV6.list", "Loyalsoldier_cncidr.txt", "blackmatrix7_ChinaIPs.list"]

TLD = ["cn", "xn--fiqs8s", "xn--55qx5d", "xn--io0a7i"]  # .cn .中国 .公司 .网络
SKIP_SUFFIX = {"ms"}  # 蒙特塞拉特国家域名，并非国内域名
SKIP_KEYWORD = {"microsoft", "officecdn", "beplay", ".tmall.com"}  # 非国内服务 / 博彩 / 已由 tmall.com 后缀覆盖
# 已单独成规则的国内域名，China 不重复收录（四个客户端条目一致，只读 Shadowrocket 版）
EXCLUDE_LISTS = ["Shadowrocket/rules/BankCN/BankCN.list"]


def src(fname, src_dir):
    return read_source(fname, SOURCES[fname], src_dir)


def excluded_suffixes():
    """EXCLUDE_LISTS 所列规则中的域名后缀。"""
    out = set()
    for f in EXCLUDE_LISTS:
        with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
            out |= {s.strip().split(",")[1] for s in fh if s.startswith("DOMAIN-SUFFIX,")}
    return out


def domain_groups(src_dir):
    suffix, exact, keyword, extra_ip = set(), set(), [], []
    for s in src("ACL4SSR_ChinaDomain.list", src_dir):
        t, v = s.split(",")[:2]
        v = v.strip().lower()
        if t == "DOMAIN-SUFFIX":
            suffix.add(v)
        elif t == "DOMAIN":
            exact.add(v)
        elif t == "DOMAIN-KEYWORD":
            keyword.append(v)
        elif t in ("IP-CIDR", "IP-CIDR6"):
            extra_ip.append(v)
    for s in src("blackmatrix7_China.list", src_dir):
        t, v = s.split(",")[:2]
        v = v.strip()
        if t == "DOMAIN-SUFFIX":
            suffix.add(v.lower())
        elif t == "DOMAIN-KEYWORD":
            keyword.append(v.lower())
        elif t in ("IP-CIDR", "IP-CIDR6"):
            extra_ip.append(v)
        # USER-AGENT 不收录
    for s in src("blackmatrix7_China_Domain.list", src_dir):
        s = s.lower()
        (suffix.add(s[1:]) if s.startswith(".") else exact.add(s))

    suffix -= SKIP_SUFFIX
    keyword = [k for k in dict.fromkeys(keyword) if k not in SKIP_KEYWORD]
    suffix, exact = dedupe_domains(suffix, exact)
    excluded = excluded_suffixes()
    dup = {d for d in suffix | exact if d in excluded or covered(d, excluded)}
    print(f"[跳过] 已在 BankCN 中的域名 {len(dup)} 条")
    suffix, exact = suffix - dup, exact - dup
    tld = [d for d in TLD if d in suffix]
    if len(tld) != len(TLD):
        raise SystemExit(f"来源中缺少国内顶级域名：{sorted(set(TLD) - set(tld))}")
    svc = sorted((suffix - set(tld)) | exact, key=domain_sort_key)
    groups = [
        ("中国顶级域名", [("S", d) for d in tld]),
        ("关键词", [("K", k) for k in keyword]),
        ("国内服务", [("S" if d in suffix else "D", d) for d in svc]),
    ]
    return groups, extra_ip


def ip_groups(src_dir, extra_ip):
    v4, v6 = [], []
    for fname in IP_SOURCES:
        for s in src(fname, src_dir):
            n = ip.ip_network(s.split(",")[1] if "," in s else s, strict=False)  # MetaCubeX geoip 每行只有地址段
            (v4 if n.version == 4 else v6).append(n)
    cn4, cn6 = list(ip.collapse_addresses(v4)), list(ip.collapse_addresses(v6))

    ex4, ex6, dropped = [], [], []
    for s in extra_ip:
        n = ip.ip_network(s, strict=False)
        if n.is_private:
            dropped.append(str(n))
            continue
        if any(n.subnet_of(b) for b in (cn4 if n.version == 4 else cn6)):
            continue
        (ex4 if n.version == 4 else ex6).append(n)
    ex4, ex6 = list(ip.collapse_addresses(ex4)), list(ip.collapse_addresses(ex6))
    # 被直连服务大段覆盖的小段从大陆分组中去掉，避免重叠
    cn4 = [n for n in cn4 if not any(n.subnet_of(e) for e in ex4)]
    cn6 = [n for n in cn6 if not any(n.subnet_of(e) for e in ex6)]
    if dropped:
        print("[提示] 丢弃私有地址：", ", ".join(dropped))
    ip4 = [("中国大陆 IPv4", [("4", str(n)) for n in cn4]), ("直连服务 IPv4", [("4", str(n)) for n in ex4])]
    ip6 = [("中国大陆 IPv6", [("6", str(n)) for n in cn6]), ("直连服务 IPv6", [("6", str(n)) for n in ex6])]
    return ip4, ip6


def main():
    args = parse_args("生成四个客户端的 China 规则")
    dom, extra_ip = domain_groups(args.src)
    ip4, ip6 = ip_groups(args.src, extra_ip)
    for stem, groups, beh in ((f"{NAME}_Domain", dom, "domain"), (f"{NAME}_IPv4", ip4, "ipcidr"),
                              (f"{NAME}_IPv6", ip6, "ipcidr")):
        write_list(NAME, stem, groups, args.updated)
        write_stash(NAME, stem, groups, beh, args.updated)


if __name__ == "__main__":
    main()
