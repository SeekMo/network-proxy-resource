# Tencent

> 腾讯中国大陆服务的分流规则，覆盖微信、QQ、腾讯云、腾讯会议、腾讯视频、腾讯游戏、腾讯音乐（QQ 音乐、酷狗、酷我）、阅文、搜狗、斗鱼与虎牙，以及支付、广告与腾讯 AS132203 在大陆的 IP 段。由 MetaCubeX、ACL4SSR、LM-Firefly、blackmatrix7 的规则合并去重，微信海外版、WeTV、腾讯云国际等海外服务拆到 TencentGlobal 规则。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | Tencent |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [Tencent_Domain.yaml](./Tencent_Domain.yaml)<br>[Tencent_IP.yaml](./Tencent_IP.yaml)<br>[Tencent_Domain.list](./Tencent_Domain.list)<br>[Tencent_IP.list](./Tencent_IP.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN-SUFFIX | 2522 |
| IP-CIDR | 1 |
| TOTAL | 2523 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 广告与统计 | 11 | 广点通、腾讯广告与统计域名 |
| 支付 | 9 | 财付通、微信支付、米大师（Midas）等国内支付服务 |
| 微信 | 38 | 微信、企业微信、小程序与公众号图文域名（微信海外版见 TencentGlobal） |
| 腾讯会议 | 11 | 腾讯会议（VooV Meeting） |
| 腾讯音乐 | 31 | QQ 音乐、酷狗、酷我、全民 K 歌、懒人听书等 |
| 阅文与网文 | 47 | 阅文集团旗下起点、红袖添香、潇湘书院、QQ 阅读等 |
| 腾讯视频 | 9 | 腾讯视频（海外版 WeTV 见 TencentGlobal） |
| 游戏 | 123 | 腾讯游戏、WeGame、天美、光子、Supercell 中国等 |
| 斗鱼与虎牙 | 11 | 腾讯控股的直播平台斗鱼、虎牙 |
| 搜狗 | 22 | 搜狗搜索、输入法与地图 |
| 腾讯云 | 1195 | 腾讯云、COS、DNSPod、EdgeOne、云直播与 CDN 调度域名 |
| 企业服务 | 27 | 腾讯企业邮、Foxmail、RTX、TAPD、iWiki 等办公与研发服务 |
| 短链与下载 | 57 | 腾讯短链与下载分发域名 |
| QQ | 68 | QQ、QQ 空间、QQ 邮箱与图片资源 |
| 核心与官网 | 174 | tencent.com 与腾讯品牌、腾讯云产品命名的域名 |
| 腾讯其它 | 689 | Discuz!、信息无障碍联盟、各类腾讯产品与品牌保护域名 |
| IP段 | 1 | 腾讯 AS132203 在中国大陆的 IPv4 段 |

## Stash

### 文件区别

- `Tencent_Domain.yaml` / `Tencent_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `Tencent_IP.yaml` / `Tencent_IP.list`：`behavior: ipcidr`，仅包含 IP 段，`no-resolve` 需要写在 `RULE-SET` 那一行。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  tencent-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_Domain.yaml
    path: ./rules/Tencent_Domain.yaml
    interval: 86400

  tencent-ip:
    type: http
    behavior: ipcidr
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_IP.yaml
    path: ./rules/Tencent_IP.yaml
    interval: 86400

rules:
  - RULE-SET, tencent-domain, Tencent
  - RULE-SET, tencent-ip, Tencent, no-resolve
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  tencent-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_Domain.list
    path: ./rules/Tencent_Domain.list
    interval: 86400

  tencent-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_IP.list
    path: ./rules/Tencent_IP.list
    interval: 86400

rules:
  - RULE-SET, tencent-domain, Tencent
  - RULE-SET, tencent-ip, Tencent, no-resolve
```

</details>

参数说明：

| 参数 | 说明 |
| --- | --- |
| `type` | 规则集来源，远程文件为 `http` |
| `behavior` | 规则集类型，必须与文件内容一致：域名文件为 `domain`，IP 文件为 `ipcidr` |
| `format` | 文件格式：`.yaml` 文件（首行 `payload:`）填 `yaml`，`.list` 文件（每行一条）填 `text` |
| `url` | 规则文件链接，可替换为下方「规则链接」中的其它地址 |
| `path` | 规则集在本地的缓存路径，每个规则集需唯一 |
| `interval` | 自动更新间隔，单位秒，`86400` 为 1 天 |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [LAN](../LAN/README.md)、[AdBlock](../AdBlock/README.md)、[BlockHttpDNS](../BlockHttpDNS/README.md) 规则放在本规则之前。
> - [TencentGlobal](../TencentGlobal/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md) 规则之前。

- 域名与 IP 两个规则集需要**配合使用**，`behavior` 必须与文件类型一致，不能写成 `classical`。
- `tencent-domain` 建议放在 `tencent-ip` 之前，大部分请求在域名阶段即可命中，不会触发 DNS 解析。
- 策略组 `Tencent` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 本规则只收录腾讯的中国大陆服务，可走直连。微信海外版、跨境支付、WeTV、JOOX、WebNovel、海外游戏发行、腾讯云国际与海外区域 COS 等海外服务，以及新加坡、香港的 IP 拆到 [TencentGlobal](../TencentGlobal/README.md)。
- TencentGlobal 中的 `wetv.qq.com`、`ap-hongkong.myqcloud.com` 等子域名位于本规则的 `qq.com`、`myqcloud.com` 之下，TencentGlobal 需要放在本规则之前，否则这些海外请求会先匹配本规则。
- 本规则与 [China](../China/README.md) 有大量重叠（约 1000 条，如 `qq.com`、`weixin.qq.com`、`myqcloud.com`），IP 段也在 China 的 IPv4 段内。希望腾讯服务走单独策略时，本规则需要放在 China 规则之前。
- [Global](../Global/README.md) 中还有 `roco.qq.com`、`roblox.qq.com`、`gouhuo.qq.com`、`shortconn.im.qcloud.com` 四条腾讯子域名，它们是国内游戏或无法确认面向海外的服务，未拆到 TencentGlobal。本规则放在 Global 之前时，这几条会按本规则的策略处理。
- [AdBlock](../AdBlock/README.md) 中有 300 多条本规则域名下的广告与统计子域名（如 `ad.qq.com`、`adsmind.tc.qq.com`、`ads.service.kugou.com`），另有 `gdtimg.com`、`tencentads.com` 等广告主域，AdBlock 放在本规则之前时这部分请求会被拦截。
- [LAN](../LAN/README.md) 中的 `localhost.ptlogin2.qq.com` 等本地回环域名需要先由 LAN 规则匹配，LAN 应放在最前面。
- 来源中的 `ximalaya.com`（喜马拉雅为独立公司）、`nba.com`（NBA 全球官网，腾讯只运营中国区业务）与 `in.th`（泰国二级域，会匹配所有 `.in.th` 网站）不收录。
- IP 段只收录落在腾讯 AS132203 公告段内的条目（RIPEstat 核对）。来源中的中国电信地址无法核实归属，`103.7.28.0/22` 虽注册给腾讯，但 2017 年后已不再公告，均不收录。
- 来源中没有关键词，Stash 版本拆成 `Tencent_Domain` 与 `Tencent_IP` 两个规则集，条目与其它客户端一致。

## 规则链接

> [!TIP]
> 各线路内容相同，**GitHub Raw** 与 **jsDelivr CDN** 为主用地址，任选其一即可。无法访问时，展开「备用线路」切换。Fastly / GCore / Cloudflare 为 jsDelivr 的其它 CDN 节点，jsDelivr 整体不可用时可使用 GHProxy。CDN 有缓存，规则更新后可能需要一段时间才会同步。

| 线路 | 用途 | 说明 |
| --- | --- | --- |
| GitHub Raw | 主用 | GitHub 源站，更新最及时 |
| jsDelivr CDN | 主用 | jsDelivr 默认节点 |
| Fastly | 备用 | jsDelivr 的 Fastly 节点 |
| GCore | 备用 | jsDelivr 的 G-Core 节点 |
| Cloudflare | 备用 | jsDelivr 的 Cloudflare 节点 |
| GHProxy | 备用 | 第三方 GitHub 代理，稳定性无保证 |

### 📄 Tencent_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_Domain.yaml
```

</details>

### 📄 Tencent_IP.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_IP.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_IP.yaml
```

</details>

### 📄 Tencent_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_Domain.list
```

</details>

### 📄 Tencent_IP.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_IP.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/Tencent/Tencent_IP.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/Tencent/Tencent_IP.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/tencent.list> |  |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | <https://raw.githubusercontent.com/ACL4SSR/ACL4SSR/master/Clash/Ruleset/Tencent.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/Domestic-Services/Tencent.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Tencent/Tencent.list><br><https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/Tencent/Tencent_Domain.list> |  |
