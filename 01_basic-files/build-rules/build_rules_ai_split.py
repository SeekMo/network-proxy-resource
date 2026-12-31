#!/usr/bin/env python3
"""把 AI 规则按厂商分组拆分成细分规则：<客户端>/rules/AI/<厂商>/。

AI 规则（<客户端>/rules/AI/AI.list 等）是手工维护的原稿，作为所有 AI 规则的集合保留；本脚本只读不改。
以 Shadowrocket/rules/AI/AI.list 为准读取各分组，先核对其它五个客户端的 AI 规则文件与它一致，
再按 VENDORS 把分组写到对应目录（「通用依赖」写到 Common），其余分组归入 Others。

输出（<厂商> 为 VENDORS 的目录名或 Others）：
  Shadowrocket / Loon / QuantumultX : <客户端>/rules/AI/<厂商>/<厂商>.list
  Egern                             : Egern/rules/AI/<厂商>/<厂商>.yaml
  Stash                             : Stash/rules/AI/<厂商>/<厂商>_Domain.yaml / .list、<厂商>_IP.yaml / .list
                                      （Stash 不支持通配与关键词，只收录精确域名、后缀与 IP 段；没有 IP 段时不生成 _IP 文件）
文件头的 UPDATED 沿用 AI.list。

用法：
  python3 01_basic-files/build-rules/build_rules_ai_split.py
修改 AI.list 后重新运行，再运行 gen_readme.py 与 gen_root_readme.py 更新 README。
"""
import os
import re
import sys

from build_rules_common import QX, ROOT, SR, STASH_TYPES, egern_lines, only, write_list, write_stash

PARENT = "AI"
# 分组名「（」前的部分 → 细分目录
VENDORS = {
    "OpenAI": "OpenAI",
    "Anthropic": "Anthropic",
    "Google": "Google",
    "xAI": "xAI",
    "Meta": "Meta",
    "Microsoft": "Microsoft",
    "Apple": "Apple",
    "通用依赖": "Common",  # 多家共用的登录验证、支付、客服、监控服务，单独成规则，配合各厂商规则使用
}
OTHERS = "Others"

CODE = {v: k for k, v in SR.items()}
QX_CODE = {v: k for k, v in QX.items()}


def parse(path, code):
    """返回 (UPDATED, [(分组, [(类型, 值), ...]), ...])。"""
    updated, groups = None, []
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s or s == "payload:":
            continue
        m = re.match(r"#\s*([A-Z][A-Z0-9-]*):\s*(.*)$", s)
        if m:
            if m.group(1) == "UPDATED":
                updated = m.group(2)
            continue
        if s.startswith("#"):
            groups.append((s.lstrip("# ").strip(), []))
            continue
        if code is None:  # Stash：+. 为后缀，其余为精确域名或 IP 段
            v = s.lstrip("- ").strip("'\"")
            t = "S" if v.startswith("+.") else ("6" if ":" in v else "4" if re.match(r"^[\d.]+/\d+$", v) else "D")
            groups[-1][1].append((t, v[2:] if t == "S" else v))
        else:
            t, v = s.split(",")[:2]
            groups[-1][1].append((code[t], v))
    return updated, groups


def check(groups, updated):
    """其它客户端的 AI 规则应与 Shadowrocket 一致，否则拆分结果会与原文件不符。"""
    d = os.path.join(ROOT, "{}", "rules", PARENT)
    sr = open(os.path.join(d.format("Shadowrocket"), "AI.list"), encoding="utf-8").read()
    loon = open(os.path.join(d.format("Loon"), "AI.list"), encoding="utf-8").read()
    if sr != loon:
        raise SystemExit("Loon/rules/AI/AI.list 与 Shadowrocket 不一致，请先同步")
    _, qx = parse(os.path.join(d.format("QuantumultX"), "AI.list"), QX_CODE)
    if qx != groups:
        raise SystemExit("QuantumultX/rules/AI/AI.list 与 Shadowrocket 不一致，请先同步")
    eg = open(os.path.join(d.format("Egern"), "AI.yaml"), encoding="utf-8").read()
    if eg != "\n".join(egern_lines(PARENT, groups, updated)) + "\n":
        raise SystemExit("Egern/rules/AI/AI.yaml 与 Shadowrocket 不一致，请先运行 build_rules_egern.py AI")
    for kind, beh in (("Domain", "domain"), ("IP", "ipcidr")):
        for ext in ("yaml", "list"):
            _, st = parse(os.path.join(d.format("Stash"), f"AI_{kind}.{ext}"), None)
            if st != only(groups, STASH_TYPES[beh]):
                raise SystemExit(f"Stash/rules/AI/AI_{kind}.{ext} 与 Shadowrocket 不一致，请先同步")


def split(groups):
    out = {}
    for g, es in groups:
        key = g.split("（")[0].strip()
        out.setdefault(VENDORS.get(key, OTHERS), []).append((g, es))
    missing = set(VENDORS.values()) - set(out)
    if missing:
        raise SystemExit(f"AI.list 中找不到这些厂商的分组：{sorted(missing)}")
    return out


def main():
    updated, groups = parse(os.path.join(ROOT, "Shadowrocket", "rules", PARENT, "AI.list"), CODE)
    check(groups, updated)
    for sub, gs in split(groups).items():
        rule = f"{PARENT}/{sub}"
        write_list(rule, sub, gs, updated, policy=sub)
        write_stash(rule, f"{sub}_Domain", gs, "domain", updated, name=sub)
        if only(gs, STASH_TYPES["ipcidr"]):
            write_stash(rule, f"{sub}_IP", gs, "ipcidr", updated, name=sub)
        else:  # 没有 IP 段时去掉旧的 _IP 文件
            for ext in ("yaml", "list"):
                p = os.path.join(ROOT, "Stash", "rules", rule, f"{sub}_IP.{ext}")
                if os.path.exists(p):
                    os.remove(p)
                    print(f"[删除] Stash/rules/{rule}/{sub}_IP.{ext}")


if __name__ == "__main__":
    sys.exit(main())
