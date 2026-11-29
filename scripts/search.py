#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""诸子百家原文全文关键词检索。

用法:
    python3 scripts/search.py "关键词"                 # 默认每篇最多显示 20 处
    python3 scripts/search.py "关键词" 50              # 每篇最多 50 处
    python3 scripts/search.py "关键词" --all           # 显示全部命中（核对引文推荐）
    python3 scripts/search.py "仁" --school 儒         # 按家别目录精确过滤

在 references/original/ 下递归查找所有 .txt,输出命中文件与上下文。
输出的 "路径:行号"（如 儒/论语.txt:849）可直接用于回答中标注出处。

异文映射：用户常用通行本说法检索，但本库底本用字可能不同（如"不患寡而患不均"
底本作"不患贫而患不均"）。若按原词零命中，脚本自动按下表改搜底本用字，并明确
提示差异——这是检索辅助，不改动任何原文。映射均经底本逐字核对，见 SKILL.md。
"""
import os, sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "original")

# 常见通行说法 -> 本库底本用字（已逐字核对，确认底本写法真实存在于库中）
# 仅收录"字/序不同但确实同句"的异文；本库真未收录的不列（如"君子之交淡如水"）
VARIANTS = {
    "不患寡而患不均": "不患贫而患不均",
    "仓廪实而知礼节": "仓廪实则知礼节",
    "祸兮福所倚": "祸兮福之所倚",
    "千里之行始于足下": "千里之行，始于足下",
    "九层之台起于累土": "九层之台，起于累土",
    "合抱之木生于毫末": "合抱之木，生于毫末",
    "得道多助失道寡助": "得道者多助，失道者寡助",
    "生于忧患死于安乐": "生于忧患而死于安乐",
    "民为贵社稷次之君为轻": "民为贵，社稷次之，君为轻",
    "三人行必有我师": "三人行，必有我师",
    "己所不欲勿施于人": "己所不欲，勿施于人",
    "温故知新": "温故而知新",
    "不战而屈人之兵": "不战而屈人之兵",
    "天行健君子以自强不息": "天行健，君子以自强不息",
    "不积跬步": "跬步",
}


def main():
    args = sys.argv[1:]
    if not args:
        print("用法: python3 search.py \"关键词\" [条数|--all] [--school 家别]")
        return
    kw = args[0]
    per = 20            # 默认提高，避免漏检导致误判"原文库里没有"
    show_all = False
    school = None
    rest = args[1:]
    if "--school" in rest:
        i = rest.index("--school")
        if i + 1 < len(rest):
            school = rest[i + 1]
        rest = [x for j, x in enumerate(rest) if j not in (i, i + 1)]
    rest = [x for x in rest if x != "--all"]
    if "--all" in args[1:]:
        show_all = True
    if rest:
        try:
            per = int(rest[0])
        except ValueError:
            per = 20

    if not os.path.isdir(BASE):
        print("原文目录不存在:", BASE)
        return

    def search(kw):
        """返回 (hits_total, files_total)；有命中则直接打印。"""
        hits_total = 0
        files_total = 0
        for root, _, files in os.walk(BASE):
            for fn in sorted(files):
                if not fn.endswith(".txt"):
                    continue
                rel = os.path.relpath(os.path.join(root, fn), BASE)
                rel_norm = rel.replace(os.sep, "/")
                # 家别过滤：严格按第一层目录名匹配，不做子串兜底（避免"子"命中所有含子文件）
                if school:
                    first = rel_norm.split("/")[0]
                    if first != school:
                        continue
                path = os.path.join(root, fn)
                try:
                    text = open(path, encoding="utf-8").read()
                except Exception:
                    continue
                lines = text.splitlines()
                matched = []
                truncated = False
                for idx, line in enumerate(lines):
                    if kw in line:
                        ctx = line.strip()
                        if len(ctx) > 180:
                            pos = ctx.find(kw)
                            s = max(0, pos - 60)
                            ctx = "…" + ctx[s:s + 160] + "…"
                            truncated = True
                        matched.append((idx + 1, ctx))
                        if not show_all and len(matched) >= per:
                            truncated = True
                            break
                if matched:
                    files_total += 1
                    hits_total += len(matched)
                    print(f"\n=== {rel_norm} ===")
                    for lineno, ctx in matched:
                        # 输出可直接引用的 "路径:行号"，与 SKILL.md 标注格式统一
                        print(f"  {rel_norm}:{lineno}  {ctx}")
        return hits_total, files_total

    hits_total, files_total = search(kw)

    # 原词零命中 -> 尝试异文映射，明确提示差异，不篡改原文
    if hits_total == 0 and kw in VARIANTS:
        ben = VARIANTS[kw]
        print(f"\n※ 按「{kw}」零命中；本库底本作「{ben}」，已自动改搜底本用字：")
        hits_total, files_total = search(ben)
        print(f"\n[底本用字: {ben}] 原词: {kw}")

    print(f"\n[命中 {hits_total} 处,涉及 {files_total} 个文件] 关键词: {kw}"
          + (f"  家别: {school}" if school else ""))
    if not show_all:
        print(f"（每篇默认最多显示 {per} 处；核对引文请用 --all 确认有无遗漏）")


if __name__ == "__main__":
    main()
