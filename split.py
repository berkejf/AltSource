#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
split.py — 只生成一个完整订阅源 apps-all.json（Ann 2026-12-18 定：不要分片）

build.py 产出的 apps.json 是完整清单；这里按名称排序后写成
apps-all.json，并删掉 apps.json 与旧分片，仓库里只留一条订阅源。
"""
import glob
import json
import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(ROOT, "apps.json")
    if not os.path.exists(src):
        sys.exit("找不到完整清单 apps.json，先跑 build.py")
    base = json.load(open(src, encoding="utf-8"))
    apps = base.get("apps") or []
    if not apps:
        sys.exit("清单里没有应用数据")
    apps.sort(key=lambda x: (x.get("name") or "").casefold())
    total = len(apps)
    doc = {
        "name": "热门软件合集",
        "subtitle": "热门应用都在这里 · 自动同步上游",
        "description": (
            f"精挑细选的 iOS 侧载应用合集，{total} 个应用全在这一条源里。\n\n"
            "版本数据直接从各项目的官方 GitHub 仓库拉取，"
            "副标题开头的日期是最近一次发版时间（北京时间）。"
        ),
        "identifier": (base.get("identifier") or "com.vaeann.source") + ".all",
        "iconURL": base.get("iconURL", ""),
        "website": base.get("website", ""),
        "tintColor": "#3D8B7D",
        "featuredApps": [a["bundleIdentifier"] for a in apps[:5]],
        "apps": apps,
        "news": [],
    }
    doc = {k: v for k, v in doc.items() if v not in ("", [], None)}
    doc["apps"] = apps
    doc["news"] = []
    with open(os.path.join(ROOT, "apps-all.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    for p in glob.glob(os.path.join(ROOT, "apps*.json")):
        if os.path.basename(p) != "apps-all.json":
            os.remove(p)
            print(f"  已删除 {os.path.basename(p)}")
    print(f"  热门软件合集  {total} 个  → apps-all.json（唯一订阅源）")


if __name__ == "__main__":
    main()
