#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""原文抓取脚本（维护用，正常无需运行）。

本 Skill 的原文来自公版电子资源:
  1. mengzhiwu/chtxt (GitHub) —— 儒、道全文,繁体,opencc 转简体后入库
  2. NiuTrans/Classical-Modern (GitHub, MIT) —— 法、墨、兵、杂、纵横、名等,简体按篇章

若需重新抓取:
  - chtxt: git clone 后取 a.儒家/ b.道家/ 下相应 txt
  - Classical-Modern: raw 路径 https://raw.githubusercontent.com/NiuTrans/Classical-Modern/main/古文原文/<书名>/<篇>/text.txt
     先用 GitHub contents API 取书名下篇章列表,再取各篇 text.txt 合并

抓取后务必:
  - 核对来源并在文件头标注
  - 繁体源用 opencc(t2s) 转简体,保持全库简体统一
  - 原文照录,不作改写

来源许可与更新约定(维护用,便于复现):
  - 古籍原文为公版; 电子整理版的许可按各来源仓库自身的 LICENSE 标注
    (已知 NiuTrans/Classical-Modern 标注 MIT; chtxt 的许可请以仓库实际标注为准,
    本 Skill 不擅自替它认定许可)。引用或再分发前请核对仓库最新许可,不扩大授权范围。
  - 本库为静态快照,不随 Skill 启动联网,也不自动更新; 更新只在维护者主动执行本脚本时发生。
  - 建议每年核对一次来源仓库是否有修订; 更新后须重跑 scripts/search.py 校验,
    并复核 SKILL.md 与 guides 中标注的引文行号是否仍准确。
"""
print(__doc__)
