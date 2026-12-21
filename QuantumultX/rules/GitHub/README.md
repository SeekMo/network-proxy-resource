# GitHub

> GitHub 的分流规则，覆盖 github.com 主站与 Codespaces、GitHub Pages、用户内容与静态资源、容器镜像 ghcr.io、npm，以及 GitHub 托管在 AWS、阿里云、Fastly、Azure 上的附件与 Actions 结果存储等域名。由 MetaCubeX、LM-Firefly、blackmatrix7 的规则合并去重，从 Microsoft 规则中拆出，两者不再重复。

## 规则信息

| 项目 | 内容 |
| --- | --- |
| 名称 | GitHub |
| 最后更新时间 | `2026-12-20` |
| 规则文件 | [GitHub.list](./GitHub.list) |

## 规则统计

| 类型 | 数量(条) |
| --- | --- |
| HOST | 26 |
| HOST-SUFFIX | 35 |
| HOST-KEYWORD | 1 |
| TOTAL | 62 |

### 分类统计

| 分类 | 数量(条) | 说明 |
| --- | --- | --- |
| 第三方托管 | 31 | GitHub 在 AWS S3、阿里云 OSS、Fastly、Azure Blob 上的附件、头像、发布文件与 Actions 结果存储，以及第三方加速 rawgit |
| 主站与服务 | 11 | github.com、github.dev（Codespaces）、ghe.com（企业版）、短链 git.io / gh.io、状态页与支持站等 |
| 静态资源与用户内容 | 4 | githubassets.com、githubusercontent.com（Raw 文件、头像）、GitHub Pages github.io、容器镜像 ghcr.io |
| npm | 3 | npm 包仓库与社区 |
| 品牌、活动与其它 | 12 | GitHub 博客、招聘、Universe 大会、商店、Dependabot、Atom 等 |
| 关键词 | 1 | 域名中包含 github 的请求 |

## QuantumultX

### 使用说明

在配置文件的 `[filter_remote]` 段中引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/GitHub/GitHub.list, tag = GitHub, img-url = {ICON-URL}, force-policy = GitHub, update-interval = 604800, opt-parser = false, enabled = true
```

参数说明：

| 参数 | 说明 |
| --- | --- |
| `tag` | 规则名称，按实际配置填写 |
| `img-url` | 规则图标链接，`{ICON-URL}` 为占位符，按实际配置替换 |
| `force-policy` | 强制使用的策略组，会替换规则文件内每行指定的策略，按实际配置替换 |
| `update-interval` | 自动更新间隔，单位秒，固定为 `604800`（7 天） |
| `opt-parser` | 是否通过资源解析器处理。本规则已是 QuantumultX 原生格式，固定为 `false` |
| `enabled` | 是否启用，固定为 `true` |

### 注意事项

> [!CAUTION]
> **规则顺序**
>
> - [AI](../AI/README.md) 规则放在本规则之前。
> - 本规则放在 [Microsoft](../Microsoft/README.md) 规则之前。

- QuantumultX 远程分流规则要求每行带策略名，本文件统一使用 `GitHub`，引用时请务必通过 `force-policy` 指定实际策略组。
- 本规则的 `githubusercontent.com`、`githubnext.com` 与关键词 `github` 同时覆盖了 [AI/Microsoft](../AI/Microsoft/README.md) 中的 GitHub Copilot 域名（如 `copilot-proxy.githubusercontent.com`）。只在 AI/Microsoft 中出现的 `githubcopilot.com` 等 Copilot 域名本规则不再重复收录。希望 Copilot 走 AI 线路时，把 AI 规则放在本规则之前。
- GitHub 属于 Microsoft，本规则从 [Microsoft](../Microsoft/README.md) 规则中拆出，两者不再重复。但 GitHub Actions 的结果存储 `productionresultssa*.blob.core.windows.net` 也会被 Microsoft 规则的 `windows.net` 匹配，同时使用两个规则时，本规则应放在 Microsoft 规则之前。
- 本规则包含 GitHub 存放在 AWS S3、阿里云 OSS、Fastly 上的附件、头像与发布文件域名，以及已停止服务的第三方加速 `rawgit.com`、`rawgithub.com`。
- 关键词 `github` 会匹配所有域名中包含 github 的请求，范围比域名列表更大，也可能带上个别名称恰好含 github 的其它网站。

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

### 📄 GitHub.list

**GitHub Raw**

```
https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/GitHub/GitHub.list
```

**jsDelivr CDN**

```
https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/GitHub/GitHub.list
```

<details>
<summary>备用线路（Fastly / GCore / Cloudflare / GHProxy）</summary>

**Fastly**

```
https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/GitHub/GitHub.list
```

**GCore**

```
https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/GitHub/GitHub.list
```

**Cloudflare**

```
https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/QuantumultX/rules/GitHub/GitHub.list
```

**GHProxy**

```
https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/QuantumultX/rules/GitHub/GitHub.list
```

</details>

## 数据来源

更新本规则时，按下表重新检索各来源，合并去重后再核对 IP 段归属。

| 来源 | 地址 | 备注 |
| --- | --- | --- |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | <https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/github.list> |  |
| [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) | <https://raw.githubusercontent.com/LM-Firefly/Rules/master/PROXY/Github.list> |  |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | <https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Shadowrocket/GitHub/GitHub.list> |  |
