#!/usr/bin/env python3
"""同步 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的腾讯规则，生成四个客户端的 Tencent 与 TencentGlobal 规则。

五个来源全部参与合并去重，再拆成两个规则：
  - TencentGlobal：腾讯的海外服务（GLOBAL_SUFFIX、GLOBAL_PATTERN 命中的域名，加上 GLOBAL_EXTRA 中的海外子域名），
    以及位于中国大陆以外的 IP，可单独走代理。
  - Tencent：其余的中国大陆服务，可走直连。
GLOBAL_EXTRA 中的子域名位于 Tencent 的上级后缀之下（如 wetv.qq.com 在 qq.com 下），TencentGlobal 必须放在 Tencent 之前。
Tencent 按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「腾讯其它」分组，TencentGlobal 按 GLOBAL_GROUPS 归类。
EXCLUDE_SUFFIX 中的域名不收录（写明原因）；中文域名转成 Punycode；USER-AGENT 不收录。
IP 段只保留落在 TENCENT_NETS（RIPEstat 核对的 AS132203 公告段）内的条目：来源中的中国电信地址无法核实归属，
103.7.28.0/22 虽注册给腾讯，但 2017 年后已无公告，均不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/Tencent/Tencent.list、<客户端>/rules/TencentGlobal/TencentGlobal.list
  Stash：Stash/rules/<规则名>/<规则名>_Domain.yaml/.list、<规则名>_IP.yaml/.list

用法：
  python3 01_basic-files/build-rules/build_rules_tencent.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_tencent.py --updated 2026-12-20
  python3 01_basic-files/build-rules/build_rules_tencent.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py Tencent TencentGlobal 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "Tencent"
GLOBAL_NAME = "TencentGlobal"

# 来源文件名 → 原始地址（与 meta_rules.json 中 Tencent 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_tencent.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/tencent.list",
    "ACL4SSR_Tencent.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Tencent.list",
    "LM-Firefly_Tencent.list": "https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/Tencent.list",
    "blackmatrix7_Tencent.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Tencent/Tencent.list",
    "blackmatrix7_Tencent_Domain.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Tencent/Tencent_Domain.list",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "ximalaya.com",  # 喜马拉雅是独立公司（腾讯仅为股东），混在 MetaCubeX 的腾讯规则中
    "nba.com",       # NBA 全球官网，不属于腾讯（腾讯只运营中国区 NBA 业务），收录会让全球 NBA 流量走本规则
    "in.th",         # 泰国的二级域，收录会让所有 .in.th 网站走本规则（LM-Firefly、blackmatrix7 中误写）
}

# 拆到 TencentGlobal 的海外服务域名（含其子域名），按 GLOBAL_GROUPS 分组
GLOBAL_SUFFIX = {
    # 微信海外版（WeChat）
    "wechat.com", "wechatapp.com", "wechat.org", "wechat.me", "wechatmessenger.com", "wechatmessenger.us", "wechatapp.us",
    "wechatlegal.com", "wechatlegal.net",
    # 跨境支付与海外充值
    "wechatpay.com", "wechatpay.com.hk", "wechatpay.com.my", "globaltenpay.com", "tenpayglobal.com", "midasbuy.com",
    # 海外视频、音乐与网文
    "wetv.vip", "wetvinfo.com", "joox.com", "webnovel.com",
    # 海外游戏发行与工作室
    "levelinfinite.com", "proximabeta.com", "nikke-en.com", "tencentgames.co", "tencentgames.us",
    "lightspeed-dc.com", "lightspeed-lic.com", "lightspeed-og.com",
    # 腾讯云国际站与海外调度
    "tencentcloud.com", "intltencentcos.com", "ovscdns.com", "ovscdns.net",
    # 海外安全产品、运营与地区官网
    "mobilemgr-global.com", "mobilemgr-global.net", "pcmgr-global.com", "pcmgr-global.net", "tav-global.com", "tav-global.net",
    "pgosglobal.com", "overseasops.com", "rumt-sg.com", "rumt-us.com", "qqjapan.com", "tencent.com.hk", "tencent.co.id",
}
GLOBAL_PATTERN = re.compile(r"^tdns[a-z]+ovs\d\.com$")  # 腾讯云海外节点的 DNS 调度域名（tdnsdlovs1.com 等）

# 来源只以上级后缀收录、需要单独拆到 TencentGlobal 的海外子域名（参考 Global 规则中的腾讯海外服务）
GLOBAL_EXTRA = [
    "wetv.qq.com",
    *[f"{r}.{d}" for d in ("myqcloud.com", "tencentcos.com") for r in (
        "ap-hongkong", "ap-singapore", "ap-bangkok", "ap-jakarta", "ap-mumbai", "ap-seoul", "ap-tokyo",
        "eu-frankfurt", "eu-moscow", "na-ashburn", "na-siliconvalley", "na-toronto", "sa-saopaulo")],
    "coshk.myqcloud.com", "cossgp.myqcloud.com", "cosger.myqcloud.com", "cosca.myqcloud.com",
    "hk.file.myqcloud.com", "sgp.file.myqcloud.com", "ger.file.myqcloud.com", "ca.file.myqcloud.com",
]

# 位于中国大陆以外的 IP 段（RIPEstat maxmind-geo-lite 核对：新加坡、香港），拆到 TencentGlobal
GLOBAL_NETS = [ip.ip_network(n) for n in ("101.32.104.0/21", "101.32.118.0/23", "101.32.132.0/22", "129.226.96.0/20", "129.226.2.0/23")]

GLOBAL_GROUPS = [
    ("微信海外版", r"wechat(?!pay)"),
    ("跨境支付", r"pay|midas"),
    ("视频音乐与网文", r"wetv|joox|webnovel"),
    ("游戏", r"game|levelinfinite|proximabeta|nikke|lightspeed"),
    ("腾讯云国际", r"tencentcloud|cos|ovscdns|tdns|myqcloud"),
]
GLOBAL_GROUPS = [(g, re.compile(r)) for g, r in GLOBAL_GROUPS]
GLOBAL_REST = "海外安全、运营与地区官网"

# 腾讯 AS132203 的公告段（RIPEstat prefix-overview 核对），来源中的 IP 只保留落在其中的条目
TENCENT_NETS = [ip.ip_network(n) for n in (
    "101.32.104.0/21", "101.32.118.0/23", "101.32.132.0/22", "103.238.16.0/23", "129.226.96.0/20", "129.226.2.0/23",
)]

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「腾讯其它」
GROUPS = [
    ("广告与统计", r"gdt|tencentads|tencentadx|adsmind|beacon|tencentmind|tjstats|tencentdmp|tpdmp"),
    ("支付", r"tenpay|wechatpay|midas|^cft|caifutong|mjxpay|qbanking|kachabank|cosdnsresolve-wxzf"),
    ("微信", r"weixin|wechat|wxapp|wxs\.|wxqcloud|^wx|weapp|servicewechat|wecom|mmbiz|mmec|g0wx|minishops|mini-program"),
    ("腾讯会议", r"wemeet|tmeet|meeting|voov"),
    ("腾讯音乐", r"tencentmusic|^tme|kugou|kugoo|kuwo|koowo|kwsou|kgimg|kglink|joox|qqmusic|lazyaudio|^y\.qq|wesing|music|^ktv\.|97ting|fanxinglive|guguyuyin"),
    ("阅文与网文", r"qidian|yuewen|hongxiu|xxsy|readnovel|lrts|lanren|webnovel|qdmm|yueduyun|chuangshi|xs8|tingshu|tingbook|motie|xiang|novel|aireads"
                r"|dushu|kanshu|yuedu|reader|wenxue|cmfu|^qd(kefu|webim|wpa|url|stsy)|rongshuxia|huameng|qdwenxue|yayagushi"),
    ("腾讯视频", r"wetv|qqvideo|tencentvideo|tenvideo|video|qqlive|v\.qq"),
    ("游戏", r"game|gamer|pubg|supercell|proximabeta|levelinfinite|lolm|^lol|honor|wegame|tgpa|anticheat|nikke|brawlstars|boombeach"
           r"|clashofclans|clashroyale|haydaypop|roco|crossfire|^cfm|tencentgames|igame|playerunknown|esports|battle|ludo|mahjong|texasholdem"
           r"|ringofelysium|realmofswords|codm|arenabreakout|morefun|lightspeed|timi|nextstudios|itop|msdk|^ggo|sgyouxi|sgyeyou|happyhlddz"
           r"|roblox|nintendo|dyinglight|metalrevolution|jxqy|sixjoy|joyworkshop|ihappystudio|sundaydragon|nazarstudios|tiantiancaige"),
    ("斗鱼与虎牙", r"douyu|huya|msstatic|dyhjw"),
    ("搜狗", r"sogou|soso|sougou|^sogo\.|go2map|pinyin"),
    ("腾讯云", r"qcloud|tencentcloud|myqcloud|tencentcos|tencent-cloud|tencentyun|dnspod|dnsv\d|tcdn|cdn|coding|cloud|tencentcs|tcb|tcloudbase"
             r"|tcaplus|apigw|tdmq|tencentclb|tencentcdb|tencentdb|tencentes|tencentscf|tencentvpc|tdns|tlive|txelive|txelvb|edgeone|^eo-|^eo[a-z]"
             r"|^teo|^qeo|dnse\d|dnsoe|dnsxv|ettdns|gslb|igtm|httpdns|rtc|tendb|tendis|polarismesh|light-cos|raydata|txmdb|tmgdb|qgodb|qymdb|cmgdb"
             r"|gaap|fyeds|fymall|spark-page|tsa-?page|mylightsite|myelasticsearch|tvodapi|vod-content|univod|eovod|acclb|acctdns"),
    ("企业服务", r"exmail|tbizmail|onexmail|rtx|tapd|iwiki|foxmail|qmail|wecom|lightalk|ioasaas|hr-welink|hrcwelink|tidaas|onwork|txbyod|byodonline"),
    ("短链与下载", r"url|jmp|jump|^\d{3}dl\.cn|short|txdl|myappdl|timedl|putdl"),
    ("QQ", r"qq|qzone|gtimg|qpic|qlogo|ptlogin|idqq|imqq|qplus|pengyou|taotao|qrobot"),
    ("核心与官网", r"tencent|xn--|^myapp\.com$"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "腾讯其它"


def norm(d):
    d = d.strip().lower().rstrip(".")
    return d if d.isascii() else d.encode("idna").decode()


def under(d, sufs):
    p = d.split(".")
    return any(".".join(p[i:]) in sufs for i in range(len(p)))


def excluded(d):
    return under(d, EXCLUDE_SUFFIX)


def is_global(d):
    return under(d, GLOBAL_SUFFIX) or bool(GLOBAL_PATTERN.match(d))


def classify(d, groups=None, rest=REST):
    for g, rx in groups or GROUPS:
        if rx.search(d):
            return g
    return rest


def ip_groups(v4, v6):
    return [("IP段", [("4", str(n)) for n in ip.collapse_addresses(v4)] + [("6", str(n)) for n in ip.collapse_addresses(v6)])]


def bucket(suffix, exact, groups, rest):
    order = [g for g, _ in groups] + [rest]
    buckets = {g: [] for g in order}
    for d in sorted(suffix | exact, key=domain_sort_key):
        buckets[classify(d, groups, rest)].append(("S" if d in suffix else "D", d))
    return [(g, buckets[g]) for g in order]


def build_groups(src_dir):
    suffix, exact, keyword, v4, v6 = set(), set(), [], [], []
    for fname, url in SOURCES.items():
        for s in read_source(fname, url, src_dir):
            if fname.startswith("MetaCubeX"):  # MetaCubeX geosite：+.x 为后缀，否则为精确域名
                (suffix.add(norm(s[2:])) if s.startswith("+.") else exact.add(norm(s)))
                continue
            if fname.endswith("_Domain.list"):  # blackmatrix7 DOMAIN-SET：.x 为后缀，否则为精确域名
                (suffix.add(norm(s[1:])) if s.startswith(".") else exact.add(norm(s)))
                continue
            t, v = [x.strip() for x in s.split(",")[:2]]
            if t == "DOMAIN-SUFFIX":
                suffix.add(norm(v))
            elif t == "DOMAIN":
                exact.add(norm(v))
            elif t == "DOMAIN-KEYWORD":
                keyword.append(v.lower())
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                if any(n.version == t_.version and n.subnet_of(t_) for t_ in TENCENT_NETS):
                    (v4 if n.version == 4 else v6).append(n)
            # USER-AGENT 不收录

    suffix = {d for d in suffix if not excluded(d)}
    exact = {d for d in exact if not excluded(d)}
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    keyword = [k for k in keyword if not any(o != k and o in k for o in keyword)]

    # 拆分：海外服务与海外 IP 进入 TencentGlobal，其余留在 Tencent
    g_suffix = {d for d in suffix if is_global(d)} | set(GLOBAL_EXTRA)
    g_exact = {d for d in exact if is_global(d)}
    g_suffix, g_exact = dedupe_domains(g_suffix, g_exact)
    suffix, exact = suffix - g_suffix, exact - g_exact
    is_g_ip = lambda n: any(n.version == g.version and n.subnet_of(g) for g in GLOBAL_NETS)
    g4, g6 = [n for n in v4 if is_g_ip(n)], [n for n in v6 if is_g_ip(n)]
    v4, v6 = [n for n in v4 if not is_g_ip(n)], [n for n in v6 if not is_g_ip(n)]

    cn = bucket(suffix, exact, GROUPS, REST) + [("关键词", [("K", k) for k in keyword])] + ip_groups(v4, v6)
    gl = bucket(g_suffix, g_exact, GLOBAL_GROUPS, GLOBAL_REST) + ip_groups(g4, g6)
    return [(g, es) for g, es in cn if es], [(g, es) for g, es in gl if es]


def main():
    args = parse_args("生成四个客户端的 Tencent 与 TencentGlobal 规则")
    cn, gl = build_groups(args.src)
    for name, groups in ((NAME, cn), (GLOBAL_NAME, gl)):
        write_list(name, name, groups, args.updated)
        write_stash(name, f"{name}_Domain", groups, "domain", args.updated, name=name)
        if only(groups, "46"):
            write_stash(name, f"{name}_IP", groups, "ipcidr", args.updated, name=name)


if __name__ == "__main__":
    main()
