# AGENTS.md

本项目是网络代理客户端的资源仓库，为 Shadowrocket、QuantumultX、Loon、Stash、Egern 提供分流规则、插件、重写脚本、ICON 图标等资源，通过 GitHub 原始链接或 CDN 被客户端远程引用。

- 仓库：`github.com/SeekMo/network-proxy-resource`，分支 `main`
- 引用链接格式：`https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/<客户端>/rules/<规则名>/<文件>`
- 回复与文档均使用中文。

## 目录约定

```
<客户端>/rules/<规则名>/     分流规则文件 + README.md
Shadowrocket/module/<应用>/  Shadowrocket 模块 <模块名>.module + README.md
Loon/plugin/<应用>/          Loon 插件 <模块名>.lpx + README.md
QuantumultX/rewrite/<应用>/  QuantumultX 重写 <模块名>.snippet + README.md
Stash/override/<应用>/       Stash 覆写 <模块名>.stoverride + README.md
Egern/module/<应用>/         Egern 模块 <模块名>.yaml + README.md
common-js/<应用>/            公共 JS：上述模块、插件、重写、覆写共用的脚本
image/<集合>/<风格>/         图片资源：图标等，按来源、风格分组存放，说明见 image/README.md
01_basic-files/              生成工具：build-rules/ 规则生成脚本、gen/ README 与图标订阅生成脚本、meta/ 元数据
```

各客户端下的 `rules/`、`module/`、`plugin/`、`rewrite/`、`override/` 目录名一律小写。规则目录直接放在 `rules/` 下，不再加分类层；唯一的例外是 AI 的细分规则，放在 `rules/AI/<厂商>/`（OpenAI、Anthropic、Google、xAI、Meta、Microsoft、Apple、Others，以及多家共用的「通用依赖」Common），由 AI 规则拆分生成，规则名写成 `AI/OpenAI`，文件名用最后一段（`OpenAI.list`、Stash 为 `OpenAI_Domain` / `OpenAI_IP`）。同一规则在五个客户端中使用相同的规则名。

模块、插件、重写、覆写中用到的 JS 脚本统一放在 `common-js/`，各客户端的配置通过链接引用，不在客户端目录下重复存放：

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/common-js/<应用>/<脚本>.js
```

## 模块 / 插件 / 重写 / 覆写

BlockHttpDNS 模块由 `build_rules_blockhttpdns.py` 与 BlockHttpDNS 规则一起生成，改脚本后重新运行，不要手动编辑；其余模块手工编写。模块按应用分组：目录用应用名（英文、首字母大写的驼峰写法，如 `Meitu`），与 `common-js/` 下的目录、`image/Qure/color/app/` 下的图标文件名一致（如 `YouTube.png`，有多个样式的带编号，如 `Meitu_01.png`）；文件名为模块名（英文、`_` 连接，如 `Meitu_AdBlock`），五个客户端相同，条目保持一致。一个应用目录目前只放一个模块（每个目录只有一份 README）。各客户端写成自己的原生格式，不依赖 Script-Hub 之类的转换工具：

| 客户端       | 后缀          | 文件头                                         | 写法                                                                                                          |
| ------------ | ------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Shadowrocket | `.module`     | `#!name=` `#!desc=` `#!date=`                  | `[Rule]` `[URL Rewrite]` `[Script]` `[MITM]`；MITM 用 `hostname = %APPEND% x`                                   |
| Loon         | `.lpx`        | `#!name = ` `#!desc = ` `#!date = ` `#!tag = ` | 新语法：`[Rule]` `[Rewrite]` `[Script]` `[Mitm]`；插件规则只能用 `DIRECT` / `REJECT` 系列 / `PROXY`             |
| QuantumultX  | `.snippet`    | `#!name=` `#!desc=` `#!date=`                  | 重写资源**不能包含分流规则**，拦截用 `<正则> url reject`，并在 `hostname =` 中列出需 MITM 的域名                 |
| Stash        | `.stoverride` | YAML 顶层 `name` `desc` `date` `category`      | `rules:`（数组默认插入到主配置规则前面）、`http.url-rewrite` / `http.mitm` / `http.script` + `script-providers` |
| Egern        | `.yaml`       | YAML 顶层 `name` `description` `icon` `homepage` | `rules:`、`url_rewrites:`（拦截写 `location: 'http://reject-200/'`）、`scriptings:`、`mitm.hostnames`；类型名为小写加下划线 |

- 后缀依据：
  - Shadowrocket 官方未规定模块后缀，客户端按内容识别；用社区约定的 `.module` 与 Surge 的 `.sgmodule` 区分，不用 `.sgmodule`。
  - Loon 用新插件格式 `.lpx`，不再写旧格式 `.plugin`。
  - QuantumultX 用官方远程资源示例的 `.snippet`；`.conf` 在官方语境中指完整配置文件，不用于重写资源。
  - Stash 官方只支持 `.stoverride` 一种覆写格式。
  - Egern 官方模块为 YAML 文件，用 `.yaml`；虽兼容 Surge 模块，仍写原生格式。
  - 后缀与 `01_basic-files/gen/gen_module_readme.py` 中的 `KINDS` 保持一致；修改后缀时同步修改 `KINDS` 与 `gen_root_readme.py` 的目录结构文案，并重新生成 README。改名会让已发布的旧链接失效。
- Loon 插件用新语法：重写写成 `request if ${url} ~= /正则/i then reject(200)`，脚本写成 `response if ${url} ~= /正则/i then script("<链接>") with tag="...", requires_body=true, binary_body_mode=true`。不写旧语法，文件头也不加 `#!loon_version`。
- Egern 模块：更新时间与参考来源不是官方字段，写成注释行 `#!date:`、`#!reference:`；正则写在单引号中；IP 类规则逐条加 `no_resolve: true`；UDP 拦截写成 `and` 加 `protocol: udp`；脚本共用 `common-js/`，依赖 Egern 对 Surge 脚本（`$response` / `$done`）的兼容，不另写 `export default` 版本。
- 图标统一引用 `image/` 下的图片，App 图标优先用 `image/Qure/color/app/<应用>.png`（同一应用有多个样式时全部带编号，从 `_01` 开始，如 `Meitu_01.png`、`Meitu_02.png`）；没有合适的图标时再按 `image/README.md` 的约定补充，不在其它目录另存图标。Shadowrocket 写 `#!icon=<链接>`，Loon 写 `#!icon = <链接>`，Stash 写 YAML 键 `icon: <链接>`（与 `name` / `desc` / `category` 同属展示字段，不参与配置合并；`category` 与 Loon 的 `#!tag` 写成同一分类，如 `去广告`），QuantumultX 写 `#!icon=<链接>`；QuantumultX 本身不读取该字段，由 README 生成脚本填入使用说明的 `img-url`。
- 参考了他人的资源时，在文件头加自定义字段 `#!reference=<链接>` 注明来源（Loon 写 `#!reference = `）。Stash 写成注释行 `#!reference: <链接>`，不要写成 YAML 键，否则会被合并进用户配置。
- 只收录用于去广告、去追踪、调试等用途的内容，不做解锁会员、绕过付费之类的破解脚本。
- 拦截优先用域名规则（无需 MITM）；只有必须按路径区分时才用 URL 重写，且不要 MITM 被其它 App 共用的域名。
- 不要拦截 App 主域（如 `meitu.com`），以免账号、配置等正常功能失效。
- 条目上方用 `# 分组名：说明` 注释分组，README 的分类统计依赖这些注释。
- 文件按三部分依次编写，各部分之间空一行：
  1. 文件头声明：`name`、`desc`、`icon` 等（写法见上表）。
  2. 使用说明与注意事项的注释，如 QuantumultX 不能包含分流规则的说明、「不要加入 meitu.com 主域」、与同名规则同时引用是否冲突等。
  3. 功能部分，按「规则 → 重写（含脚本）→ MITM」的顺序：Shadowrocket 为 `[Rule]` `[URL Rewrite]` `[Script]` `[MITM]`；Loon 为 `[Rule]` `[Rewrite]` `[Script]` `[Mitm]`；QuantumultX 先写重写与脚本，`hostname =` 放在文件末尾，并参照社区写法在两部分上方分别加 `#[rewrite_local]`、`#[MITM]` 注释标记；Stash 为 `rules:`，再 `http:` 下依次写 `url-rewrite`、`script`、`mitm`，`script-providers` 放在最后；Egern 为 `rules:`，再依次写 `url_rewrites:`、`scriptings:`、`mitm:`。
- 规则、重写的每个分组之间空一行，分组注释写在该组第一行之上。

## 分流规则格式

| 客户端              | 文件                                            | 写法                                                                                                                                                                                                  |
| ------------------- | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shadowrocket / Loon | `<名>.list`                                     | `DOMAIN-SUFFIX,x` / `IP-CIDR,x,no-resolve`，不带策略名                                                                                                                                                |
| QuantumultX         | `<名>.list`                                     | `HOST` / `HOST-SUFFIX` / `HOST-KEYWORD,x,<规则名>`，每行必须带策略名（统一用规则名，使用时由 `force-policy` 覆盖）；IP 规则**不加** `no-resolve`（QuantumultX 语法不支持）                            |
| Stash               | `<名>_Domain.yaml/.list` + `<名>_IP.yaml/.list` | 拆成 `behavior: domain` 与 `behavior: ipcidr` 两个规则集，不用 `classical`；`.yaml` 为 `payload:` 列表，`.list` 为 text 格式（每行一条），两者内容相同。域名用 `+.x` 表示后缀匹配、无前缀表示精确匹配 |
| Egern               | `<名>.yaml`                                     | Egern 规则集：条目按类型分在 `domain_set` / `domain_suffix_set` / `domain_wildcard_set` / `domain_keyword_set` / `ip_cidr_set` / `ip_cidr6_set` / `asn_set` 中，值用单引号，不带策略；含 IP 类条目时顶部必须写 `no_resolve: true` |

- 格式依据（与各客户端官方或社区文档对照）：
  - Shadowrocket 无官方文档，按社区手册：`RULE-SET` 引用的规则集每行带规则类型（`DOMAIN-SET` 才只写域名），后缀不影响识别，按内容识别；IP 规则加 `no-resolve` 可避免为域名请求触发本地 DNS 解析。
  - Loon 与官方「订阅规则」示例 `ExampleRule.list` 一致：每行用 Loon 规则语法、不带策略（策略在引用时指定），纯 IP 规则加 `no-resolve`。
  - QuantumultX 官方 `[filter_remote]` 示例为 `filter.snippet`，每行必须带策略、引用时可用 `force-policy` 覆盖，官方示例的 IP 规则不写 `no-resolve`。官方示例是小写加空格（`host-suffix, x, proxy`），项目沿用社区常见的大写无空格写法，可正常使用。后缀保持 `.list`（QuantumultX 按所在段落识别资源，不看后缀），不改成 `.snippet`。
  - Stash 官方规则集支持 `behavior`：`domain` / `ipcidr` / `classical`，`format`：`yaml` / `text`（`domain` / `ipcidr` 另支持二进制 MRS）。按官方建议，条目多时用性能与内存更优的 `domain` / `ipcidr`，因此不用 `classical`，也暂不提供 MRS；`no-resolve` 写在用户配置引用规则集的 `RULE-SET` 行，不写进规则文件。
  - Egern 官方规则集支持以上全部类型，因此不像 Stash 那样拆成域名、IP 两个文件；`rule_set` 引用处没有 `no_resolve` 字段，只能在文件顶部声明，漏写会造成 DNS 泄露。
  - 修改规则文件后缀或文件名时，同步修改 `01_basic-files/gen/gen_readme.py` 中的文件名并重新生成 README。改名会让已发布的旧链接失效。

一个规则需要按域名、IP 拆成多个文件供按需引用时（如 `China` 的 `China_Domain` / `China_IPv4` / `China_IPv6`），五个客户端都用这些文件名（Stash 为 `.yaml` / `.list` 各一份，Egern 为 `.yaml`），并在 `meta_rules.json` 的 `files` 中按引用顺序登记文件名与规则名称（`[{name, tag}]`），README 会为每个文件各写一行引用；此时 Stash 不再使用 `<名>_Domain` / `<名>_IP` 命名。

Stash 的 `domain` / `ipcidr` 规则集无法表达 `DOMAIN-KEYWORD`、`IP-ASN` 等类型，这类规则只出现在其它四个客户端，并在 Stash README 中说明。

每个规则文件顶部有统计头，数字必须与实际条目一致：

```
# NAME: AI
# UPDATED: 2026-12-11
# BEHAVIOR: domain      ← 仅 Stash
# FORMAT: yaml          ← 仅 Stash
# DOMAIN-SUFFIX: 56     ← 每种类型一行（QuantumultX 用 HOST-* 名称）
# IP-CIDR: 4
# TOTAL: 60
```

规则正文用 `# 分组名` 注释分组（如「核心与生态」「监控与分析」「IP段」），README 的分类统计依赖这些分组注释。

整理规则时：
- 去掉被更上级 `DOMAIN-SUFFIX` 覆盖的子域名和精确域名。
- 同一规则在五个客户端中条目保持一致（Stash 仅缺少无法表达的类型）。
- 不收录覆盖整个云服务商的 `IP-ASN`（例如 AS20473 为 Vultr），避免误伤其它流量。

## README 生成

各规则目录下的 README.md 由脚本生成，不要手动编辑：

```bash
python3 01_basic-files/gen/gen_readme.py            # 生成所有规则
python3 01_basic-files/gen/gen_readme.py AI         # 只生成指定规则
```

- 规则统计、「规则信息」中的文件链接、`no-resolve` 相关说明从规则文件解析（README 不单独列「规则文件」一节）；最后更新时间取文件头的 `# UPDATED:`。
- 规则简介、分组说明、某客户端额外的注意事项写在 `01_basic-files/meta/meta_rules.json`（`description`、`groups`、`notes.<客户端>`）。
- 使用时有先后要求的规则（如 YouTube 在 Google 之前、GitHub 在 Microsoft 之前、AI 在 LAN、AdBlock、BlockHttpDNS 之后其它规则之前），把顺序要点写在 `meta_rules.json` 的 `order`（五个客户端共用），README 在「注意事项」最前面以红色警示块 `> [!CAUTION]` 醒目显示；详细原因仍写在 `notes` 中。新增规则时同步检查与其它规则的重叠，并补上双方的 `order`。
- 规则参考的上游地址写在 `meta_rules.json` 的 `sources`（`[{name, usage, urls, note?}]`），生成 README 的「数据来源」一节；表格列「来源」「地址」「备注」，`note` 写入「备注」列，只给仅作参考、未采集的来源填写（如「仅参考，未采集」「geosite 仅参考，未采集」「用于核对 IP 段，未采集」），正常采集的来源不写，`usage` 仅作维护备注，不写入 README。GitHub 上的来源一律写成 `https://raw.githubusercontent.com/<用户>/<仓库>/<分支>/<路径>` 源站地址，不用 jsDelivr 等 CDN 地址。同一仓库为同一应用提供多个客户端版本、内容相同时（如 blackmatrix7/ios_rule_script 的 Telegram、X、TikTok 等），只收录 Shadowrocket 版一个地址，不重复列出其它客户端；AI 这类按厂商拆成多个应用（OpenAI、Anthropic、Gemini 等）的，每个应用各收录一个地址。只列为参考、不参与合并的来源较多时（如 China），在 `sources_note` 中简要说明哪些来源参与合并、哪些只作参考，README 写在表格上方。「来源」名称自动链接到 GitHub 仓库主页（从 Raw 地址推出）；非 GitHub 来源如需链接，在该条来源中加 `link` 字段。用户要求更新某条规则时，先读该规则的 `sources`，逐个重新检索、合并去重，并按「整理规则」的要求核对后再改规则文件；新的参考来源也补进 `sources`。
- 使用说明中的示例统一用 GitHub Raw 源站地址，策略组写成规则名、QuantumultX 图标写成 `{ICON-URL}` 占位符，仅作格式示范。示例策略或规则名称不用规则名时，在 `meta_rules.json` 中写 `policy`（示例中的策略）与 `tag`（Loon、QuantumultX 的规则名称），README 改用这两个值；`policy` 为 `DIRECT` / `REJECT` 等内置策略时（如 LAN、China）视为固定策略，省略「策略组为示例名称」之类的说明，其它值（如 Global 的 `PROXY`）仍按示例策略组说明；示例写内置策略、实际会换成自定义策略组时（如 AdBlock 示例写 `REJECT`，之后换成「广告拦截」），加 `"policy_fixed": false` 按示例策略组说明；通用的「放在 `GEOIP,CN` 之前」位置说明不适用时（如广告规则应放在最前面），加 `"position_note": false` 并在 `notes` 中自行说明；拆成多个文件的规则，各文件的规则名称写在 `files[].tag`；有细分规则的上级规则（AI）用 `children` 指定细分规则在 README 中的排列顺序，细分规则在 `meta_rules.json` 中以 `AI/OpenAI` 为键；`companions` 列出建议配合本规则使用的其它规则，在使用说明末尾以提示列出，不写进引用示例，避免复制链接时重复引用（各 AI 厂商细分规则提示配合 `AI/Common`）。
- 规则链接共 6 条线路：GitHub Raw、jsDelivr CDN 为主用，直接展示；Fastly / GCore / Cloudflare（jsDelivr 其它节点）与 GHProxy 为备用，收在 `<details>` 折叠中。
- 仓库地址、镜像线路、各客户端的说明文案都在 `gen_readme.py` 顶部常量与 `section_*` 函数中修改。

## 模块 README 生成

各模块目录下的 README.md 同样由脚本生成，不要手动编辑：

```bash
python3 01_basic-files/gen/gen_module_readme.py                  # 生成所有模块
python3 01_basic-files/gen/gen_module_readme.py Meitu_AdBlock    # 只生成指定模块（也可写应用目录名，如 Meitu）
```

- 名称、简介、图标、更新时间、参考来源取自文件头（`#!name` / `#!desc` / `#!icon` / `#!date` / `#!reference`，Stash 为 `name` / `desc` / `icon` / `date`，Egern 为 `name` / `description` / `icon` 与注释行 `#!date:`）；图标若指向本仓库 `image/` 下的文件，信息表中改用相对路径显示；条目总数（文件表与根目录 README 中显示）、分类、MITM 域名从文件解析；模块 README 不列按类型的条目统计。
- 额外的注意事项写在 `01_basic-files/meta/meta_modules.json`（`notes.common` 对五个客户端都生效，`notes.<客户端>` 只对该客户端生效）。
- 链接线路与规则 README 共用 `gen_readme.py` 中的 `MIRRORS`。

## 根目录 README 生成

根目录的 README.md 汇总所有规则与模块，同样由脚本生成，不要手动编辑：

```bash
python3 01_basic-files/gen/gen_root_readme.py
```

规则、模块列表与各客户端条目数从目录和文件解析，单元格链接到对应 README；规则列表先按 `gen_readme.py` 中 `PINNED_RULES` 的顺序列出 LAN、AdBlock、BlockHttpDNS、China、Global，其余按名称字母顺序排列；仓库简介、目录结构、免责声明（`DISCLAIMER`）等固定文案在脚本中修改。新增、删除或修改规则与模块后都要重新运行。

文末「特别感谢」自动汇总：`meta_rules.json` 中各规则的 `sources`（数据服务、官方 IP 段这类不算参考项目的来源加 `"thanks": false` 排除）、模块文件头的 `#!reference`，以及脚本中 `ICON_THANKS` 登记的图标来源；新增图标集合时在 `ICON_THANKS` 补上其来源。

## 图标订阅生成

`image/README.md` 与各集合的 `image/<集合>/README.md` 为手写文档；各风格目录下的图标订阅 JSON 由脚本生成，不要手动编辑：

```bash
python3 01_basic-files/gen/gen_icon_json.py               # 生成所有集合的所有风格
python3 01_basic-files/gen/gen_icon_json.py Qure          # 只生成指定集合
python3 01_basic-files/gen/gen_icon_json.py Qure/color    # 只生成指定集合的某种风格
```

每种风格生成全集 `<集合>_<风格>_all.json` 与每个分类目录一份 `<集合>_<风格>_<分类>.json`，放在 `image/<集合>/<风格>/` 下（子目录并入所属分类，如 `region/map` 并入 region），格式与 Koolson/Qure、luestr/IconResource 的图标订阅相同。collection 集合不分风格，分类目录直接放在 `image/collection/` 下，图标统一为 256 × 256 的 PNG，订阅生成在集合目录下（`collection_all.json`、`collection_<分类>.json`）。Qure 集合以 color 为基准：四种风格的分类与文件名完全一致，切换风格时只需替换路径中的风格目录名。在 color 中新增图标时，其它三种风格同步补齐：上游有原图的用原图，没有的按统一规格转换（图形缩到 color 的约 0.677 倍并居中，用透明度表现明暗，白色细节镂空。dark 为 108 × 108、黑色 50% 不透明，iconSet 为 108 × 108、纯白，mini 为 144 × 144、`rgb(133,144,169)` 90% 不透明）。新增或删除图标后重新运行，并同步更新该集合 README 中的数量（新图标先缩放到该风格的统一尺寸，如 Qure 的 color 为 144 × 144）。`image/README.md`「集合一览」每个集合只列一行，写主仓库地址与风格，不列各风格目录和数量。

## 规则文件生成

LAN、AdBlock、BlockHttpDNS、China、Global、AI 细分规则、Apple、Baidu、BankCN、BiliBili、CryptoCurrency、DouYin、FinanceCN、GitHub、Google、IPGeo、Meta、Microsoft、PayPal、Porn、Talkatone、Tencent、TencentGlobal、TikTok、X、XiaoHongShu 与 YouTube 的规则文件由脚本生成（脚本都在 `01_basic-files/build-rules/` 下），不要手动编辑；修改条目或排除名单都改脚本，再重新生成（AI 细分规则改 AI 规则本身后重新拆分）：

| 规则 | 脚本 | 数据 |
| --- | --- | --- |
| LAN | `build_rules_lan.py` | 脚本内手工整理的 `GROUPS`，不下载来源 |
| AdBlock | `build_rules_adblock_exclude.py` | ACL4SSR、LM-Firefly，排除名单 `EXCLUDE_KEYWORD` / `EXCLUDE_SUFFIX` |
| BlockHttpDNS | `build_rules_blockhttpdns.py` | QuixoticHeart、MetaCubeX、VirgilClyne 全部合并，fmz200 的 Surge 模块只取 `[Rule]` 段的域名与 IP，your98k 的 Stash 覆写只取 `rules` 段（含关键词），`EXTRA_SUFFIX` 手工补充腾讯云域名，域名按 `GROUPS`（正则）按厂商分组，IP 统一放在「HTTPDNS 服务器 IP」；排除名单 `BROAD_NETS`（QuixoticHeart 放宽的腾讯云网段，改用 VirgilClyne 的精确地址）、`EXCLUDE_DOMAINS`（P2P 穿透服务、无法确认用途或只需按路径拦截的域名）、`EXCLUDE_NETS`（笔误或无法确认用途的 IP）；策略固定为 `REJECT`，放在 LAN、AdBlock 之后、AI 之前；同时生成五个客户端的 BlockHttpDNS 模块（规则段写入同样的条目，另加 `REWRITES` 中按路径拦截的接口与 `MITM`，其中「通用解析接口」正则参考可莉的 Loon 插件，不要用 `(?!...)` 断言），模块文件不要手动编辑 |
| China | `build_rules_china.py` | ACL4SSR、Loyalsoldier、blackmatrix7，另合并 MetaCubeX geoip 的 IP 段（MetaCubeX geosite 与 QuixoticHeart 的域名列表规模过大，只列为参考），排除名单 `SKIP_SUFFIX` / `SKIP_KEYWORD`，并自动排除已在 BankCN 中的域名（`EXCLUDE_LISTS`），更新 BankCN 后要重新生成 China |
| Global | `build_rules_global.py` | 只同步 blackmatrix7 |
| AI 细分规则 | `build_rules_ai_split.py` | 从手工维护的 AI 规则按分组拆分到 `AI/<厂商>/`（`VENDORS`），「通用依赖」分组拆到 `AI/Common/`，其余归入 `AI/Others/`；先核对五个客户端的 AI 文件一致 |
| Apple | `build_rules_apple.py` | MetaCubeX、QuixoticHeart、LM-Firefly、Loyalsoldier 全部合并，按 `GROUPS`（正则）分组，排除名单 `EXCLUDE_SUFFIX`（已归 Google 的 Crashlytics、不属于 Apple 的 DigiCert 与 Cloudflare 域名）；中文域名转成 Punycode，IP 段只保留 `APPLE_NETS` / `APPLE_NETS6`（RIPEstat 核对的 AS714 公告段）内的条目 |
| Baidu | `build_rules_baidu.py` | MetaCubeX、LM-Firefly、blackmatrix7 全部合并，按 `GROUPS`（正则）分组，排除名单 `EXCLUDE_SUFFIX`（已独立运营或出售的作业帮、太和音乐、悠洋游戏）；中文域名转成 Punycode |
| BankCN | `build_rules_bankcn.py` | 只同步 MetaCubeX（geosite category-bank-cn），全部收录，按 `GROUPS`（正则）分组，来源缺失的银行域名核实归属后补在 `EXTRA_SUFFIX`（注释中列有不要补充的域名） |
| BiliBili | `build_rules_bilibili.py` | MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 的大陆版、港澳台番剧与海外版规则全部合并，按 `GROUPS`（正则）分组，海外版域名（`INTL_SUFFIX` / `INTL_DOMAINS`）与海外 IP（`INTL_NETS`）单独分组；排除名单 `EXCLUDE_SUFFIX`（腾讯云共用 CDN、第三方站点）、`EXCLUDE_NETS`（公共 DNS 与阿里云 HTTPDNS） |
| CryptoCurrency | `build_rules_crypto.py` | MetaCubeX、QuixoticHeart、ACL4SSR、blackmatrix7、iab0x00 全部合并，按 `GROUPS`（正则）分组，排除名单 `EXCLUDE_SUFFIX`（非加密货币专用的通用服务） |
| DouYin | `build_rules_douyin.py` | MetaCubeX、QuixoticHeart、ACL4SSR、blackmatrix7 全部合并，LM-Firefly 只收录 `LM_SECTIONS` 中与抖音相关的分段（整份是字节跳动全部产品），其中「字节跳动」通用段按 `LM_BASE_ALLOW` / `LM_BASE_DENY` 过滤（不收火山引擎、飞书、Coze、测试环境），扩充前已收录的域名写在 `LM_BASE_KEEP`，按 `GROUPS`（正则）分组；排除名单 `EXCLUDE_SUFFIX`（混入的快手域名），并自动排除已在 TikTok、AI 规则中的域名，TikTok 或 AI 规则变动后重新生成 |
| FinanceCN | `build_rules_financecn.py` | 只同步 MetaCubeX（geosite category-finance@cn），全部收录，按 `GROUPS`（正则）分组，来源缺失的支付、证券域名核实归属后补在 `EXTRA_SUFFIX` |
| GitHub | `build_rules_github.py` | MetaCubeX、LM-Firefly、blackmatrix7 全部合并，按 `GROUPS`（正则）分组，排除名单 `EXCLUDE_SUFFIX`（已在 AI/Microsoft 中的 Copilot 域名）；`is_github()` 同时供 Microsoft 规则排除 GitHub 域名，修改时两个规则一起重新生成 |
| Google | `build_rules_google.py` | MetaCubeX、QuixoticHeart（只取域名，`DOMAIN_ONLY`）、LM-Firefly、ACL4SSR、Loyalsoldier、blackmatrix7 全部合并，按 `GROUPS` 分组；不含 YouTube 的域名与 IP 段（`YOUTUBE_DOMAINS` / `YOUTUBE_IPS`），单标签后缀只保留 Google 品牌顶级域 `BRAND_TLDS`，排除名单 `EXCLUDE_DOMAINS` |
| IPGeo | `build_rules_ipgeo.py` | 只同步 MetaCubeX（geosite category-ip-geo-detect），全部收录，按 `GROUPS`（正则）分组，不使用 .cn 的国内站点写在 `CN_SITES` |
| Meta | `build_rules_meta.py` | MetaCubeX、LM-Firefly、blackmatrix7 全部合并，按 `GROUPS` 分组，排除名单 `EXCLUDE_SUFFIX`，补充名单 `EXTRA_SUFFIX`；IP 段只保留 `META_NETS`（RIPEstat 核对的 AS32934 公告段）内的条目 |
| Microsoft | `build_rules_microsoft.py` | MetaCubeX、QuixoticHeart、LM-Firefly、blackmatrix7 全部合并，按 `GROUPS`（正则）分组；单标签后缀只保留 Microsoft 品牌顶级域 `BRAND_TLDS`，排除名单 `EXCLUDE_SUFFIX`（Akamai 共用域名与不属于 Microsoft 的第三方服务）、`EXCLUDE_DOMAINS`（已在 AI/Microsoft 中的 Copilot 域名）；GitHub 与 npm 按 `build_rules_github.is_github()` 排除，由 GitHub 规则提供 |
| PayPal | `build_rules_paypal.py` | MetaCubeX、QuixoticHeart、LM-Firefly、blackmatrix7 全部合并，按 `GROUPS`（正则）分组，中文域名转成 Punycode |
| Porn | `build_rules_porn.py` | MetaCubeX、ACL4SSR、LM-Firefly 全部合并，按 `GROUPS`（正则）分组，排除名单 `EXCLUDE_SUFFIX`（混入的博彩网站） |
| Talkatone | `build_rules_talkatone.py` | MetaCubeX、QuixoticHeart、iab0x00 全部合并，按 `GROUPS` 分组，排除名单 `EXCLUDE_SUFFIX`（已在 AI 规则中的 Cohere、已在 Google 规则中的 Crashlytics、Tenor）；IP 段为托管商的 /24 段，不收录整个 ASN |
| Tencent、TencentGlobal | `build_rules_tencent.py` | MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 全部合并，海外服务（`GLOBAL_SUFFIX` / `GLOBAL_PATTERN`、海外子域名 `GLOBAL_EXTRA`、海外 IP `GLOBAL_NETS`）拆到 TencentGlobal，其余按 `GROUPS`（正则）分组留在 Tencent；排除名单 `EXCLUDE_SUFFIX`（不属于腾讯的喜马拉雅、NBA 官网，误写的泰国二级域 in.th）；中文域名转成 Punycode，IP 段只保留 `TENCENT_NETS`（RIPEstat 核对的 AS132203 公告段）内的条目 |
| TikTok | `build_rules_tiktok.py` | MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 全部合并，按 `GROUPS` 分组，排除名单 `EXCLUDE_SUFFIX`（与 China、AI 重叠的字节跳动域名） |
| X | `build_rules_x.py` | MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 全部合并，按 `GROUPS` 分组，排除名单 `EXCLUDE_SUFFIX` |
| XiaoHongShu | `build_rules_xiaohongshu.py` | MetaCubeX、blackmatrix7 全部合并，按 `GROUPS`（域名集合）分组，排除名单 `EXCLUDE_SUFFIX`（目前为空） |
| YouTube | `build_rules_youtube.py` | MetaCubeX、QuixoticHeart、LM-Firefly、ACL4SSR、blackmatrix7 全部合并，按 `GROUPS` 分组；与 Google 其它服务共用的 `SHARED_SUFFIX` 留在 Google 规则，补充名单 `EXTRA_SUFFIX` |

```bash
python3 01_basic-files/build-rules/build_rules_china.py                       # 在线下载来源并生成，UPDATED 取今天
python3 01_basic-files/build-rules/build_rules_china.py --updated 2026-12-16  # 指定 UPDATED
python3 01_basic-files/build-rules/build_rules_china.py --src <目录>           # 用已下载的来源文件（文件名同脚本 SOURCES 的键）
```

- Egern 规则集由 `write_list` 一并输出。手工维护的 AI、Telegram 改完 Shadowrocket 版后，运行 `build_rules_egern.py AI Telegram` 转换出 Egern 版（AI 要在 `build_rules_ai_split.py` 之前运行）；不带参数时重新转换全部规则，不下载来源。
- 这些脚本共用 `build_rules_common.py`（读取来源、去掉被上级后缀覆盖的域名、按各客户端格式输出、写统计头）；改输出格式时只改这个文件。
- 脚本中的 `SOURCES` 与 `meta_rules.json` 的 `sources` 保持一致；只列为参考、不参与合并的来源只写在 `meta_rules.json`。
- 发现新的误拦或不该收录的条目时，补进对应脚本的排除名单并写明原因。
- 生成后运行 `gen_readme.py <规则名>` 与 `gen_root_readme.py`。

## 新增规则流程

1. 按上面的格式为五个客户端分别生成规则文件，放到 `<客户端>/rules/<规则名>/`，并写好统计头。从上游同步的规则，参照 `01_basic-files/build-rules/` 下的 `build_rules_<规则>.py` 写一个生成脚本（文件名用小写规则名，复用 `build_rules_common.py`），并补进上面「规则文件生成」的表格。
2. 在 `01_basic-files/meta/meta_rules.json` 中补充该规则的 `description`、`groups` 与 `sources`（参考的上游规则、官方 IP 段等地址）。
3. 运行 `python3 01_basic-files/gen/gen_readme.py <规则名>`，检查输出中的条目数与文件头一致。
4. 运行 `python3 01_basic-files/gen/gen_root_readme.py` 更新根目录 README。

## 新增模块流程

1. 按「模块 / 插件 / 重写 / 覆写」中的写法为五个客户端分别编写文件，放到各自的 `<应用>/` 目录下；用到的 JS 放在 `common-js/<应用>/`，图标引用 `image/Qure/color/app/` 下的同名图片。
2. 需要额外注意事项时，在 `01_basic-files/meta/meta_modules.json` 中补充。
3. 运行 `python3 01_basic-files/gen/gen_module_readme.py <模块名>` 与 `python3 01_basic-files/gen/gen_root_readme.py`。
