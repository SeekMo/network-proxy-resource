#!/usr/bin/env python3
"""同步 QuixoticHeart、MetaCubeX、VirgilClyne、fmz200、your98k 的 HTTPDNS 规则，生成五个客户端的 BlockHttpDNS（拦截 HTTPDNS）规则。

五个来源全部参与合并去重；fmz200 是 Surge 模块，只读取 [Rule] 段的 DOMAIN / DOMAIN-SUFFIX / IP-CIDR / IP-CIDR6，
URL-REGEX 与 AND 组合规则不收录（按路径拦截的接口写在 REWRITES）；your98k 是 Stash 覆写，读取 rules 段（含 DOMAIN-KEYWORD）。
EXTRA_SUFFIX 是来源没有收录、手工补充的域名。关键词只写入 Shadowrocket / Loon / QuantumultX 的规则与各客户端模块，
Stash 的 domain 规则集无法表达。EXCLUDE_DOMAINS、EXCLUDE_NETS 中的条目不收录（写明原因）。域名按 GROUPS（正则，按顺序匹配）归类，未命中的归入「其它 App 与云服务」；
IP 段统一放在「HTTPDNS 服务器 IP」分组。BROAD_NETS 中的宽泛网段不收录（写明原因），改用其它来源中的精确地址。

同时生成五个客户端的 BlockHttpDNS 模块：Shadowrocket、Loon、Stash 的规则段直接写入上面整理出的全部条目
（策略 REJECT），另加 REWRITES 中按路径拦截的 HTTPDNS 接口（这些地址同时承载其它服务，不能整个拦截）；
QuantumultX 的重写资源不能包含分流规则，只写 URL 拦截，域名与 IP 需另行引用 BlockHttpDNS 规则。Egern 模块同样包含全部条目与 REWRITES。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/BlockHttpDNS/BlockHttpDNS.list
  Stash：Stash/rules/BlockHttpDNS/BlockHttpDNS_Domain.yaml/.list、BlockHttpDNS_IP.yaml/.list
  Egern：Egern/rules/BlockHttpDNS/BlockHttpDNS.yaml
  模块：Shadowrocket/module/BlockHttpDNS/BlockHttpDNS.module、Loon/plugin/BlockHttpDNS/BlockHttpDNS.lpx、
        QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet、Stash/override/BlockHttpDNS/BlockHttpDNS.stoverride、
        Egern/module/BlockHttpDNS/BlockHttpDNS.yaml

用法：
  python3 01_basic-files/build-rules/build_rules_blockhttpdns.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_blockhttpdns.py --updated 2026-12-21
  python3 01_basic-files/build-rules/build_rules_blockhttpdns.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py BlockHttpDNS、gen_module_readme.py BlockHttpDNS 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import json
import os
import re

from build_rules_common import EGERN, ROOT, SR, dedupe_domains, domain_sort_key, only, parse_args, read_source, write, write_list, write_stash

NAME = "BlockHttpDNS"

# 来源文件名 → 原始地址（与 meta_rules.json 中 BlockHttpDNS 的 sources 保持一致）
SOURCES = {
    "QuixoticHeart_httpdns.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/httpdns.list",
    "MetaCubeX_category-httpdns-cn.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-httpdns-cn.list",
    "VirgilClyne_HTTPDNS.Block.list": "https://raw.githubusercontent.com/VirgilClyne/GetSomeFries/main/ruleset/HTTPDNS.Block.list",
    "fmz200_blockHTTPDNS.module": "https://raw.githubusercontent.com/fmz200/wool_scripts/main/Surge/module/blockHTTPDNS.module",
    "your98k_HTTPDNSGuard.stoverride": "https://raw.githubusercontent.com/your98k/Rule-Hub/main/Stash/HTTPDNSGuard.stoverride",
}

# 来源没有收录的腾讯云 HTTPDNS 域名（取自 Tencent 规则）：关键词 httpdns 能匹配，但 Stash 的 domain 规则集不支持关键词，需写成后缀
EXTRA_SUFFIX = {"tencenthttpdns.cn", "txhttpdns.cn", "txhttpdns.net", "tlivehttpdns.com", "tlivehttpdns2.com"}

# 不收录的域名：不是 HTTPDNS、无法确认用途，或只需按路径拦截（fmz200、your98k 收录）
EXCLUDE_DOMAINS = {
    "twns.p2ptun.qq.com",  # 腾讯 P2P 穿透
    "tp2p.kg.qq.com",      # 全民K歌 P2P
    "gslbali.ximalaya.com",  # 喜马拉雅 GSLB，可能承载其它功能，只在 REWRITES 中按路径拦截
}
# 不收录的 IP：123.207.209.142、139.199.240.84 是腾讯云地址，无法确认归属与用途（your98k 收录）；186.76.76.200 是 180.76.76.200（百度智能云 HTTPDNS，已收录）的笔误，186.76.0.0/16 属于南美运营商
EXCLUDE_NETS = {
    ip.ip_network("186.76.76.200/32"),
    ip.ip_network("123.207.209.142/32"),
    ip.ip_network("139.199.240.84/32"),
}

# 不收录的宽泛网段：QuixoticHeart 把单个 HTTPDNS 地址放宽成了整段腾讯云地址，会误拦同段的其它服务，
# 改用 VirgilClyne 中的精确地址（118.89.204.198/32、2402:4e00:1200:ed00:0:9089:6dac:96b6/128，知乎 HTTPDNS）
BROAD_NETS = {
    ip.ip_network("118.89.204.0/23"),
    ip.ip_network("2402:4e00:1200::/40"),
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「其它 App 与云服务」
GROUPS = [
    ("美团", r"meituan"),
    ("腾讯", r"qq\.com|weixin|wechatpay|qcloud|kugou|^httpdns\.pro$|^(tencent|tx|tlive)httpdns"),
    ("阿里巴巴", r"alicdn|aliyuncs|tbcache|alipay|taobao|quark"),
    ("百度", r"baidu|bcelive|shifen"),
    ("华为", r"huaweicloud|dbankcloud|cdnhwc"),
    ("网易", r"163\.com|netease|yunxin"),
    ("字节跳动", r"bdurl\.net|zjurl\.cn|volcengine"),
    ("手机厂商", r"oppomobile|heytapmobi|miui|xiaomi"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "其它 App 与云服务"
KEYWORD_GROUP = "关键词"
IP_GROUP = "HTTPDNS 服务器 IP"


def classify(d):
    for g, rx in GROUPS:
        if rx.search(d):
            return g
    return REST


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6, dropped = set(EXTRA_SUFFIX), set(), set(), [], [], []
    for fname, url in SOURCES.items():
        section = None
        for s in read_source(fname, url, src_dir):
            if fname.endswith(".module"):  # Surge 模块：只读 [Rule] 段
                if s.startswith("["):
                    section = s.strip("[]").lower()
                    continue
                if section != "rule":
                    continue
            if fname.endswith(".stoverride"):  # Stash 覆写：只读 rules 段的 - 'TYPE,值,策略,选项'
                if not s.startswith("- "):
                    section = s
                    continue
                if section != "rules:":
                    continue
                s = s[2:].strip().strip("'\"")
            if fname.startswith("MetaCubeX"):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
                (suffix.add(s[2:].lower()) if s.startswith("+.") else exact.add(s.lower()))
                continue
            t, v = [x.strip() for x in s.split(",")[:2]]
            if t in ("DOMAIN-SUFFIX", "DOMAIN") and v.lower() in EXCLUDE_DOMAINS:
                dropped.append(v.lower())
            elif t == "DOMAIN-SUFFIX":
                suffix.add(v.lower())
            elif t == "DOMAIN":
                exact.add(v.lower())
            elif t == "DOMAIN-KEYWORD":
                keyword.add(v.lower())
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                if n in BROAD_NETS or n in EXCLUDE_NETS:
                    dropped.append(str(n))
                else:
                    (v4 if n.version == 4 else v6).append(n)
    if dropped:
        print(f"[跳过] {', '.join(sorted(set(dropped)))}")

    suffix, exact = dedupe_domains(suffix, exact)
    order = [g for g, _ in GROUPS] + [REST]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d)].append(("S" if d in suffix else "D", d))
    groups = [(g, buckets[g]) for g in order]
    groups.append((KEYWORD_GROUP, [("K", k) for k in sorted(keyword)]))
    groups.append((IP_GROUP, [("4", str(n)) for n in ip.collapse_addresses(v4)]
                   + [("6", str(n)) for n in ip.collapse_addresses(v6)]))
    return [(g, es) for g, es in groups if es]


# ---------------------------------------------------------------- 模块

MODULE_TITLE = "HTTPDNS拦截"
MODULE_DESC = ("拦截国内 App 常用的 HTTPDNS 服务（含 BlockHttpDNS 规则的全部域名与 IP，以及按路径区分的解析接口），"
               "让 App 改用系统 DNS，域名解析交由代理客户端处理。少数按路径拦截的 HTTPS 接口需要 MITM。")
ICON = "https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/image/Qure/color/option/Server.png"
HOMEPAGE = "https://github.com/SeekMo/network-proxy-resource"
CATEGORY = "DNS"
# 各客户端参考的模块（文件头只能写一个 #!reference，按客户端各列一个）
REFERENCES = {
    "Shadowrocket": "https://github.com/fmz200/wool_scripts/blob/main/Surge/module/blockHTTPDNS.module",
    "Loon": "https://github.com/BOBOLAOSHIV587/Rules/blob/main/JS/ASN-China/Loon-HTTPDNS.Block.plugin",
    "QuantumultX": "https://github.com/Moli-X/Resources/blob/main/QuantumultX/Rewrite/HTTPDNS.Block.conf",
    "Stash": "https://github.com/VirgilClyne/GetSomeFries/blob/main/stoverride/HTTPDNS.Block.stoverride",
    "Egern": "https://github.com/fmz200/wool_scripts/blob/main/Surge/module/blockHTTPDNS.module",  # Egern 兼容 Surge 模块，参考同一份
}

# 按路径拦截的 HTTPDNS 接口：(分组, 说明, [正则])。只收录主机没有被上面的域名、IP 规则整个拦截的条目：
# 支付宝 amdc.alipay.com、百度、B 站、京东、微信 dns.weixin.qq.com、企业微信、阿里云 203.107.1.0/24 等已由规则整个拦截，不再重复。
# 未收录：字节跳动 *.zijieapi.com/get_domains（zijieapi.com 是抖音等 App 共用的接口域名）、
# 喜马拉雅登录接口、虎牙监控上报，以及网易邮箱、91160 的配置接口（都不是 HTTPDNS）。
# 上游的 182.256.116.116（QQ 音乐）不是合法 IPv4，按 fmz200 改为 182.254.116.116；IPv6 地址在 URL 中带方括号。
REWRITES = [
    ("通用解析接口", "直接访问任意 IP 的明文 HTTPDNS 请求（/d、/ss、/resolve、/v2/resolv、非标准端口的 /httpdns/），用于拦截尚未收录的服务器，已避开嘀嗒出行依赖的两个地址", [
        r"^http:\/\/(?:\d+\.\d+\.\d+\.(?:\d|[1-8]\d|9[1-9]|\d\d\d)|(?:\d|\d\d|1[02-9]\d|11[0-8]|2\d\d)\.\d+\.\d+\.90)(?:\/v?\d+)?\/(?:sign_)?(?:(?:d|ss)[46]?|resolve)\?",
        r"^http:\/\/\[[0-9a-fA-F:]+\](?:\/v?\d+)?\/(?:sign_)?(?:(?:d|ss)[46]?|resolve)\?",
        r"^http:\/\/\d+\.\d+\.\d+\.\d+\/v\d\/resolv\?",
        r"^http:\/\/\d+\.\d+\.\d+\.\d+:\d+\/httpdns\/",
        r"^http:\/\/\[[0-9a-fA-F:]+\]:\d+\/httpdns\/",
    ]),
    ("淘宝调度接口", "直接用 IP 访问的 AMDC 调度接口（域名 amdc.m.taobao.com 已由规则整个拦截）", [
        r"^http:\/\/47\.246\.103\.9\/amdc\/mobileDispatch",
        r"^http:\/\/47\.246\.103\.10\/amdc\/mobileDispatch",
        r"^http:\/\/59\.82\.113\.10\/amdc\/mobileDispatch",
        r"^http:\/\/59\.82\.113\.219\/amdc\/mobileDispatch",
    ]),
    ("支付宝调度接口", "AMDC 下发的域名调度信息（主域名 amdc.alipay.com 已由规则整个拦截），域名接口需要 MITM", [
        r"^https?:\/\/amdc-sibling\.alipay\.com\.cn\/s?query",
        r"^https?:\/\/110\.76\.8\.150\/squery",
        r"^https?:\/\/203\.209\.230\.39\/squery",
        r"^https?:\/\/203\.209\.245\.102\/squery",
        r"^https?:\/\/203\.209\.245\.158\/squery",
        r"^https?:\/\/203\.209\.247\.95\/squery",
        r"^https?:\/\/203\.209\.250\.41\/squery",
        r"^https?:\/\/203\.209\.250\.114\/squery",
        r"^https?:\/\/203\.209\.251\.147\/squery",
        r"^https?:\/\/\[2400:b180:6001::18f\]\/squery",
        r"^https?:\/\/\[2400:b200:1005:3000::155\]\/squery",
        r"^https?:\/\/\[2400:b200:1005:3000::1d3\]\/squery",
        r"^https?:\/\/\[2400:b200:5000:b000::c8\]\/squery",
    ]),
    ("腾讯云解析接口", "DNSPod HTTPDNS 的 /d 接口，拼多多、QQ 音乐等 App 使用", [
        r"^https?:\/\/119\.29\.29\.29\/d",
        r"^http:\/\/182\.254\.116\.116\/d",
        r"^http:\/\/81\.69\.130\.131\/d",
        r"^http:\/\/101\.35\.204\.35\/d",
        r"^http:\/\/101\.35\.212\.35\/d",
        r"^http:\/\/114\.110\.96\.6\/d",
        r"^http:\/\/114\.110\.96\.26\/d",
        r"^http:\/\/114\.110\.97\.30\/d",
        r"^http:\/\/114\.110\.97\.97\/d",
        r"^http:\/\/121\.5\.84\.85\/d",
        r"^http:\/\/\[240c:409f::3:0:163\]\/d",
        r"^http:\/\/\[240c:409f::3:0:359\]\/d",
        r"^http:\/\/\[2402:4e00:1411:201:0:9964:ba21:5a41\]\/d",
    ]),
    ("阿里云解析接口", "阿里云 HTTPDNS 的 IPv6 地址（IPv4 的 203.107.1.0/24 已由规则整个拦截），需要 MITM", [
        r"^https?:\/\/\[2401:b180:2000:30::1c\]\/\d+\/d",
        r"^https?:\/\/\[2401:b180:2000:20::10\]\/\d+\/d",
    ]),
    ("微信 CDN 调度", "微信获取 CDN 地址的接口", [
        r"^https?:\/\/short\.weixin\.qq\.com\/cgi-bin\/micromsg-bin\/getcdndns",
        r"^https?:\/\/hkextshort\.weixin\.qq\.com\/cgi-bin\/micromsg-bin\/getcdndns",
    ]),
    ("其它 App 解析接口", "美团、微博、知乎、虎牙、YY、金山云的 HTTPDNS 接口", [
        r"^http:\/\/103\.37\.155\.60\/fetch",
        r"^http:\/\/api\.weibo\.cn\/2\/httpdns\/config",
        r"^http:\/\/api\.weibo\.cn\/httpdns\/config",
        r"^http:\/\/103\.41\.167\.237\/v2\/resolv",
        r"^http:\/\/cdn\.wup\.huya\.com\/launch\/queryHttpDns",
        r"^http:\/\/103\.44\.58\.64\/md\?",
        r"^http:\/\/162\.14\.3\.250\/v4",
    ]),
    ("喜马拉雅解析接口", "喜马拉雅 GSLB 的 HTTPDNS 接口，需要 MITM", [
        r"^https:\/\/gslbali\.ximalaya\.com\/linkeye-cloud\/httpdns\/",
    ]),
    ("非标准端口接口", "8053 端口的明文 HTTPDNS 接口（fmz200 收录），能否匹配取决于客户端是否处理非 80 端口的 HTTP 请求", [
        r"^http:\/\/54\.222\.159\.138:8053\/httpdns\/",
        r"^http:\/\/101\.42\.130\.147:8053\/httpdns\/",
        r"^http:\/\/106\.55\.220\.18:8053\/httpdns\/",
        r"^http:\/\/139\.196\.12\.179:8053\/httpdns\/",
    ]),
]
# 说明：「通用解析接口」与「淘宝调度接口」参考可莉的 Block_HTTPDNS.lpx（https://hub.kelee.one/plugins/Block_HTTPDNS.lpx）。
# 通用解析接口第一条不匹配以 119 开头、.90 结尾的 IP：嘀嗒出行依赖 119.29.29.90、119.28.28.90 的 /d 接口，上游为其单独放行。
# 不用负向先行断言 (?!...)，避免个别客户端的正则引擎不支持。
# 需要 MITM 的主机：支付宝备用调度域名、喜马拉雅 GSLB 走 HTTPS；119.29.29.29 与阿里云 IPv6 地址的接口也支持 HTTPS。
# 其余接口为明文 HTTP，无需 MITM
MITM = ["amdc-sibling.alipay.com.cn", "gslbali.ximalaya.com", "119.29.29.29",
        "2401:b180:2000:30::1c", "2401:b180:2000:20::10"]


def group_notes():
    """规则分组的说明取自 meta_rules.json，写成「# 分组名：说明」，供模块 README 的分类统计使用。"""
    with open(os.path.join(ROOT, "01_basic-files", "meta", "meta_rules.json"), encoding="utf-8") as fh:
        return json.load(fh).get(NAME, {}).get("groups", {})


def rule_lines(groups, prefix=""):
    notes, out = group_notes(), []
    for g, es in groups:
        out += [""] if out else []  # 分组之间空一行
        out.append(f"{prefix}# {g}：{notes[g]}" if notes.get(g) else f"{prefix}# {g}")
        out += [f"{prefix}{SR[t]},{v},REJECT" + (",no-resolve" if t in "46A" else "") for t, v in es]
    return out


def egern_rule_lines(groups):
    """Egern 规则：类型名为 *_set 去掉 _set，IP 类规则逐条加 no_resolve。"""
    notes, out = group_notes(), []
    for g, es in groups:
        out += [""] if out else []
        out.append(f"  # {g}：{notes[g]}" if notes.get(g) else f"  # {g}")
        for t, v in es:
            out += [f"  - {EGERN[t][:-4]}:", f"      match: '{v}'", "      policy: REJECT"]
            out += ["      no_resolve: true"] if t in "46A" else []
    return out


def rewrite_lines(fmt, prefix=""):
    out = []
    for g, desc, urls in REWRITES:
        out += ["", f"{prefix}# {g}：{desc}"] if out else [f"{prefix}# {g}：{desc}"]
        out += [prefix + fmt(u) for u in urls]
    return out


def write_modules(groups, updated):
    """模块文件依次为：文件头声明、使用说明注释、规则 -> 重写 -> MITM。"""
    def ini_header(client):  # Shadowrocket / QuantumultX
        return [f"#!name={MODULE_TITLE}", f"#!desc={MODULE_DESC}", f"#!date={updated}", f"#!icon={ICON}",
                f"#!homepage={HOMEPAGE}", f"#!reference={REFERENCES[client]}"]

    note = ["# 同时引用 BlockHttpDNS 规则不会冲突（同为 REJECT），也可只用本模块", ""]

    lines = ini_header("Shadowrocket") + [""] + note + ["[Rule]"] + rule_lines(groups)
    lines += ["", "[URL Rewrite]"] + rewrite_lines(lambda u: f"{u} - reject-200")
    lines += ["", "[MITM]", f"hostname = %APPEND% {', '.join(MITM)}"]
    write("Shadowrocket/module/BlockHttpDNS/BlockHttpDNS.module", lines)

    lines = [f"#!name = {MODULE_TITLE}", f"#!desc = {MODULE_DESC}", f"#!icon = {ICON}", f"#!homepage = {HOMEPAGE}",
             f"#!reference = {REFERENCES['Loon']}", f"#!date = {updated}", f"#!tag = {CATEGORY}"]
    lines += [""] + note + ["[Rule]"] + rule_lines(groups)
    lines += ["", "[Rewrite]"] + rewrite_lines(lambda u: f"request if ${{url}} ~= /{u}/i then reject(200)")
    lines += ["", "[Mitm]", f"hostname = {', '.join(MITM)}"]
    write("Loon/plugin/BlockHttpDNS/BlockHttpDNS.lpx", lines)

    lines = ini_header("QuantumultX")
    lines += ["", "# QuantumultX 的重写资源不能包含分流规则：拦截 HTTPDNS 域名与 IP 需另在 [filter_remote] 中引用 BlockHttpDNS 规则",
              "", "#[rewrite_local]"]
    lines += rewrite_lines(lambda u: f"{u} url reject-200")
    lines += ["", "#[MITM]", f"hostname = {', '.join(MITM)}"]
    write("QuantumultX/rewrite/BlockHttpDNS/BlockHttpDNS.snippet", lines)

    lines = [f"name: {MODULE_TITLE}", f"desc: {MODULE_DESC}", f"icon: {ICON}", f"category: {CATEGORY}",
             f"date: {updated}", f"homepage: {HOMEPAGE}", f"#!reference: {REFERENCES['Stash']}", "",
             "# rules 是数组，覆写时默认插入到原配置规则的前面，优先于主配置匹配", "", "rules:"]
    lines += rule_lines(groups, "  - ")
    lines = [x.replace("  - # ", "  # ") for x in lines]
    lines += ["", "http:", "  url-rewrite:"] + rewrite_lines(lambda u: f"{u} - reject-200", "    - ")
    lines += ["", "  mitm:"] + [f'    - "{h}"' if ":" in h else f"    - {h}" for h in MITM]
    lines = [x.replace("    - # ", "    # ") for x in lines]
    write("Stash/override/BlockHttpDNS/BlockHttpDNS.stoverride", lines)

    lines = [f"name: {MODULE_TITLE}", f"description: {MODULE_DESC}", f"icon: {ICON}", f"homepage: {HOMEPAGE}",
             f"#!date: {updated}", f"#!reference: {REFERENCES['Egern']}", ""] + note + ["rules:"]
    lines += egern_rule_lines(groups)
    lines += ["", "url_rewrites:"]
    lines += [x for s in rewrite_lines(str) for x in
              ([f"  - match: '{s}'", "    location: 'http://reject-200/'"] if s.startswith("^") else [f"  {s}" if s else ""])]
    lines += ["", "mitm:", "  hostnames:"] + [f"    - '{h}'" for h in MITM]
    write("Egern/module/BlockHttpDNS/BlockHttpDNS.yaml", lines)


def main():
    args = parse_args("生成五个客户端的 BlockHttpDNS 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)
    write_modules(groups, args.updated)


if __name__ == "__main__":
    main()
