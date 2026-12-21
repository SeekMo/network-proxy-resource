#!/usr/bin/env python3
"""生成四个客户端的 LAN（本地 / 私有 / 局域网络）规则。

条目为手工整理的固定列表（GROUPS），参考 meta_rules.json 中 LAN 的 sources：
Loyalsoldier、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 的局域网规则，IP 段以 IANA 特殊用途地址登记表中
「不可全局路由」的地址为准。修改条目直接改 GROUPS，脚本会检查重复与被上级后缀覆盖的条目。

输出：
  Shadowrocket / Loon / QuantumultX : <客户端>/rules/LAN/LAN.list
  Stash                             : Stash/rules/LAN/LAN_Domain.yaml / .list、LAN_IP.yaml / .list

用法：
  python3 01_basic-files/build-rules/build_rules_lan.py                       # UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_lan.py --updated 2026-12-16
生成后运行 gen_readme.py LAN 与 gen_root_readme.py 更新 README。
"""
from build_rules_common import covered, parse_args, write_list, write_stash

NAME = "LAN"

# 私有与保留 IPv4 段的反向解析域名（in-addr.arpa 前缀）
ARPA4 = (["0", "10", "127"] + [f"{i}.100" for i in range(64, 128)] + ["254.169"]
         + [f"{i}.172" for i in range(16, 32)]
         + ["2.0.192", "168.192", "100.51.198", "113.0.203", "255.255.255.255"])
# ::、::1、fc00::/7、fe80::/10、2001:db8::/32 的反向解析域名（ip6.arpa 前缀）
ARPA6 = [".".join(["0"] * 32) + ".ip6", "1" + ".0" * 31 + ".ip6", "d.f.ip6", "8.e.f.ip6", "9.e.f.ip6",
         "a.e.f.ip6", "b.e.f.ip6", "8.b.d.0.1.0.0.2.ip6"]

GROUPS = [
    ("特殊用途域名", [("S", d) for d in ["lan", "local", "localhost", "localdomain", "internal", "home.arpa",
                                          "example", "invalid", "test", "ip6-localhost", "ip6-loopback"]]),
    ("路由器管理", [("D", "instant.arubanetworks.com"), ("D", "setmeup.arubanetworks.com"),
                    ("D", "router.asus.com"), ("D", "asusrouter.com"), ("D", "www.asusrouter.com"),
                    ("D", "oasisauth.h3c.com"), ("D", "miwifi.com"), ("D", "www.miwifi.com"),
                    ("S", "routerlogin.com"), ("S", "tplogin.cn"), ("S", "tplinkwifi.net"), ("S", "tendawifi.com"),
                    ("S", "hiwifi.com"), ("S", "leike.cc"), ("S", "peiluyou.com"), ("S", "phicomm.me"), ("S", "p.to"),
                    ("S", "zte.home"), ("S", "router.ctc"), ("S", "my.router"), ("S", "wifi.cmcc")]),
    ("本地回环服务", [("D", "localhost.weixin.qq.com"), ("D", "localhost.work.weixin.qq.com"),
                      ("S", "localhost.ptlogin2.qq.com"), ("S", "localhost.sec.qq.com"),
                      ("D", "local.adguard.org"), ("S", "kis.v2.scr.kaspersky-labs.com")]),
    ("内网直连服务", [("S", "plex.direct"), ("S", "ts.net")]),
    ("反向解析", [("S", f"{a}.in-addr.arpa") for a in ARPA4] + [("S", f"{a}.arpa") for a in ARPA6]),
    ("IPv4", [("4", c) for c in ["0.0.0.0/8", "10.0.0.0/8", "100.64.0.0/10", "127.0.0.0/8", "169.254.0.0/16",
                                 "172.16.0.0/12", "192.0.0.0/24", "192.0.2.0/24", "192.88.99.0/24", "192.168.0.0/16",
                                 "198.18.0.0/15", "198.51.100.0/24", "203.0.113.0/24", "224.0.0.0/3"]]),
    # 不收录：IANA 标为可全局路由的 AS112、AMT（192.31.196.0/24、192.52.193.0/24、2620:4f:8000::/48）、
    # NAT64 前缀 64:ff9b::/96 与 64:ff9b:1::/48（承载转换后的公网 IPv4 流量，归到 LAN 会绕过代理）；
    # 2001::/23 中含 AMT、AS112、ORCHIDv2 等可全局路由的子段，只收其中的 2001:2::/48（基准测试）
    ("IPv6", [("6", c) for c in ["::/127", "100::/64", "100:0:0:1::/64", "2001:2::/48", "2001:db8::/32",
                                 "3fff::/20", "5f00::/16", "fc00::/7", "fe80::/10", "ff00::/8"]]),
]


def check():
    doms = [v for _, es in GROUPS for t, v in es if t in "DS"]
    dup = {v for v in doms if doms.count(v) > 1}
    if dup:
        raise SystemExit(f"重复条目：{sorted(dup)}")
    sufs = {v for _, es in GROUPS for t, v in es if t == "S"}
    cov = [v for v in doms if covered(v, sufs)]
    if cov:
        raise SystemExit(f"被上级后缀覆盖的条目：{cov}")


def main():
    args = parse_args("生成四个客户端的 LAN 规则", sources=False)
    check()
    write_list(NAME, NAME, GROUPS, args.updated)
    write_stash(NAME, f"{NAME}_Domain", GROUPS, "domain", args.updated, name=NAME)
    write_stash(NAME, f"{NAME}_IP", GROUPS, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
