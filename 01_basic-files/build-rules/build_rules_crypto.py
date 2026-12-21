#!/usr/bin/env python3
"""同步 MetaCubeX、QuixoticHeart、ACL4SSR、blackmatrix7、iab0x00 的加密货币规则，生成四个客户端的 CryptoCurrency 规则。

五个来源全部参与合并去重，按 GROUPS（正则，按顺序匹配）归类，未命中的域名进入「其它」分组，便于发现后补进 GROUPS。
EXCLUDE_SUFFIX 中的域名不收录（写明原因）；被其它关键词包含的关键词去掉；PROCESS-NAME 不收录。

输出：
  Shadowrocket / Loon / QuantumultX：<客户端>/rules/CryptoCurrency/CryptoCurrency.list
  Stash：Stash/rules/CryptoCurrency/CryptoCurrency_Domain.yaml/.list（不含关键词）

用法：
  python3 01_basic-files/build-rules/build_rules_crypto.py                       # 在线下载来源，UPDATED 取今天
  python3 01_basic-files/build-rules/build_rules_crypto.py --updated 2026-12-19
  python3 01_basic-files/build-rules/build_rules_crypto.py --src <目录>           # 用已下载的来源文件（文件名同 SOURCES 的键）
生成后运行 gen_readme.py CryptoCurrency 与 gen_root_readme.py 更新 README。
"""
import ipaddress as ip
import re

from build_rules_common import dedupe_domains, domain_sort_key, only, parse_args, read_source, write_list, write_stash

NAME = "CryptoCurrency"

# 来源文件名 → 原始地址（与 meta_rules.json 中 CryptoCurrency 的 sources 保持一致）
SOURCES = {
    "MetaCubeX_category-cryptocurrency.list": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-cryptocurrency.list",
    "QuixoticHeart_crypto.list": "https://raw.githubusercontent.com/QuixoticHeart/rule-set/ruleset/meta/crypto.list",
    "ACL4SSR_Crypto.list": "https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Crypto.list",
    "blackmatrix7_Cryptocurrency.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Cryptocurrency/Cryptocurrency.list",
    "iab0x00_Crypto.txt": "https://raw.githubusercontent.com/iab0x00/ProxyRules/main/Rule/Crypto.txt",
}

# 不收录的域名（含其子域名）
EXCLUDE_SUFFIX = {
    "crunchbase.com",    # 通用的企业与投融资数据库，并非加密货币服务
    "tradingview.com",   # 股票、外汇、期货等通用行情图表平台
    "wisekey.com",       # WISeKey 数字证书与身份认证（PKI）服务，证书校验会被其它网站共用
    "wisekey.com.hk",    # 同上
    "wiseid.com",        # 同上（WISeKey 数字身份）
}

# 分组 → 正则，按顺序匹配，先命中先归类；未命中的归入「其它」
GROUPS = [
    ("第三方托管子域名", r"appsflyersdk\.com$|zendesk\.com$|freshchat\.com$|\.ada\.support$|cloudfront\.net$|prismic\.io$"
                  r"|github\.io$|amazonaws\.com$|cdn\.cloudflare\.net$|stackexchange\.com$|codefi\.network$|getblock\.io$"),
    ("Binance", r"binance|bnbstatic|bnapp|bntrace|bsappapi|bscdnweb|bmwweb|^ff(bbbdc6|e390)"),
    ("OKX", r"okx|okex|oklink|xlayer"),
    ("Bybit", r"bybit|^by(abcde|apis|apps|bdc6|cbe|csi|d3c3|mj)\.|bytick"),
    ("火币与 HTX", r"huobi|^htx\.|hbabit|hbfile|heco|huo\.xyz$"),
    ("Gate", r"^gate|gateio|gateapi|gatedata|gateimg"),
    ("其它交易所", r"coinbase|kraken|kucoin|bitfinex|bitstamp|bitmex|bitget|bingx|bithumb|upbit|coinone|korbit|bitflyer"
               r"|bitbank|btcbox|coincheck|mexc|poloniex|bittrex|bibox|deribit|^cex\.io$|^crypto\.com$|^gemini\.com$"
               r"|^ftx\.|^liquid\.com$|^zb\.|^aex\.com$|asproex|probit|^osl\.com$|backpack|lighter|hyperliquid|dydx"
               r"|saasexch|bitderiv|wsot2022|localbitcoins|paxful|bisq|bitsquare|bitquick|bestchange|stealthex"
               r"|guardarian|cryptomus|coingate|chippay|wisecoin|nexo|kurs\.expert|platov|payget|delets|ramon"
               r"|onemoment|redotpay|fiat24|straitsx|polymarket|bitmart|coinex|pionex|biconomy|^hkd\.|mocortech"),
    ("钱包", r"metamask|metaswap|trustwallet|trezor|satoshilabs|onekey|safepal|tokenpocket|^token\.im$|phantom"
           r"|myetherwallet|jaxx|tronlink|walletconnect|web3modal|unisat|invity"),
    ("DeFi与NFT", r"uniswap|sushi|pancakeswap|curve\.fi|aave|compound|makerdao|1inch|synthetix|raydium|mdex|sunswap"
                r"|traderjoe|hashflow|maple|truefi|clearpool|merkl|zapper|debank|opensea|nft|cryptoslam|makersplace"
                r"|nonfungible|cryptoart|vfat|earni|defi|loanscan|dapp|metalpha|wintermute|solidifi"),
    ("区块浏览器与数据", r"scan|blockchair|blockchain\.com|^btc\.com$|tokenview|coingecko|coinmarketcap|cryptocompare"
                 r"|coinglass|glassnode|cryptoquant|nansen|dune|llama|tokenterminal|coinmetrics|intotheblock|aicoin"
                 r"|mytoken|coincodex|coincheckup|cryptorank|coinalyze|chainalysis|dextools|gmgn|icodrops|dovemetrics"
                 r"|bitnodes|ethernodes|cryptoid|cryptofees|fundingrates|digiconomist|cbeci|bitcoinvisuals|bitcoinity"
                 r"|coin\.dance|crypto51|watchtheburn|ethgasstation|masternodes|eosflare|eospark|eostracker|bloks"
                 r"|coinmap|cointrendz|thetie|bytetree|viewbase|nyctale|aimoon|1ml\.com|coinowo|debot|tradeblock"),
    ("资讯与社区", r"coindesk|bitcoinmagazine|theblock|bitcointalk|magicians|ethfans|dropsearn|apy999|dcabtc|altcoinsbox"),
    ("矿池", r"f2pool|poolin|ethermine|ewapool"),
    ("公链与项目", r"bitcoin|ethereum|solana|avax|arbitrum|optimism|^base\.org$|blast|bnbchain|eos|tron|ripple|litecoin"
               r"|dogecoin|fantom|flare|filecoin|ipfs|lightning|acinq|zksync|taiko|coredao|bitlayer|megaeth|oasis"
               r"|boba|rsk|poly\.network|chainid|devcon|vitalik|parity|lotu\.sh|wbtc|tether|block\.one|thegraph"
               r"|flashbots|infura|blockfrost|drpc|nodereal|onfinality|thirdweb|wynd|elliot"),
]
GROUPS = [(g, re.compile(r)) for g, r in GROUPS]
REST = "其它"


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
            elif t in ("IP-CIDR", "IP-CIDR6"):
                n = ip.ip_network(v, strict=False)
                (v4 if n.version == 4 else v6).append(n)
            # PROCESS-NAME 不收录

    suffix = {d for d in suffix if not excluded(d)}
    exact = {d for d in exact if not excluded(d)}
    suffix, exact = dedupe_domains(suffix, exact)
    keyword = list(dict.fromkeys(keyword))
    keyword = [k for k in keyword if not any(o != k and o in k for o in keyword)]  # okx-dns 已被 okx 包含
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
    args = parse_args("生成四个客户端的 CryptoCurrency 规则")
    groups = build_groups(args.src)
    write_list(NAME, NAME, groups, args.updated)
    write_stash(NAME, f"{NAME}_Domain", groups, "domain", args.updated, name=NAME)
    if only(groups, "46"):
        write_stash(NAME, f"{NAME}_IP", groups, "ipcidr", args.updated, name=NAME)


if __name__ == "__main__":
    main()
