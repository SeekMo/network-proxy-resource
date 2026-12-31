#!/usr/bin/env python3
"""从 Shadowrocket 规则文件转换出 Egern 规则集，不下载来源。

其它生成脚本通过 build_rules_common.write_list 已同时输出 Egern 规则集，平时不需要运行本脚本。用于：
  - 手工维护、没有生成脚本的规则（AI、Telegram）：改完 Shadowrocket 版后运行，得到 Egern 版
  - 修改 Egern 输出格式后，不更新来源、只重新生成全部 Egern 规则集
文件头的 UPDATED 沿用 Shadowrocket 版。

用法：
  python3 01_basic-files/build-rules/build_rules_egern.py              # 转换全部规则
  python3 01_basic-files/build-rules/build_rules_egern.py AI Telegram  # 只转换指定规则（细分规则写成 AI/OpenAI）
"""
import os
import sys

from build_rules_ai_split import CODE, parse
from build_rules_common import ROOT, write_egern

BASE = os.path.join(ROOT, "Shadowrocket", "rules")


def main(argv):
    found = {}
    for d, _, files in os.walk(BASE):
        rule = os.path.relpath(d, BASE).replace(os.sep, "/")
        lists = sorted(f[:-5] for f in files if f.endswith(".list"))
        if lists:
            found[rule] = lists
    missing = [n for n in argv if n not in found]
    if missing:
        raise SystemExit(f"Shadowrocket/rules/ 下没有这些规则：{', '.join(missing)}")
    for rule in argv or sorted(found):
        for stem in found[rule]:
            updated, groups = parse(os.path.join(BASE, rule, f"{stem}.list"), CODE)
            write_egern(rule, stem, groups, updated)


if __name__ == "__main__":
    main(sys.argv[1:])
