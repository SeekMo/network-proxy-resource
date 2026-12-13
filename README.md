# network-proxy-resource

> 网络代理客户端的资源仓库，为 Shadowrocket、QuantumultX、Loon、Stash 提供分流规则，以及模块、插件、重写、覆写等资源。所有资源均为各客户端的原生格式，可直接远程引用。

## 支持的客户端

| 客户端 | 分流规则 | 模块类资源 |
| --- | --- | --- |
| Shadowrocket | `Shadowrocket/Rules/` | 模块：`Shadowrocket/Module/`（`.module`） |
| QuantumultX | `QuantumultX/Rules/` | 重写：`QuantumultX/Rewrite/`（`.snippet`） |
| Loon | `Loon/Rules/` | 插件：`Loon/Plugin/`（`.lpx`） |
| Stash | `Stash/Rules/` | 覆写：`Stash/Override/`（`.stoverride`） |

## 分流规则

点击条目数可查看该客户端的规则说明、使用方法与引用链接。

| 名称 | Shadowrocket | QuantumultX | Loon | Stash |
| --- | --- | --- | --- | --- |
| AI | [295 条](./Shadowrocket/Rules/AI/README.md) | [295 条](./QuantumultX/Rules/AI/README.md) | [295 条](./Loon/Rules/AI/README.md) | [289 条](./Stash/Rules/AI/README.md) |
| Telegram | [48 条](./Shadowrocket/Rules/Telegram/README.md) | [48 条](./QuantumultX/Rules/Telegram/README.md) | [48 条](./Loon/Rules/Telegram/README.md) | [42 条](./Stash/Rules/Telegram/README.md) |

## 模块 / 插件 / 重写 / 覆写

点击条目数可查看该客户端的说明与引用链接。QuantumultX、Stash 可点击「一键安装」直接添加；Shadowrocket、Loon 的一键安装地址为自定义协议，GitHub 上无法点击，请进入「安装说明」复制后在 Safari 中打开。

| 图标 | 名称 | 说明 | Shadowrocket | QuantumultX | Loon | Stash |
| :---: | --- | --- | --- | --- | --- | --- |
| <img src="./Icon/MeiTu/meitu_01.png" alt="美图秀秀去广告" width="32" height="32"> | MeiTu_AdBlock | 美图秀秀去广告 | [8 条](./Shadowrocket/Module/MeiTu/README.md)<br>[安装说明](./Shadowrocket/Module/MeiTu/README.md#使用说明) | [8 条](./QuantumultX/Rewrite/MeiTu/README.md)（需 MITM）<br>[一键安装](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2FRewrite%2FMeiTu%2FMeiTu_AdBlock.snippet%2C%20tag%3D%E7%BE%8E%E5%9B%BE%E7%A7%80%E7%A7%80%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FIcon%2FMeiTu%2Fmeitu_01.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D) | [8 条](./Loon/Plugin/MeiTu/README.md)<br>[安装说明](./Loon/Plugin/MeiTu/README.md#使用说明) | [8 条](./Stash/Override/MeiTu/README.md)<br>[一键安装](https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/Override/MeiTu/MeiTu_AdBlock.stoverride) |
| <img src="./Icon/YouTube/youtube_01.png" alt="YouTube去广告" width="32" height="32"> | YouTube_AdBlock | YouTube去广告 | [7 条](./Shadowrocket/Module/YouTube/README.md)（需 MITM）<br>[安装说明](./Shadowrocket/Module/YouTube/README.md#使用说明) | [5 条](./QuantumultX/Rewrite/YouTube/README.md)（需 MITM）<br>[一键安装](https://quantumult.app/x/open-app/add-resource?remote-resource=%7B%22rewrite_remote%22%3A%20%5B%22https%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FQuantumultX%2FRewrite%2FYouTube%2FYouTube_AdBlock.snippet%2C%20tag%3DYouTube%E5%8E%BB%E5%B9%BF%E5%91%8A%2C%20img-url%3Dhttps%3A%2F%2Fraw.githubusercontent.com%2FSeekMo%2Fnetwork-proxy-resource%2Fmain%2FIcon%2FYouTube%2Fyoutube_01.png%2C%20update-interval%3D604800%2C%20opt-parser%3Dfalse%2C%20enabled%3Dtrue%22%5D%7D) | [7 条](./Loon/Plugin/YouTube/README.md)（需 MITM）<br>[安装说明](./Loon/Plugin/YouTube/README.md#使用说明) | [7 条](./Stash/Override/YouTube/README.md)（需 MITM）<br>[一键安装](https://link.stash.ws/install-override/raw.githubusercontent.com/SeekMo/network-proxy-resource/main/Stash/Override/YouTube/YouTube_AdBlock.stoverride) |

## 引用方式

所有资源都可以通过以下地址远程引用，`<路径>` 为文件在仓库中的路径。各资源 README 中列出了完整链接与备用线路。

| 线路 | 用途 | 地址格式 |
| --- | --- | --- |
| GitHub Raw | 主用 | `https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/<路径>` |
| jsDelivr CDN | 主用 | `https://cdn.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| Fastly | 备用 | `https://fastly.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| GCore | 备用 | `https://gcore.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| Cloudflare | 备用 | `https://testingcf.jsdelivr.net/gh/SeekMo/network-proxy-resource@main/<路径>` |
| GHProxy | 备用 | `https://gh-proxy.com/https://raw.githubusercontent.com/SeekMo/network-proxy-resource/main/<路径>` |

## 目录结构

```
<客户端>/Rules/<规则名>/         分流规则文件 + README.md
Shadowrocket/Module/<应用>/      Shadowrocket 模块 <模块名>.module
QuantumultX/Rewrite/<应用>/      QuantumultX 重写 <模块名>.snippet
Loon/Plugin/<应用>/              Loon 插件 <模块名>.lpx
Stash/Override/<应用>/           Stash 覆写 <模块名>.stoverride
CommonJS/<应用>/                 模块、插件、重写、覆写共用的 JS 脚本
Icon/<应用>/                     模块、插件、重写、覆写中引用的图标
01_scripts/                      README 生成脚本
```

## 说明

- 同一规则或模块在四个客户端中使用相同的名称，条目保持一致；Stash 的 `domain` / `ipcidr` 规则集无法表达 `DOMAIN-KEYWORD` 等类型，这类条目只出现在其它三个客户端。
- 本仓库只收录分流规则以及去广告、去追踪等用途的资源，不提供解锁会员、绕过付费等破解内容。
- 问题反馈与建议请提交 [Issue](https://github.com/SeekMo/network-proxy-resource/issues)。
