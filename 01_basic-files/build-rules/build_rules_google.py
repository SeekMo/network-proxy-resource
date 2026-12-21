#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、Loyalsoldier、blackmatrix7 的 Google 规则，生成四个客户端的 Google 规则。

六个来源全部参与合并去重（QuixoticHeart 只取域名，见 DOMAIN_ONLY），YouTube 相关域名不收录（另建 YouTube 规则）。整理时：
  - 单标签后缀（顶级域）只保留 Google 自有的品牌顶级域 BRAND_TLDS；LM-Firefly 的 Google Scholar 一节把
    au、tw、co 等国家顶级域写成了后缀，会匹配整个国家的网站，全部丢弃；
  - YouTube：任一段含 youtube 的域名，以及 YOUTUBE_DOMAINS 及其子域名；
  - EXCLUDE_DOMAINS 只去掉该条目本身（其子域名条目仍保留），写明原因；
  - IP 段来源均已用 RIPEstat 核对属于 Google（AS15169），其中 YouTube 使用的段（YOUTUBE_IPS）留给 YouTube 规则；PROCESS-NAME、USER-AGENT、DOMAIN-REGEX 不收录。
域名按 classify() 分组，未命中的归入「收购、品牌保护与其它」。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Google/Google.list
  Stash：Stash/rules/Google/Google_Domain.yaml/.list（不含关键词）、Google_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_google.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_google.py --updated 2026-12-19
  python3 01_basic-files/build-rules/build_rules_google.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Google 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, parse_args, read_source, write_list, write_stash

NAME = "Google"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Google 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_google.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo-lite/geosite/google.list",
    "QuixoticHeart_google.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/google.list",
    "LM-Firefly_Google.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Google.list",
    "ACL4SSR_Google.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Google.list",
    "Loyalsoldier_google.txt": "https://raw.githubusercontent.com/Loyalsoldier/clash-rules/release/google.txt",
    "blackmatrix7_Google.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Google/Google.list",
}

# Google 自有的品牌顶级域（xn--qcka1pmc 为 .グーグル，xn--flw351e 为 .谷歌）；.youtube 归 YouTube
BRAND_TLDS = {"android", "chrome", "dclk", "gbiz", "gle", "gmail", "goog", "google", "guge", "hangout", "nexus",
              "xn--qcka1pmc", "xn--flw351e"}

# YouTube 专用域名（另有：任一段含 youtube 的域名）；留给 YouTube 规则
YOUTUBE_DOMAINS = {"youtu.be", "yt.be", "ytimg.com", "googlevideo.com",
                   "xn--ngstr-lra8j.com"}  # 后者为 YouTube 视频流的备用域名

# YouTube 使用的 IP 段（各 YouTube 来源均收录），留给 YouTube 规则
YOUTUBE_IPS = [ip.ip_network(n) for n in ("172.110.32.0/21", "216.73.80.0/20", "2620:120:e000::/40")]

# 只去掉条目本身
EXCLUDE_DOMAINS = {
    "oasisfeng.com",  # 第三方开发者 Oasis Feng 的个人站点，只保留 Loyalsoldier 收录的 gtm.oasisfeng.com（Google 跟踪代码）
    # 以下已收录在 AI/Google，避免与 AI 规则的策略冲突
    "deepmind.com", "gemma.ai", "g.ai", "ai.studio",
    # 以下为 QuixoticHeart 收录、不属于 Google 的域名：日本、韩国的第三方网站（DNS 不在 Google），
    # 以及名称仿冒 Google、DoubleClick 的第三方或未注册域名
    "azabu-u.ac.jp", "couchcoaster.jp", "delivery.dmkt-sp.jp", "m-78.jp", "nichibenren.or.jp", "nicorette.co.kr",
    "googleapi.club", "googleseo.life", "doubleclick-net.com", "doubleclicks.me",
    "doubleclick1.xyz", "doubleclick2.xyz", "doubleclick3.xyz", "doubleclick4.xyz", "doubleclick5.xyz", "doubleclick6.xyz",
}

# 只采集域名、不采集 IP 段的来源：QuixoticHeart 的 IP 段是 Google 全部 ASN 公告段（约 6600 条），
# 包含 Google Cloud 客户使用的地址与 8.8.8.8 公共 DNS，会把托管在 Google Cloud 上的第三方网站一并匹配
DOMAIN_ONLY = {"QuixoticHeart_google.list"}

# 分组：(分组名, 精确列表或正则)，按顺序匹配，先命中先归类
GROUPS = [
    ("核心与账号", {"google.com", "google", "goog", "google.net", "google.org", "googl.com", "g.co", "goo.gl", "gle",
               "g.page", "page.link", "g.dev", "gmail", "gmail.com", "googlemail.com", "gsuite.com", "googleapps.com",
               "googledrive.com", "googlephotos.com", "googlemaps.com", "googleearth.com", "googlearth.com",
               "googleplay.com", "googlescholar.com", "googleblog.com", "googlestore.com", "thegooglestore.com",
               "blogger.com", "blogblog.com", "blogspot.com", "feedburner.com", "withgoogle.com", "abc.xyz",
               "android", "android.com", "chrome", "chrome.com", "hangout", "nexus", "guge", "gbiz",
               "xn--qcka1pmc", "xn--flw351e", "docs.new", "sheets.new", "slides.new", "meet.new"}),
    ("广告与统计", re.compile(r"doubleclick|googlead|adsense|adwords|admob|admeld|syndication|googletag|analytics"
                         r"|app-measurement|app-ads-services|2mdn|dartsearch|urchin|googleoptimize|traveladservices"
                         r"|googlevads|clickserve|destinationurl|adgoogle|privacysandbox|^dclk$|gtm\.oasisfeng")),
    ("中国大陆服务", re.compile(r"\.cn$|-cn\.|^cn\.|^(265\.com|gonglchuangl\.net|gongyichuangyi\.net|www\.pxcc\.com)$")),
    ("CDN与基础服务", re.compile(r"gstatic|ggpht|^gvt\d|googleusercontent|googleapis|1e100\.net|googlezip|googlecert"
                            r"|google-access|ampproject|webpkgcache|gmodules|recaptcha|googlebot|pki\.goog|floonet"
                            r"|^redirector\.|widevine|crashlytics|googleflights|oingo")),
    ("各国站点", re.compile(r"^(google|blogspot)\.(?!com$)[a-z]{2,3}(\.[a-z]{2})?$|^google\.(cat|berlin|ventures)$")),
    ("开发者与开源", re.compile(r"firebase|appspot|cloudfunctions|^run\.app$|^web\.app$|\.dev$|golang|go-lang|godoc|dart"
                          r"|flutter|chromium|tensorflow|tfhub|kaggle|polymer|gwtproject|webrtc|webmproject|^v8|schema\.org"
                          r"|material\.io|gcr\.io|apigee|dialogflow|^api\.ai$|bazel|gerrit|googlesource|googlecode"
                          r"|codespot|crbug|crrev|brotli|conscrypt|j2objc|html5rocks|fastlane|getmdl|gsrc\.io|openxla"
                          r"|transparency|opensourceinsight|^deps\.|digitalassetlinks|^blink\.org$|chromestatus"
                          r"|chromeexperiments|angular|data-vocabulary|openthread|openweave|waveprotocol|nomulus"
                          r"|whatbrowser|webappfieldguide|devsitetest")),
    ("硬件与子公司", re.compile(r"fitbit|^nest\.com$|waymo|waze|verily|^wing\.com$|isomorphiclabs|fiber|chromecast"
                          r"|chromebook|^x\.(company|team)$|capitalg|^gv\.com$|googleventures|calicolabs|chronicle"
                          r"|projectara|neverware|^webpass\.net$")),
]
REST = "收购、品牌保护与其它"


def classify(d):
    for g, rule in GROUPS:
        if (d in rule) if isinstance(rule, set) else rule.search(d):
            return g
    return REST


def is_youtube(d):
    p = d.split(".")
    return any(".".join(p[i:]) in YOUTUBE_DOMAINS for i in range(len(p))) or any("youtube" in x for x in p)


def keep(d):
    if "." not in d and d not in BRAND_TLDS:
        return False  # 国家顶级域等单标签后缀
    return not is_youtube(d) and d not in EXCLUDE_DOMAINS


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
            if s == "payload:":
                continue
            s = re.sub(r"^-\s*", "", s).strip("'\"")  # Loyalsoldier 的 YAML 列表
            if s.startswith("+."):  # geosite / Clash domain 规则集：+.x 为后缀，否则为精确域名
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
                if "youtube" not in v.lower():
                    keyword.append(v.lower())
            elif t in ("IP-CIDR", "IP-CIDR6") and fname not in DOMAIN_ONLY:
                n = ip.ip_network(v, strict=False)
                if not any(n.version == y.version and n.subnet_of(y) for y in YOUTUBE_IPS):
                    (v4 if n.version == 4 else v6).append(n)
            # PROCESS-NAME、USER-AGENT、DOMAIN-REGEX 不收录

    suffix = {d for d in suffix if keep(d)}
    exact = {d for d in exact if keep(d)}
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
    args = parse_args("生成四个客户端的 Google 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
