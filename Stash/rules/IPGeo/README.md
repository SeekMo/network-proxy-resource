# IPGeo

> IP 归属地检测的分流规则，覆盖查询出口 IP 与归属地的网站和接口、IPv6 连通性测试、DNS 泄漏与浏览器指纹检测，以及国内的 IP 查询站点。用于让各类 IP 检测统一走指定策略，避免检测请求分散到不同出口。由 MetaCubeX 的规则同步。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | IPGeo |
| 最后更新时间 | `2026-12-22` |
| 规则文件 | [IPGeo_Domain.yaml](./IPGeo_Domain.yaml)<br>[IPGeo_Domain.list](./IPGeo_Domain.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| DOMAIN | 122 |
| DOMAIN-SUFFIX | 1583 |
| TOTAL | 1705 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| IP 查询与归属地 | 1579 | 查询出口 IP、归属地与 IP 信誉的网站和接口，如 ipinfo.io、ip-api.com、ipify.org、ip.sb、whoer.net |
| 国内查询站点 | 55 | 国内的 IP 查询站点与接口，如 ip138.com、ipip.net、ip.cn、cip.cc |
| IPv6 连通性测试 | 33 | test-ipv6.com 及其各地镜像等 IPv6 测试站点 |
| DNS 泄漏与浏览器指纹 | 24 | 检测 DNS 泄漏、WebRTC 泄漏与浏览器指纹的网站，如 dnsleaktest.com、ipleak.net、browserleaks.com |
| IP 记录短链 | 14 | 记录访问者 IP 的短链与追踪服务，如 iplogger.org、grabify.link |

## Stash

### 文件区别

- `IPGeo_Domain.yaml` / `IPGeo_Domain.list`：`behavior: domain`，仅包含域名，`+.` 前缀匹配域名本身及其所有子域名（等同 `DOMAIN-SUFFIX`），无前缀为精确匹配（等同 `DOMAIN`）。
- `.yaml` 与 `.list` 内容完全相同，仅格式不同：`.yaml` 为 YAML 格式（`payload:` 列表），`.list` 为纯文本格式（每行一条），任选其一即可。
- 相比 `classical`，`domain` / `ipcidr` 类型使用域名树、前缀树匹配，性能更好、内存占用更低。

### 使用说明

在配置文件中通过 `rule-providers` 引用，并在 `rules` 中使用 `RULE-SET`。YAML 与 TEXT 两种格式任选其一，`format` 与 `path` 的扩展名需与所选文件一致。

**YAML 格式**

```yaml
rule-providers:
  ipgeo-domain:
    type: http
    behavior: domain
    format: yaml
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/IPGeo/IPGeo_Domain.yaml
    path: ./rules/IPGeo_Domain.yaml
    interval: 86400

rules:
  - RULE-SET, ipgeo-domain, IPGeo
```

<details>
<summary><b>TEXT 格式</b>（点击展开）</summary>

```yaml
rule-providers:
  ipgeo-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/IPGeo/IPGeo_Domain.list
    path: ./rules/IPGeo_Domain.list
    interval: 86400

rules:
  - RULE-SET, ipgeo-domain, IPGeo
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
> - [AdBlock](../AdBlock/README.md)、[Talkatone](../Talkatone/README.md) 规则放在本规则之前。
> - 本规则放在 [China](../China/README.md)、[Global](../Global/README.md) 规则之前。

- `behavior` 必须与文件类型一致，不能写成 `classical`。
- 策略组 `IPGeo` 为示例名称，按实际配置替换为你自己的策略组。`RULE-SET` 应放在 `GEOIP,CN` 等国内直连规则之前。
- 检测网站看到的是本规则所用策略的出口 IP，只代表这一个策略。其它规则使用不同节点时，出口 IP 可能与检测结果不同。想核对某个策略的出口，可把本规则临时切换到该策略。
- 不少 App 与网站也会调用 `ipinfo.io`、`ip-api.com`、`ipify.org` 等接口判断所在地区。本规则走直连时，这些请求会暴露真实 IP。希望避免暴露时，把本规则指向代理策略，并尽量与主要使用的服务选同一节点。
- 本规则按域名匹配，无法覆盖服务自身的地区判断，也不包含 `cloudflare.com/cdn-cgi/trace` 这类挂在普通网站路径下的检测接口，它们走所属网站的策略。
- 「国内查询站点」中的 `ip138.com`、`ipip.net`、`ip.cn` 等同样走本规则的策略。想用它们查看直连出口时，可在本规则之前为需要的站点单独加直连规则。
- 本规则与 [China](../China/README.md) 重叠 43 条（`ip138.com`、`ipip.net`、`ip.cn` 等），与 [Global](../Global/README.md) 重叠 50 条（`ipinfo.io`、`ip.sb`、`ipify.org` 等）。放在它们后面时，这部分检测会走直连或其它策略，结果不一致。
- [Talkatone](../Talkatone/README.md) 中也有 `ip-api.com`，用于让 Talkatone 的地区检测与自身请求走同一节点。使用 Talkatone 规则时，把它放在本规则之前，此时所有对 `ip-api.com` 的请求都走 Talkatone 的策略。
- [AdBlock](../AdBlock/README.md) 覆盖了 `checkip.amazonaws.com`、`country.jimdo.com`、`ip.taobao.com`，AdBlock 放在本规则之前时，这 3 个接口会被拦截。
- 来源中有些条目是整站收录，如 `httpbin.org`（HTTP 调试）、`maxmind.com`（GeoIP 数据库下载）、`hackertarget.com`、`vpnmentor.com`，访问这些网站的其它内容也走本规则的策略。
- 来源中没有 IP 段与关键词，Stash 版本只有 `IPGeo_Domain` 一个规则集，条目与其它客户端一致。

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

### 📄 IPGeo_Domain.yaml

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/IPGeo/IPGeo_Domain.yaml
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.yaml
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.yaml
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.yaml
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.yaml
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/IPGeo/IPGeo_Domain.yaml
```

</details>

### 📄 IPGeo_Domain.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/IPGeo/IPGeo_Domain.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/Stash/rules/IPGeo/IPGeo_Domain.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/rules/IPGeo/IPGeo_Domain.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/category-ip-geo-detect.list> |  |
