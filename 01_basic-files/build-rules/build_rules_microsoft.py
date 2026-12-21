#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、blackmatrix7 的 Microsoft 规则，生成四个客户端的 Microsoft 规则。

四个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「收购、活动与其它」分组。
EXCLUDE_SUFFIX 中的域名（含子域名）不收录，EXCLUDE_DOMAINS 只排除该条目本身（均写明原因）；
单标签后缀只保留 Microsoft 品牌顶级域 BRAND_TLDS。
GitHub 与 npm 已拆分为单独的 GitHub 规则，按 build_rules_github.is_github() 排除。USER-AGENT 不收录。来源中没有 IP 段。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Microsoft/Microsoft.list
  Stash：Stash/rules/Microsoft/Microsoft_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_microsoft.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_microsoft.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_microsoft.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Microsoft 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_github import is_github
from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Microsoft"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Microsoft 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_microsoft.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/microsoft.list",
    "QuixoticHeart_microsoft.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/microsoft.list",
    "LM-Firefly_Microsoft.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Microsoft.list",
    "blackmatrix7_Microsoft.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Microsoft/Microsoft.list",
}

# Microsoft 注册的品牌顶级域；其它单标签后缀（如 onedriveupdater）是来源笔误，不收录
BRAND_TLDS = {"azure", "bing", "hotmail", "microsoft", "office", "onedrive", "skype", "windows", "xbox"}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    # Akamai 全体客户共用的域名，整体收录会把其它公司的流量一起带走
    "akadns.net", "edgesuite.net", "b.akamaiedge.net", "g.akamaiedge.net",
    # 不属于 Microsoft 的第三方服务
    "tenor.com",       # GIF 平台，属于 Google
    "fabric.io",       # Fabric 已并入 Google Firebase
    "here.com", "here.net", "heremaps.cn", "ovi.com.cn",  # HERE 地图（原 Nokia），不属于 Microsoft
    "helpshift.com",   # 第三方客服 SaaS
    "optimizely.com",  # 第三方 A/B 测试服务
    "localytics.com",  # 第三方移动统计服务
    "uservoice.com",   # 第三方用户反馈服务
    "cegid-cloud.cn",  # 法国 Cegid 的云服务，仅托管在 Azure 中国
    "unity3dcloud.cn", # Unity 中国的云服务
    # 顶级域无效的来源笔误
    "cloudapp.aria", "msedge",
}

# 只排除该条目本身：已在 AI/Microsoft 规则中的 Copilot 专用域名
EXCLUDE_DOMAINS = {"copilot.com", "copilot-stg.com"}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「收购、活动与其它」
GROUPS = [
    ("第三方CDN托管", r"\.(akamai\.net|akamaihd\.net|akamaized\.net|akadns6\.net|edgekey\.net|nsatc\.net|phicdn\.net|v0cdn\.net|afdogw\.com|amazonaws\.com|arkoselabs\.com|lithium\.com|apphb\.com)$"),
    ("品牌顶级域", r"^[a-z]+$"),
    ("广告与统计", r"ads\b|advertising|^binads|^ingads|clarity\.ms|^aria\.ms|^onecollector|applicationinsights|microsoftmetrics|nelreports|exp-tas"),
    ("账号与认证", r"msauth|msftauth|microsoftonline|msidentity|msftidentity|b2clogin|onmicrosoft|phonefactor|msocsp|omniroot|public-trust|microsoftaccountguard|passport\.net|azuread-sso|msidlab|mncmsidlab|^live\.|^windowslive|^jwt\.ms"),
    ("Xbox与游戏", r"xbox|xbx|minecraft|mojang|bethesda|bethsoft|elderscrolls|^doom\.|forza|gears|gamepass|gamestack|gamesstack|playfab|msgame|ms-studiosmedia|callersbane|orithegame|tellmewhygame|gameux|beth\.games"),
    ("Office与Microsoft 365", r"office|o365|outlook|hotmail|onedrive|1drv|onenote|sharepoint|^spo|skype|lync|teams|yammer|sway|livefilestore|livetileedge|msocdn|sfbassets|microsoft365|powerbi|pbiweb|powerapps|powerautomate|dynamics|crmdyn|wunderlist|acompli|groupme|clipchamp|microsoftstream|staffhub|fluidpreview|wlxrs|^docs\.com|managedmeetingrooms|microsoftpersonalcontent|microsoftusercontent|trustcenter"),
    ("Azure云服务", r"azure|azk8s|azchcdn|azcrmc|aztask|aznbcontent|cloudapp|trafficmanager|windows\.net|windows-int|windows-ppe|cosmos|chinacloud|mschcdn|mcchcdn|msecnd|botframework|signalr|hdinsight|aadrm|sovcloud|21v|bluecloud|aggresmart|apihub|appserviceenvironment|msappproxy|cloudappsecurity|mgmt-|management-|planetscale|videoindexer|tryfunctions|mmais|syncshop|b3itech|onmschina|tfsallin|osdinfra|footprintdns|^afd|^azurefd"),
    ("Bing与MSN", r"bing|biying|bibg|biing|binb|binf|msn|xiaobing|xiaoice|xiaona|engkoo|^start\.com|microsoftstart|microsoftnews|msnews|msnkids|translat|virtualearth|mapblast|mappoint|renlifang|cortana"),
    ("Windows与系统服务", r"windows|winmp|winhec|msftconnecttest|msftncsi|msedge|microsoftedge|internetexplorer|^ie\d|s-microsoft|s-msft|msftstatic|^gfx\.ms|^sfx\.ms|^svc\.ms|^aka\.ms|onestore|surface|hololens|microsoftstore|microsoftestore|getmicrosoftkey|microsofttradein|mshome|msft\.net|msftnet"),
    ("开发者", r"visualstudio|vscode|vsassets|vsallin|vsmarketplace|msdn|asp\.net|aspnetcdn|^dot\.net|blazor|nuget|xamarin|mono-project|powershell|poshtestgallery|sysinternals|devops|appcenter|hockeyapp|makecode|microbit|pxt|api-extractor|pwabuilder|uwp|sqlserver|serverlesslibrary|efproject|graphengine|adaptivecards|apisof|officedev|charticulator|morphcharts|mmdnn|msropendata|msturing|vfsforgit|msra\.cn|msopentech|ch9\.ms|techhub|codethemicrobit"),
    ("核心与官网", r"microsoft|^msft\.|^ms[a-z]*\.|^m12\.vc"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "收购、活动与其它"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def excluded(d):
    if is_github(d):  # GitHub 与 npm 由 GitHub 规则提供
        return True
    if d in EXCLUDE_DOMAINS or ("." not in d and d not in BRAND_TLDS):
        return True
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
    args = parse_args("生成四个客户端的 Microsoft 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
