"""SureNest daily lead & content checklist/report generator.

Run manually:  python3 scripts/daily_report.py
GitHub Actions runs this every day at 9:00 AM IST.
Writes reports/YYYY-MM-DD.md and reports/latest.md (IST date).
"""
import os
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
MARKETS = ["Rewari", "Dharuhera", "Bawal", "Gurugram", "Bhiwadi"]
CONTENT_IDEAS = {
    0: ("Market Monday", "Post a Rewari market update: one area, price trend, one photo/reel."),
    1: ("Tip Tuesday", "Share one buyer tip (documents, registry, loan, site-visit checklist)."),
    2: ("Walkthrough Wednesday", "Post a site-visit walkthrough reel from today's market focus."),
    3: ("Throwback Thursday", "Share a past deal story or client testimonial (with permission)."),
    4: ("Feature Friday", "Feature one property/project with price, size and location."),
    5: ("Site-Visit Saturday", "Invite followers to book weekend site visits on WhatsApp 98020 23536."),
    6: ("Sunday Q&A", "Answer one common property question in a short post/story."),
}
LEAD_CHECKLIST = [
    "Check WhatsApp (98020 23536) and reply to every new enquiry",
    "Follow up yesterday's hot leads (call, not just message)",
    "Follow up leads older than 3 days with a fresh property option",
    "Update lead list: new / contacted / site visit / negotiation / closed",
    "Confirm today's site visits (time, location pin, client phone)",
    "Share 1-2 matching properties with each active buyer",
]
CONTENT_CHECKLIST = [
    "Post today's content idea on Instagram @surenest.in",
    "Cross-post to Facebook @surenest.in and LinkedIn",
    "Upload/plan 1 YouTube video or Short @surenest",
    "Pin/save 1 property image to Pinterest @surenest",
    "Post 1 update on Twitter/X @surenest",
    "Reply to all comments and DMs from yesterday",
]

def build_report(now):
    title, idea = CONTENT_IDEAS[now.weekday()]
    market = MARKETS[now.timetuple().tm_yday % len(MARKETS)]
    date = now.strftime("%Y-%m-%d")
    lines = [f"# SureNest Daily Checklist - {date} ({now.strftime('%A')})", "",
             f"**Market focus today:** {market}",
             f"**Content theme:** {title} - {idea}", "", "## Lead follow-up"]
    lines += [f"- [ ] {i}" for i in LEAD_CHECKLIST]
    lines += ["", "## Content & social"]
    lines += [f"- [ ] {i}" for i in CONTENT_CHECKLIST]
    lines += ["", "## End of day", "- [ ] Log today's leads, visits and outcomes",
              "- [ ] Plan tomorrow's site visits", "", "---",
              "*SureNest Private Limited, Rewari, Haryana - Sowing Trust, Growing Wealth.*",
              "*Dashboard: https://surenest.github.io/surenest-automation/*", ""]
    return date, "\n".join(lines)

def main():
    date, report = build_report(datetime.now(IST))
    os.makedirs("reports", exist_ok=True)
    for path in (f"reports/{date}.md", "reports/latest.md"):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(report)
    print(report)

if __name__ == "__main__":
    main()
