#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 的 TikTok 规则，生成四个客户端的 TikTok 规则。

五个来源全部参与合并去重，按 GROUPS 归类，未归类的新域名进入「其它」分组，便于发现后补进 GROUPS。
EXCLUDE_SUFFIX 中的域名不收录（写明原因）；被其它关键词包含的关键词去掉；PROCESS-NAME、USER-AGENT 不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/TikTok/TikTok.list
  Stash：Stash/rules/TikTok/TikTok_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_tiktok.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_tiktok.py --updated 2026-12-19
  python3 01_basic-files/build-rules/build_rules_tiktok.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py TikTok 与 gen_root_readme.py 更新 README。
"""
from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "TikTok"

# 来源文件名 → 原始地址（与 meta_rules.json 中 TikTok 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_tiktok.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/tiktok.list",
    "QuixoticHeart_tiktok.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/tiktok.list",
    "LM-Firefly_TikTok.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Global-Services/TikTok.list",
    "ACL4SSR_TikTok.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/TikTok.list",
    "blackmatrix7_TikTok.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/TikTok/TikTok.list",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "snssdk.com",              # 字节跳动国内 App（今日头条、抖音等）共用，已收录在 China，避免国内流量被代理
    "bytedapm.com",            # 同上，国内外共用的性能监控域名，已收录在 China
    "trae.ai",                 # 字节跳动 AI 编程工具 Trae，已收录在 AI/Others
    "marscode.com",            # 同上（MarsCode），已收录在 AI/Others
    "trae-api-sg.mchost.guru", # Trae 的接口域名，与 TikTok 无关
    # 以下为 QuixoticHeart 收录的字节跳动、腾讯国内 CDN 与调度域名，已收录在 DouYin、China，避免国内流量被代理
    "pstatp.com",              # 字节跳动国内 CDN（含抖音火山版直播流 pull-*-hs）
    "byteimg.com",             # 字节跳动国内图片 CDN
    "bytedance.com",           # 字节跳动官网与国内服务
    "byteglb.com",             # 字节跳动国内调度域名，已收录在 DouYin（DouYin 会自动排除 TikTok 中的域名）
    "musemuse.cn",             # Musical.ly 国内版
    "tlivecdn.com",            # 腾讯云直播 CDN，其它网站共用；TikTok 专用的 tiktokcdn.com.tlivepush.com 等保留
}

# 分组 → 域名（按此顺序输出；来源中出现、此处未列出的域名归入「其它」）
GROUPS = [
    ("核心与生态", ["tiktok.com", "tik-tokapi.com", "tiktokv.com", "tiktokv.eu", "tiktokv.us", "tiktokw.eu", "tiktokw.us",
                "tiktokd.net", "tiktokd.org", "tiktok-row.net", "tiktokvapp.com", "tiktok-minis.com", "tiktokminis.us",
                "tiktokmusic.app", "ttwebview.com", "musical.ly", "muscdn.com", "musically.ly", "tiktok.in", "tiktok.org",
                "ttapis.com"]),
    ("CDN与静态资源", ["tiktokcdn.com", "tiktokcdn-us.com", "tiktokcdn-eu.com", "tiktokeu-cdn.com", "tiktokrow-cdn.com",
                  "ttcdn-us.com", "ttlivecdn.com", "ttwstatic.com", "tiktokstaticb.com", "ttoverseaus.net",
                  "tiktokcdn.com.akamaized.net", "p16-tiktokcdn-com.akamaized.net", "tiktokcdn.com.edgesuite.net",
                  "tiktokcdn-us.com.edgesuite.net", "tiktokv.com.edgekey.net", "tiktokv.com.edgesuite.net",
                  "tiktokcdn-in.com", "tiktokcdn-eu.net", "tiktokcdn-com.akamaized.net", "v16-tiktokcdn-com.akamaized.net",
                  "p16.hypstarcdn.com",
                  # 在其它 CDN 服务商上的 CNAME 域名
                  "tiktokcdn.com.atomile.com", "tiktokcdn-us.com.atomile.com", "tiktokcdn.com.c.bytefcdn-oversea.com",
                  "tiktokv.com.c.bytefcdn-oversea.com", "ttlivecdn.com.c.bytefcdn-oversea.com",
                  "tiktokcdn.com.c.bytefcdn-ttpeu.com", "tiktokcdn.com.c.bytetcdn.com", "tiktokcdn.com.c.worldfcdn.com",
                  "tiktokv.com.c.worldfcdn.com", "ttlivecdn.com.c.worldfcdn.com", "tiktokcdn-us.com.c.worldfcdn2.com",
                  "tiktokv.com.c.worldfcdn2.com", "tiktokcdn.com.qlivecdn.com", "tiktokcdn.com.rocket-cdn.com",
                  "tiktokcdn.com.tlivepush.com"]),
    ("TikTok Shop", ["tiktokshop.com", "tiktokglobalshopv.com", "tiktokglobalshop.com"]),
    ("CapCut", ["capcut.com", "capcutapi.com", "capcutapi.us", "capcutcdn-us.com", "capcutstatic.com"]),
    ("字节跳动海外服务", ["byteoversea.com", "ibytedtos.com", "ibyteimg.com", "ipstatp.com", "sgpstatp.com", "isnssdk.com",
                  "byteintlapi.com", "bytegecko-i18n.com", "lf16-effectcdn.byteeffecttos-g.com",
                  "lf16-pkgcdn.pitaya-clientai.com", "sgsnssdk.com", "ttdns2.com", "ttoversea.net",
                  # 海外负载均衡与调度
                  "gts.byteoversea.net", "sgali3.l.byteoversea.net", "quic-tiktok-core-proxy-i18n-gcpva.byteoversea.net",
                  "quic-tiktok-proxy-i18n-gcpva.byteoversea.net", "tiktok-lb-alisg.byteoversea.net",
                  "tiktok-lb-maliva.byteoversea.net", "tiktok-platform-lb-alisg.byteoversea.net",
                  "tiktok-platform-lb-maliva.byteoversea.net", "tiktok-lb-texas.useast5.byteoversea.net.byteigtm.com"]),
    ("统计与归因", ["roovza-launches.appsflyersdk.com", "roovza.inapps.appsflyersdk.com",
               "roovza.launches.appsflyersdk.com", "roovza.skadsdk.appsflyersdk.com"]),
]


def excluded(d):
    p = d.split(".")
    return any(".".join(p[i:]) in EXCLUDE_SUFFIX for i in range(len(p)))


def build_groups(src_dir):
    suffix, exact, keyword = set(), set(), []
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
            # PROCESS-NAME、USER-AGENT 不收录

    suffix = {d for d in suffix if not excluded(d)}
    exact = {d for d in exact if not excluded(d)}
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    keyword = [k for k in keyword if not any(o != k and o in k for o in keyword)]  # tiktokcdn 已被 tiktok 包含
    doms = suffix | exact
    groups, seen = [], set()
    for g, names in GROUPS:
        groups.append((g, [("S" if d in suffix else "D", d) for d in names if d in doms]))
        seen.update(names)
    rest = sorted(doms - seen, key=domain_sort_key)
    groups.append(("其它", [("S" if d in suffix else "D", d) for d in rest]))
    groups.append(("关键词", [("K", k) for k in keyword]))
    return [(g, es) for g, es in groups if es]


def main():
    args = parse_args("生成四个客户端的 TikTok 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
