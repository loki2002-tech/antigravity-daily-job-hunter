# Antigravity Daily Job Hunter & ATS Resume System

An automated, privacy-first job search operating system built for **Google Antigravity IDE** + **Gmail Plugin** + **Browser Pane** + **1-Page ATS PDF/DOCX Resume Generator**.

> **Zero-PII Template Repository:** All personal resumes, candidate profiles, trackers, and daily briefings are excluded via `.gitignore`. Your live working directory stays untouched and private.

---

## What It Does

1. **Automated Daily Sweep (`/automation`):**
   - Monitors your Gmail inbox for recruiter replies, interview invites, assessment deadlines, and bounce alerts (`from:mailer-daemon`).
   - Deduplicates against your Sent mail, Gmail Drafts, and `application_tracker.csv` so no company is contacted twice.
   - Searches Priority 1 official company ATS boards (`Workday`, `Greenhouse`, `Lever`, `Ashby`, `SmartRecruiters`, `Workable`, `Oracle Cloud`, `Keka`, `Zoho Recruit`, `Freshteam`) and verifies live `HTTP 200` status and full job descriptions.
   - Pre-checks outbound email domains with DNS MX (`nslookup -type=mx`) before staging drafts.
   - Stages tailored **Gmail Drafts with matched 1-page ATS PDF resumes attached** — never auto-sends unattended.
2. **1-Page ATS Resume Exporter (`resumes/export_resumes.py`):**
   - Converts single-column Markdown resumes (`resumes/*_ATS.md`) into crisp, ATS-parseable `.pdf` and `.docx` files using `reportlab` and `python-docx`.
3. **Interactive Antigravity Workflows:**
   - Pre-fill ATS portal applications in the Antigravity Browser Pane (pausing cleanly before CAPTCHAs, logins, and Submit).
   - Convert job-post screenshots into tailored 1-page resumes and MX-verified outreach drafts.

---

## Quick Start (~15 Minutes)

1. **Clone this repository** into a working folder (e.g., `daily-jobs/`):
   ```bash
   git clone https://github.com/loki2002-tech/antigravity-daily-job-hunter.git daily-jobs
   cd daily-jobs
   ```
2. **Install Python dependencies** (Python 3.10+):
   ```bash
   pip install -r requirements.txt
   ```
3. **Copy starter templates** into place (these files are git-ignored so your personal data stays local):
   - Copy `templates/AGENTS.template.md` -> `AGENTS.md` and fill in your profile, target experience band, and ATS rules.
   - Copy `templates/application_tracker.template.csv` -> `application_tracker.csv`.
   - Copy `templates/resume_ATS.template.md` -> `resumes/YourName_CV1_Role_ATS.md` and customize it.
4. **Test the 1-page ATS resume exporter:**
   ```bash
   python resumes/export_resumes.py
   ```
5. **Follow the full setup & `/automation` guide:**
   - Open [Daily_Job_Hunter_Setup_Guide.md](./Daily_Job_Hunter_Setup_Guide.md) for the step-by-step Antigravity Gmail plugin connection, Initial Setup Prompt, `/automation` cron setup, and cheat-sheet commands.

---

## Repository Structure

```text
.
├── Daily_Job_Hunter_Setup_Guide.md        # Complete setup, prompts, boolean queries & rules
├── README.md                              # Overview & quick start
├── requirements.txt                       # reportlab, python-docx
├── .gitignore                             # Protects personal resumes, trackers, briefings & PII
├── resumes/
│   └── export_resumes.py                  # Markdown (*_ATS.md) -> 1-page ATS PDF & DOCX exporter
└── templates/
    ├── AGENTS.template.md                 # Starter workspace rules & experience fit gate
    ├── application_tracker.template.csv   # 13-column CSV tracker header
    └── resume_ATS.template.md             # Sample single-column ATS Markdown resume
```

---

## Safety & Privacy Guardrails

- **Draft-Only Unattended Mode:** Background automations only stage Gmail drafts (`gmail mutate create-draft`); outbound sends always require explicit user confirmation.
- **Zero-Fabrication Resume Rule:** Strictly exclude unverified tools from every generated resume and email.
- **PII Protection:** `.gitignore` blocks `profile_and_gap_analysis.md`, `daily_search_playbook.md`, `application_tracker.*`, `daily_briefing_*.md`, `jobs_report_*.md`, `AGENTS.md`, and generated `resumes/*.pdf|*.docx|*_ATS.md` from being tracked by Git.
