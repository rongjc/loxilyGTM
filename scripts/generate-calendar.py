#!/usr/bin/env python3
"""Generate ICS calendar and CSV tracker from Loxily GTM content calendar."""

import csv
import uuid
from datetime import datetime, timedelta

# Week 1 starts Monday March 16, 2026
W1_START = datetime(2026, 3, 16)

def week_start(week_num):
    return W1_START + timedelta(weeks=week_num - 1)

def day_of_week(week_num, day):
    """day: 0=Mon, 1=Tue, 2=Wed, 3=Thu, 4=Fri, 5=Sat, 6=Sun"""
    return week_start(week_num) + timedelta(days=day)

def ics_date(dt):
    return dt.strftime("%Y%m%d")

def ics_event(summary, dt, description="", category="Content", duration_hours=2):
    uid = str(uuid.uuid4())
    dtstart = dt.strftime("%Y%m%dT%H%M%S")
    dtend = (dt + timedelta(hours=duration_hours)).strftime("%Y%m%dT%H%M%S")
    return f"""BEGIN:VEVENT
UID:{uid}
DTSTART:{dtstart}
DTEND:{dtend}
SUMMARY:{summary}
DESCRIPTION:{description}
CATEGORIES:{category}
STATUS:CONFIRMED
END:VEVENT"""

# --- Content Calendar Events ---
content_events = []
csv_rows = []

def add(week, weekday, platform, content_type, title_zh, title_en="", status="待发布"):
    dt = day_of_week(week, weekday)
    # Set publish times by platform
    if platform == "微信公众号":
        dt = dt.replace(hour=10, minute=0)
    elif platform == "知乎":
        dt = dt.replace(hour=14, minute=0)
    elif platform == "小红书":
        dt = dt.replace(hour=12, minute=0)
    elif platform == "Bilibili":
        dt = dt.replace(hour=18, minute=0)
    else:
        dt = dt.replace(hour=10, minute=0)

    summary = f"[{platform}] {title_zh[:60]}"
    desc = f"Platform: {platform}\\nType: {content_type}\\nTitle: {title_zh}"
    if title_en:
        desc += f"\\nEN: {title_en}"
    content_events.append(ics_event(summary, dt, desc, f"Content,{platform}"))
    csv_rows.append({
        "Week": f"W{week}",
        "Date": dt.strftime("%Y-%m-%d"),
        "Day": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"][weekday],
        "Platform": platform,
        "Type": content_type,
        "Title (ZH)": title_zh,
        "Title (EN)": title_en,
        "Status": status,
        "Owner": "Content Marketer" if platform in ["小红书", "知乎"] else "CMO",
        "Phase": "Phase 1" if week <= 4 else ("Phase 2" if week <= 8 else "Phase 3"),
        "Priority": "P0" if week <= 2 else ("P1" if week <= 4 else "P2"),
    })

# Month 1 (W1-W4): Foundation
add(1, 0, "知乎", "专栏文章", "出海产品为什么需要专业本地化工具？——翻译 vs. 本地化的本质区别", "Why overseas products need professional localization tools")
add(1, 2, "微信公众号", "干货长文", "2026年出海企业中文本地化完全指南", "2026 Complete Guide to Localization for Companies Going Global")
add(1, 4, "百度 SEO", "落地页优化", "核心关键词落地页上线（出海本地化工具、游戏本地化）", "Core keyword landing pages live")

add(2, 1, "知乎", "问题回答", "游戏出海需要注意哪些本地化问题？", "What localization issues should game devs watch when going global?")
add(2, 2, "微信公众号", "案例分析", "这5个本地化错误正在让你的出海游戏失分", "5 localization mistakes costing your game overseas")
add(2, 3, "出海社群", "调研帖", "发起「游戏出海本地化现状」问卷调研", "Launch game localization status survey")

add(3, 1, "知乎", "专栏文章", "本地化工具选型指南：Crowdin、Lokalise还是Loxily？", "Localization tool comparison: Crowdin vs Lokalise vs Loxily")
add(3, 2, "微信公众号", "干货长文", "游戏国际化 i18n 最佳实践：出海团队必读", "Game i18n best practices for global teams")
add(3, 4, "百度 SEO", "博客文章", "什么是游戏本地化管理系统（TMS）？选型必看", "What is a game localization TMS?")

add(4, 1, "知乎", "专栏文章", "游戏本地化中的10个文化禁忌", "10 cultural taboos in game localization")
add(4, 2, "微信公众号", "干货长文", "游戏出海本地化 ROI 测算：你的本地化投入值不值？", "Game localization ROI: Is your investment worth it?")
add(4, 4, "全渠道", "数据复盘", "第一个月内容数据复盘报告（内部）", "Month 1 content data review (internal)")

# Month 2 (W5-W8): Expansion
add(5, 0, "小红书", "图文", "独立游戏开发者必看｜我用这个工具3天完成了多语言本地化", "Indie dev: localized my game in 3 days with this tool")
add(5, 1, "知乎", "专栏文章", "游戏出海的多语言本地化工作流：从代码到发布", "Game localization workflow: code to publish")
add(5, 2, "微信公众号", "案例拆解", "案例拆解：某SLG出海游戏本地化改造前后对比", "Case study: SLG game localization before vs after")
add(5, 3, "小红书", "图文", "出海游戏开发者工具箱 Vol.1｜本地化篇", "Game dev toolkit Vol.1: Localization")

add(6, 0, "小红书", "图文教程", "手把手教你用Loxily完成第一个游戏本地化项目", "Step-by-step: Your first game localization with Loxily")
add(6, 1, "知乎", "问题回答", "如何管理多语言游戏版本？", "How to manage multilingual game builds?")
add(6, 2, "微信公众号", "数据洞察", "2026年游戏出海本地化现状调研报告", "2026 Game Localization Status Report")
add(6, 5, "小红书", "图文", "游戏出海必读：这些本地化细节让你少走弯路", "Game localization details that save you detours")

add(7, 0, "小红书", "图文故事", "用户说｜创业团队如何用Loxily节省80%本地化时间", "User story: startup saved 80% localization time")
add(7, 1, "知乎", "专栏文章", "为什么游戏本地化不等于翻译？来自100个用户的真实故事", "Why game localization != translation: 100 user stories")
add(7, 2, "微信公众号", "用户故事", "创始人自述：我们是如何用Loxily拿下第一批海外用户的", "Founder story: how we won our first overseas users with Loxily")
add(7, 4, "出海社群", "话题讨论", "你们游戏公司怎么做本地化的？", "How does your game studio handle localization?")

add(8, 1, "知乎", "专栏文章", "游戏本地化平台选型的7个核心维度：技术团队视角", "7 dimensions for choosing a game localization platform")
add(8, 2, "微信公众号", "联合投稿", "向白鲸出海投稿：游戏出海本地化趋势与工具选型", "Guest post: game localization trends & tool selection")
add(8, 4, "全渠道", "月度复盘", "第二个月数据复盘 + Q2内容策略调整", "Month 2 review + Q2 strategy adjustment")

# Month 3 (W9-W12): Growth Acceleration
add(9, 0, "Bilibili", "视频", "游戏出海本地化入门｜从0到1的多语言之路（10-15分钟）", "Game localization 101: From 0 to multilingual")
add(9, 1, "知乎", "专栏文章", "2026年最值得游戏出海团队关注的本地化技术趋势", "2026 localization tech trends for game publishers")
add(9, 2, "微信公众号", "技术干货", "API集成指南：Loxily如何与你的游戏研发工作流无缝对接", "API guide: Loxily integration with game dev workflows")
add(9, 3, "小红书", "图文", "游戏出海必看：玩家不喜欢的本地化踩坑指南", "Localization pitfalls that players hate")

add(10, 1, "知乎", "专栏文章", "本地化 vs. 全球化：游戏出海的策略选择", "Localization vs globalization: strategy choices for game publishers")
add(10, 2, "微信公众号", "行业报道", "出海媒体联合报道：Loxily——让游戏真正说全球语言的AI本地化平台", "Media feature: Loxily AI game localization platform")
add(10, 3, "Bilibili", "视频", "5个让海外玩家爱上你游戏的本地化技巧（8分钟）", "5 localization tips that make overseas players love your game")
add(10, 5, "小红书", "图文", "出海工具推荐清单 Vol.2｜本地化效率神器", "Game dev tools Vol.2: localization power tools")

add(11, 1, "知乎", "专栏文章", "游戏本地化ROI报告：使用AI工具的团队效率高几倍？", "Game localization ROI: How much faster are AI-powered teams?")
add(11, 2, "微信公众号", "限时活动", "早鸟专属：Loxily Pro 3个月免费体验，限50个名额", "Early bird: Loxily Pro 3 months free, 50 slots")
add(11, 3, "Bilibili", "视频", "Loxily产品演示：10分钟完成一个完整游戏本地化项目", "Loxily demo: complete game localization in 10 minutes")
add(11, 4, "小红书", "图文", "收藏｜游戏出海本地化前后对比，效果太明显了", "Save this: game localization before vs after comparison")

add(12, 1, "知乎", "年度总结", "2026年游戏出海本地化年度趋势报告", "2026 game localization annual trends report")
add(12, 2, "微信公众号", "季度总结", "Loxily 90天：我们在全球游戏市场学到了什么", "Loxily 90 days: What we learned in the global game market")
add(12, 4, "全渠道", "季度复盘", "Q1内容运营完整复盘报告 + Q2策略规划", "Q1 full review + Q2 strategy planning")

# --- Milestone Events ---
milestone_events = []
milestone_csv = []

milestones = [
    ("Phase 1 Start: Foundation", W1_START, "Month 1-2 goals: WeChat account, first articles, XHS setup, ROI calculator, KOL outreach, event proposals"),
    ("WeChat Article #00 Publish Deadline", day_of_week(1, 2), "Soul-level pain point article — highest priority first publish"),
    ("WeChat Article #01 Publish Deadline", day_of_week(2, 2), "Industry report article"),
    ("Xiaohongshu Account Setup Deadline", day_of_week(4, 4), "Brand + 2 KOS employee accounts"),
    ("First 5 XHS Notes Published", day_of_week(5, 3), "All 5 initial Xiaohongshu notes live"),
    ("ROI Calculator Tool Ready", day_of_week(6, 4), "Sales enablement: ROI calculator built and deployed"),
    ("KOL Outreach: 10 Targets Identified", day_of_week(4, 4), "10 game industry KOLs contacted for seeding"),
    ("Speaking Proposals Submitted", day_of_week(4, 4), "Event speaking proposals for GDC/ChinaJoy submitted"),
    ("Month 1 Review", day_of_week(4, 4), "Content data review, KPI check, strategy adjustment"),
    ("Phase 2 Start: Trust Building", week_start(5), "Month 3-4 goals: case studies, comparisons, webinar, outbound sales, white paper"),
    ("First Customer Case Study Published", day_of_week(7, 2), "WeChat + XHS adaptations of case study"),
    ("Competitive Comparison Content Live", day_of_week(8, 2), "Article #06: AI localization tool comparison"),
    ("First Webinar: AI Localization Masterclass", day_of_week(8, 3), "Live webinar for game publishers"),
    ("Outbound Sales Launch: Top 50 Publishers", week_start(7), "Begin outbound to top 50 Chinese game publishers"),
    ("White Paper Published (Lead Magnet)", day_of_week(8, 4), "Downloadable white paper for lead capture"),
    ("Month 2 Review", day_of_week(8, 4), "Full month 2 data review + Q2 content strategy adjustment"),
    ("Phase 3 Start: Scale", week_start(9), "Month 5-6 goals: Bilibili launch, secondary markets, partner program, video content"),
    ("Bilibili Channel Launch", day_of_week(9, 0), "First video published on Bilibili"),
    ("Partner/Referral Program Launch", day_of_week(10, 0), "Formal partner/referral program goes live"),
    ("Q1 Full Review + Q2 Planning", day_of_week(12, 4), "Comprehensive quarterly review and next quarter planning"),
]

for name, dt, desc in milestones:
    milestone_events.append(ics_event(f"🎯 {name}", dt.replace(hour=9), desc, "Milestone", duration_hours=1))
    milestone_csv.append({
        "Milestone": name,
        "Date": dt.strftime("%Y-%m-%d"),
        "Phase": "Phase 1" if dt < week_start(5) else ("Phase 2" if dt < week_start(9) else "Phase 3"),
        "Description": desc,
        "Status": "Not Started",
    })

# --- Weekly recurring tasks ---
weekly_events = []
for w in range(1, 13):
    mon = day_of_week(w, 0).replace(hour=9)
    weekly_events.append(ics_event(f"📋 W{w} Content Planning: Finalize topics + outlines", mon, "Weekly content planning session", "Operations"))
    fri = day_of_week(w, 4).replace(hour=16)
    weekly_events.append(ics_event(f"📊 W{w} Data Review: Track KPIs", fri, "Weekly data review and KPI tracking", "Operations"))

# --- Write ICS files ---
def write_ics(filename, events):
    with open(filename, "w") as f:
        f.write("BEGIN:VCALENDAR\n")
        f.write("VERSION:2.0\n")
        f.write("PRODID:-//Loxily//GTM Calendar//EN\n")
        f.write("CALSCALE:GREGORIAN\n")
        f.write("METHOD:PUBLISH\n")
        f.write(f"X-WR-CALNAME:Loxily GTM - {filename.split('/')[-1].replace('.ics','')}\n")
        for e in events:
            f.write(e + "\n")
        f.write("END:VCALENDAR\n")

base = "/Users/juanchengrong/Desktop/work/paperclip/loxily/tracking"
import os
os.makedirs(base, exist_ok=True)

write_ics(f"{base}/content-calendar.ics", content_events)
write_ics(f"{base}/milestones.ics", milestone_events)
write_ics(f"{base}/weekly-ops.ics", weekly_events)
write_ics(f"{base}/all-gtm-events.ics", content_events + milestone_events + weekly_events)

# --- Write CSV files ---
with open(f"{base}/content-tasks.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["Week","Date","Day","Platform","Type","Title (ZH)","Title (EN)","Status","Owner","Phase","Priority"])
    writer.writeheader()
    writer.writerows(csv_rows)

with open(f"{base}/milestones.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["Milestone","Date","Phase","Description","Status"])
    writer.writeheader()
    writer.writerows(milestone_csv)

print(f"Generated {len(content_events)} content events")
print(f"Generated {len(milestone_events)} milestone events")
print(f"Generated {len(weekly_events)} weekly ops events")
print(f"Generated {len(csv_rows)} content task rows")
print(f"Generated {len(milestone_csv)} milestone rows")
print(f"Files written to {base}/")
