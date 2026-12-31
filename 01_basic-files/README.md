# 01_basic-files

> **生成工具**
>
> 存放本仓库的生成脚本与元数据：规则文件生成脚本从上游来源同步并整理出五个客户端的原生格式规则，README 生成脚本从规则、模块文件解析统计数据并生成各级 README，元数据 JSON 保存简介、分组说明、注意事项与数据来源等无法从文件解析的内容。生成出来的文件都不要手动编辑，修改脚本或元数据后重新运行即可。

## 目录结构

```
build-rules/   规则文件生成脚本 build_rules_<规则>.py 与公共模块 build_rules_common.py
gen/           README 与图标订阅生成脚本 gen_*.py
meta/          元数据 meta_rules.json、meta_modules.json
```

## 文件一览

| 文件 | 类型 | 作用 |
| --- | --- | --- |
| [build_rules_common.py](./build-rules/build_rules_common.py) | 公共模块 | 规则文件生成脚本共用的函数：读取来源、去掉被上级后缀覆盖的域名、按五个客户端的格式输出并写统计头 |
| [build_rules_lan.py](./build-rules/build_rules_lan.py) | 规则文件生成 | 生成 LAN 规则 |
| [build_rules_adblock_exclude.py](./build-rules/build_rules_adblock_exclude.py) | 规则文件生成 | 生成 AdBlock 规则，并排除误拦条目 |
| [build_rules_blockhttpdns.py](./build-rules/build_rules_blockhttpdns.py) | 规则文件生成 | 生成 BlockHttpDNS（拦截 HTTPDNS）规则，以及五个客户端的 BlockHttpDNS 模块 |
| [build_rules_china.py](./build-rules/build_rules_china.py) | 规则文件生成 | 生成 China 规则 |
| [build_rules_global.py](./build-rules/build_rules_global.py) | 规则文件生成 | 生成 Global 规则 |
| [build_rules_ai_split.py](./build-rules/build_rules_ai_split.py) | 规则文件生成 | 把 AI 规则按厂商分组拆分成 `AI/<厂商>/` 细分规则，「通用依赖」拆为 `AI/Common/` |
| [build_rules_egern.py](./build-rules/build_rules_egern.py) | 规则文件生成 | 从 Shadowrocket 规则转换出 Egern 规则集，用于手工维护的 AI、Telegram，或改格式后重新生成全部 |
| [build_rules_apple.py](./build-rules/build_rules_apple.py) | 规则文件生成 | 生成 Apple 规则 |
| [build_rules_baidu.py](./build-rules/build_rules_baidu.py) | 规则文件生成 | 生成 Baidu 规则 |
| [build_rules_bankcn.py](./build-rules/build_rules_bankcn.py) | 规则文件生成 | 生成 BankCN（国内银行）规则 |
| [build_rules_bilibili.py](./build-rules/build_rules_bilibili.py) | 规则文件生成 | 生成 BiliBili 规则 |
| [build_rules_crypto.py](./build-rules/build_rules_crypto.py) | 规则文件生成 | 生成 CryptoCurrency 规则 |
| [build_rules_douyin.py](./build-rules/build_rules_douyin.py) | 规则文件生成 | 生成 DouYin 规则 |
| [build_rules_financecn.py](./build-rules/build_rules_financecn.py) | 规则文件生成 | 生成 FinanceCN（国内金融）规则 |
| [build_rules_github.py](./build-rules/build_rules_github.py) | 规则文件生成 | 生成 GitHub 规则 |
| [build_rules_google.py](./build-rules/build_rules_google.py) | 规则文件生成 | 生成 Google 规则（不含 YouTube） |
| [build_rules_ipgeo.py](./build-rules/build_rules_ipgeo.py) | 规则文件生成 | 生成 IPGeo（IP 归属地检测）规则 |
| [build_rules_meta.py](./build-rules/build_rules_meta.py) | 规则文件生成 | 生成 Meta 规则 |
| [build_rules_microsoft.py](./build-rules/build_rules_microsoft.py) | 规则文件生成 | 生成 Microsoft 规则 |
| [build_rules_paypal.py](./build-rules/build_rules_paypal.py) | 规则文件生成 | 生成 PayPal 规则 |
| [build_rules_porn.py](./build-rules/build_rules_porn.py) | 规则文件生成 | 生成 Porn 规则 |
| [build_rules_talkatone.py](./build-rules/build_rules_talkatone.py) | 规则文件生成 | 生成 Talkatone 规则 |
| [build_rules_tencent.py](./build-rules/build_rules_tencent.py) | 规则文件生成 | 生成 Tencent 与 TencentGlobal 规则 |
| [build_rules_tiktok.py](./build-rules/build_rules_tiktok.py) | 规则文件生成 | 生成 TikTok 规则 |
| [build_rules_x.py](./build-rules/build_rules_x.py) | 规则文件生成 | 生成 X（X/Twitter）规则 |
| [build_rules_xiaohongshu.py](./build-rules/build_rules_xiaohongshu.py) | 规则文件生成 | 生成 XiaoHongShu 规则 |
| [build_rules_youtube.py](./build-rules/build_rules_youtube.py) | 规则文件生成 | 生成 YouTube 规则 |
| [gen_readme.py](./gen/gen_readme.py) | README 生成 | 生成各规则目录 `<客户端>/rules/<规则名>/` 下的 README.md |
| [gen_module_readme.py](./gen/gen_module_readme.py) | README 生成 | 生成各模块、插件、重写、覆写目录下的 README.md |
| [gen_root_readme.py](./gen/gen_root_readme.py) | README 生成 | 生成仓库根目录的 README.md，汇总规则与模块，并整理「特别感谢」 |
| [gen_icon_json.py](./gen/gen_icon_json.py) | 订阅生成 | 生成 `image/<集合>/<风格>/` 下的图标订阅 JSON |
| [meta_rules.json](./meta/meta_rules.json) | 元数据 | 分流规则的简介、分组说明、注意事项、使用说明示例与数据来源 |
| [meta_modules.json](./meta/meta_modules.json) | 元数据 | 模块、插件、重写、覆写额外的注意事项 |

## 规则文件生成

以下规则的规则文件由脚本生成。修改条目、来源或排除名单时改脚本，再重新生成。

| 规则 | 脚本 | 数据 | 排除名单 |
| --- | --- | --- | --- |
| LAN | `build_rules_lan.py` | 脚本内手工整理的 `GROUPS`，IP 段以 IANA 特殊用途地址登记表为准，不下载来源 | — |
| AdBlock | `build_rules_adblock_exclude.py` | ACL4SSR、LM-Firefly 合并去重，Loyalsoldier 仅列为参考 | `EXCLUDE_KEYWORD` / `EXCLUDE_SUFFIX` |
| BlockHttpDNS | `build_rules_blockhttpdns.py` | QuixoticHeart、MetaCubeX、VirgilClyne、fmz200 模块的 `[Rule]` 段与 your98k 覆写的 `rules` 段合并去重，另加 `EXTRA_SUFFIX` 手工补充的域名，域名按 `GROUPS`（正则）按厂商分组，IP 统一放在一组，同时生成 BlockHttpDNS 模块，规则段写入同样的条目，另加 `REWRITES` 中按路径拦截的接口 | `BROAD_NETS`（宽泛网段）/ `EXCLUDE_DOMAINS` / `EXCLUDE_NETS` |
| China | `build_rules_china.py` | ACL4SSR、Loyalsoldier、blackmatrix7 合并去重，另合并 MetaCubeX geoip 的 IP 段，IP 段聚合，MetaCubeX geosite 与 QuixoticHeart 的域名列表只列为参考，已在 BankCN 中的域名自动排除（更新 BankCN 后要重新生成 China） | `SKIP_SUFFIX` / `SKIP_KEYWORD` / `EXCLUDE_LISTS` |
| Global | `build_rules_global.py` | 只同步 blackmatrix7，其它来源仅列为参考 | — |
| AI 细分规则 | `build_rules_ai_split.py` | 读取手工维护的 AI 规则，按 `VENDORS` 拆分到 OpenAI、Anthropic、Google、xAI、Meta、Microsoft、Apple，「通用依赖」拆到 Common，其余分组归入 Others，不下载来源，也没有参数 | — |
| Apple | `build_rules_apple.py` | MetaCubeX、QuixoticHeart、LM-Firefly、Loyalsoldier 合并去重，按 `GROUPS`（正则）分组，未命中的归入「品牌保护与其它」，中文域名转成 Punycode，IP 段只保留 `APPLE_NETS` / `APPLE_NETS6`（RIPEstat 核对的 AS714 公告段）内的条目 | `EXCLUDE_SUFFIX` |
| Baidu | `build_rules_baidu.py` | MetaCubeX、LM-Firefly、blackmatrix7 合并去重，按 `GROUPS`（正则）分组，未命中的归入「百度其它」，中文域名转成 Punycode | `EXCLUDE_SUFFIX` |
| BankCN | `build_rules_bankcn.py` | 只同步 MetaCubeX，全部收录，按 `GROUPS`（正则）分组，未命中的归入「其它」，来源缺失的域名补在 `EXTRA_SUFFIX` | — |
| BiliBili | `build_rules_bilibili.py` | MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 的大陆版、港澳台番剧与海外版规则合并去重，按 `GROUPS`（正则）分组，海外版域名归入「海外版」，`INTL_NETS` 内的 IP 归入「海外IP段」 | `EXCLUDE_SUFFIX` / `EXCLUDE_NETS` |
| CryptoCurrency | `build_rules_crypto.py` | MetaCubeX、QuixoticHeart、ACL4SSR、blackmatrix7、iab0x00 合并去重，按 `GROUPS`（正则）分组，未归类的新域名进入「其它」 | `EXCLUDE_SUFFIX` |
| DouYin | `build_rules_douyin.py` | MetaCubeX、QuixoticHeart、ACL4SSR、blackmatrix7 合并去重，LM-Firefly 只取 `LM_SECTIONS` 中与抖音相关的分段，「字节跳动」通用段再按 `LM_BASE_ALLOW` / `LM_BASE_DENY` 过滤，扩充前已收录的保留在 `LM_BASE_KEEP`，按 `GROUPS`（正则）分组，未命中的归入「字节跳动其它」，已在 TikTok、AI 规则中的域名自动排除 | `EXCLUDE_SUFFIX` |
| FinanceCN | `build_rules_financecn.py` | 只同步 MetaCubeX，全部收录，按 `GROUPS`（正则）分组，未命中的归入「其它」，来源缺失的域名补在 `EXTRA_SUFFIX` | — |
| GitHub | `build_rules_github.py` | MetaCubeX、LM-Firefly、blackmatrix7 合并去重，按 `GROUPS`（正则）分组，未命中的归入「品牌、活动与其它」，`is_github()` 供 Microsoft 规则排除 GitHub 域名 | `EXCLUDE_SUFFIX` |
| Google | `build_rules_google.py` | MetaCubeX、QuixoticHeart（只取域名）、LM-Firefly、ACL4SSR、Loyalsoldier、blackmatrix7 合并去重，按 `GROUPS` 分组，YouTube 域名留给 YouTube 规则，单标签后缀只保留 `BRAND_TLDS` | `YOUTUBE_DOMAINS` / `YOUTUBE_IPS` / `EXCLUDE_DOMAINS` |
| IPGeo | `build_rules_ipgeo.py` | 只同步 MetaCubeX，全部收录，按 `GROUPS`（正则）分组，国内站点按 `.cn` 与 `CN_SITES` 识别，未命中的归入「IP 查询与归属地」 | — |
| Meta | `build_rules_meta.py` | MetaCubeX、LM-Firefly、blackmatrix7 合并去重，按 `GROUPS` 分组，未归类的域名进入「品牌保护与拼写变体」，来源缺失的域名补在 `EXTRA_SUFFIX`，IP 段只保留 `META_NETS`（RIPEstat 核对的 AS32934 公告段）内的条目 | `EXCLUDE_SUFFIX` |
| Microsoft | `build_rules_microsoft.py` | MetaCubeX、QuixoticHeart、LM-Firefly、blackmatrix7 合并去重，按 `GROUPS`（正则）分组，未命中的归入「收购、活动与其它」，单标签后缀只保留品牌顶级域 `BRAND_TLDS`，GitHub 域名按 `build_rules_github.is_github()` 排除 | `EXCLUDE_SUFFIX` / `EXCLUDE_DOMAINS` |
| PayPal | `build_rules_paypal.py` | MetaCubeX、QuixoticHeart、LM-Firefly、blackmatrix7 合并去重，按 `GROUPS`（正则）分组，未命中的归入「品牌保护与拼写变体」，中文域名转成 Punycode | — |
| Porn | `build_rules_porn.py` | MetaCubeX、ACL4SSR、LM-Firefly 合并去重，按 `GROUPS`（正则）分组，未命中的归入「成人网站」 | `EXCLUDE_SUFFIX` |
| Talkatone | `build_rules_talkatone.py` | MetaCubeX、QuixoticHeart、iab0x00 合并去重，按 `GROUPS`（域名集合）分组，未列出的归入「其它依赖」 | `EXCLUDE_SUFFIX` |
| Tencent、TencentGlobal | `build_rules_tencent.py` | MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 合并去重，`GLOBAL_SUFFIX`、`GLOBAL_PATTERN` 命中的海外服务、`GLOBAL_EXTRA` 中的海外子域名与 `GLOBAL_NETS` 内的海外 IP 拆到 TencentGlobal，其余按 `GROUPS`（正则）分组留在 Tencent，中文域名转成 Punycode，IP 段只保留 `TENCENT_NETS` 内的条目 | `EXCLUDE_SUFFIX` |
| TikTok | `build_rules_tiktok.py` | MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 合并去重，按 `GROUPS` 分组，未归类的新域名进入「其它」 | `EXCLUDE_SUFFIX` |
| X | `build_rules_x.py` | MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 合并去重，按 `GROUPS` 分组，未归类的新域名进入「其它」 | `EXCLUDE_SUFFIX` |
| XiaoHongShu | `build_rules_xiaohongshu.py` | MetaCubeX、blackmatrix7 合并去重，按 `GROUPS`（域名集合）分组，未列出的归入「其它」 | `EXCLUDE_SUFFIX` |
| YouTube | `build_rules_youtube.py` | MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 合并去重，按 `GROUPS` 分组，与 Google 共用的域名留在 Google 规则，来源缺失的域名补在 `EXTRA_SUFFIX` | `SHARED_SUFFIX` |

```bash
python3 01_basic-files/build-rules/build_rules_china.py                       # 在线下载来源并生成，UPDATED 取今天
python3 01_basic-files/build-rules/build_rules_china.py --updated 2026-12-16  # 指定 UPDATED
python3 01_basic-files/build-rules/build_rules_china.py --src <目录>           # 用已下载的来源文件（文件名同脚本 SOURCES 的键）
```

- 各规则文件生成脚本用法相同。LAN 不下载来源，只有 `--updated` 参数。`build_rules_ai_split.py` 直接运行即可，UPDATED 沿用 AI 规则。
- 脚本中的 `SOURCES` 与 `meta_rules.json` 中该规则的 `sources` 保持一致。只列为参考、不参与合并的来源只写在 `meta_rules.json`。
- 发现误拦或不该收录的条目时，补进对应脚本的排除名单，并在注释中写明原因。
- 改输出格式时只改 `build_rules_common.py`，所有规则文件生成脚本会一起生效。

## 无需生成脚本

AI 与 Telegram 的规则文件是手工维护的原稿，没有生成脚本，直接修改五个客户端的规则文件。AI 的细分规则（`AI/<厂商>/`）不在此列：它们由 `build_rules_ai_split.py` 从 AI 规则拆分生成，改完 AI 规则后重新运行即可，不要直接修改细分规则文件。

| 规则 | 不用脚本生成的原因 |
| --- | --- |
| AI | 只收录 AI 专用的子域名，`googleapis.com`、`facebook.com`、`cloudflare.com` 这类整站共用的域名不收录，同一来源中哪些能收需要逐条判断。参考了 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 等七个仓库，各家口径不一：有的整站收录、有的只收子域名，还有 `DOMAIN-REGEX` 需改写成 `DOMAIN-WILDCARD`。IP 段还要用 RIPEstat 核对持有人，剔除属于云服务商的条目。这些都写不成固定的合并逻辑 |
| Telegram | 条目少（约 50 条），按「核心与生态」「Telegraph」「CDN与文件」等分组手工整理。IP 段以 Telegram 官方 `cidr.txt` 为准，ASN 需用 RIPEstat 核对实际公告的 IP 段，剔除不属于 Telegram 的条目，各来源只作参考 |

更新这两条规则时：

1. 读 `meta_rules.json` 中该规则的 `sources`，逐个重新检索。
2. 列出现有规则还没覆盖的条目，逐条核对后决定是否收录，并按 AGENTS.md「整理规则」的要求去重。
3. 五个客户端的规则文件同步修改，并更新文件头的统计数与 `# UPDATED:`。Egern 版不用手改，运行 `build_rules_egern.py AI Telegram` 从 Shadowrocket 版转换。
4. AI 规则修改后，运行 `build_rules_ai_split.py` 重新拆分细分规则，再生成 README。

## README 与订阅生成

```bash
python3 01_basic-files/gen/gen_readme.py              # 生成所有规则的 README
python3 01_basic-files/gen/gen_readme.py AI           # 只生成指定规则
python3 01_basic-files/gen/gen_module_readme.py       # 生成所有模块的 README
python3 01_basic-files/gen/gen_root_readme.py         # 生成根目录 README
python3 01_basic-files/gen/gen_icon_json.py           # 生成所有图标集合的订阅 JSON
python3 01_basic-files/gen/gen_icon_json.py Qure/dark # 只生成指定集合的某种风格
```

- 规则统计、分类统计、最后更新时间从规则文件解析。简介、分组说明、注意事项、数据来源取自 `meta_rules.json`。
- 模块的名称、简介、图标、更新时间、参考来源取自文件头。额外的注意事项取自 `meta_modules.json`。
- 根目录 README 复用规则与模块 README 的解析结果，新增、删除或修改规则与模块后都要重新运行。
- 新增或删除图标后运行 `gen_icon_json.py`，并同步更新该集合 README 中的数量。

## 元数据

### meta_rules.json

以规则名为键，每条规则可写以下字段：

| 字段 | 说明 |
| --- | --- |
| `description` | 规则简介，显示在 README 顶部 |
| `groups` | 分组说明，键为规则文件中的 `# 分组名` 注释 |
| `notes.<客户端>` | 追加到该客户端 README「注意事项」末尾的说明 |
| `sources_note` | 写在「数据来源」表格上方的说明，可写成字符串或数组（逐句拼接），用于说明哪些来源参与合并、哪些只作参考（如 China） |
| `sources` | 数据来源 `[{name, usage, urls, note?, link?, thanks?}]`：`usage` 仅作维护备注，不写入 README。`note` 写入「备注」列，只给仅作参考、未采集的来源填写，正常采集的来源不写。非 GitHub 来源可用 `link` 指定链接。数据服务、官方 IP 段等不算参考项目的来源加 `"thanks": false`，不列进根目录「特别感谢」 |
| `policy` / `tag` | 使用说明示例中的策略与规则名称（Loon、QuantumultX），不写时都用规则名 |
| `policy_fixed` | `policy` 为 `DIRECT` / `REJECT` 时默认视为固定策略。示例写内置策略、实际会换成自定义策略组时设为 `false`（如 AdBlock） |
| `position_note` | 设为 `false` 时不输出「放在 `GEOIP,CN` 之前」的通用位置说明，由 `notes` 自行说明（如 AdBlock 应放在最前面） |
| `files` | 一个规则拆成多个文件时，按引用顺序登记文件名与规则名称 `[{name, tag}]`（如 China、Global） |
| `children` | 有细分规则的上级规则（AI）中，细分规则在 README「细分规则」表中的排列顺序。细分规则本身以 `AI/OpenAI` 这样的路径为键 |
| `companions` | 建议配合本规则使用的其它规则，在使用说明末尾以提示列出，不写进引用示例，避免复制链接时重复引用（如各 AI 厂商细分规则提示配合 `AI/Common`） |

### meta_modules.json

以模块名为键，`notes.common` 对五个客户端都生效，`notes.<客户端>` 只对该客户端生效，内容追加到模块 README 的「注意事项」。
