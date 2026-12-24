# SureNest Automation

Free automation system for **SureNest Private Limited** (Gorav Veer) — daily lead & content reminders, checklist reports and a live dashboard, powered entirely by GitHub Actions + GitHub Pages. No servers, no cost.

**Dashboard:** https://surenest.github.io/surenest-automation/
**Profile site:** https://surenest.github.io/ · **Website:** https://surenest.in

## What it does

- **Daily reminder (GitHub Actions):** every day at **9:00 AM IST** (03:30 UTC) the workflow in `.github/workflows/daily.yml` runs automatically.
- **Checklist / report generation:** `scripts/daily_report.py` generates `reports/YYYY-MM-DD.md` (and `reports/latest.md`) with the day's lead follow-up checklist, a rotating content idea by weekday, market focus and social posting tasks.
- **Reminder issue:** each run opens a GitHub Issue titled `Daily Lead & Content Reminder — YYYY-MM-DD` with the checklist, so it lands in notifications/email. Close it when done.
- **Dashboard (GitHub Pages):** `index.html` shows today's date, interactive checklist (ticks saved in your browser), today's content idea, market focus and quick links to Actions, Issues and reports.

## Markets covered

Rewari · Dharuhera · Bawal · Gurugram · Bhiwadi

## How to run manually

1. Go to the **Actions** tab → **Daily Lead & Content Reminder** → **Run workflow**.
2. Or locally: `python3 scripts/daily_report.py`

## Customise

Edit the lists at the top of `scripts/daily_report.py` (checklist items, weekday content ideas, markets) and the matching lists in `index.html`.

## Structure

```
.github/workflows/daily.yml   # daily cron + manual trigger
scripts/daily_report.py       # generates reports/*.md
index.html                    # Pages dashboard
reports/                      # generated daily reports
```

*Sowing Trust, Growing Wealth — SureNest Private Limited, Rewari, Haryana.*
