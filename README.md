# Antigravity Daily Job Hunter & ATS Resume System

An automated, privacy-first job search operating system built for **Google Antigravity IDE** (and adaptable to any AI coding agent such as Claude Code, Cursor, Gemini CLI, or Codex). It combines daily job discovery on official ATS portals, Gmail inbox/draft monitoring, DNS MX bounce protection, and a Python **1-page ATS PDF/DOCX Resume Generator**.

> **Zero-PII Template Repository:** All personal resumes, candidate profiles, trackers, and daily briefings are excluded via `.gitignore`. Your live working data stays local and never leaves your machine unless you send a draft yourself.

---

## Table of Contents

1. [What It Does](#what-it-does)
2. [Requirements & Prerequisites](#requirements--prerequisites)
3. [Option A — Human Setup (Step-by-Step)](#option-a--human-setup-step-by-step)
4. [Option B — One-Prompt Setup for Any AI Assistant](#option-b--one-prompt-setup-for-any-ai-assistant)
5. [Using With Other AI Tools (Outside Antigravity)](#using-with-other-ai-tools-outside-antigravity)
6. [Repository Structure](#repository-structure)
7. [Safety & Privacy Guardrails](#safety--privacy-guardrails)

---

## What It Does

1. **Automated Daily Sweep (`/automation`):**
   - Monitors your Gmail inbox for recruiter replies, interview invites, assessment deadlines, and bounce alerts (`from:mailer-daemon`).
   - Deduplicates against your Sent mail, Gmail Drafts, and `application_tracker.csv` so no company is contacted twice.
   - Searches official company ATS boards (`Workday`, `Greenhouse`, `Lever`, `Ashby`, `SmartRecruiters`, `Workable`, `Oracle Cloud`, `Keka`, `Zoho Recruit`, `Freshteam`) and verifies live `HTTP 200` status plus full job descriptions.
   - Pre-checks outbound HR/careers email domains with DNS MX (`nslookup -type=mx`) to prevent hard bounces.
   - Stages tailored **Gmail Drafts with matched 1-page ATS PDF resumes attached** — never auto-sends unattended.
2. **1-Page ATS Resume Exporter (`resumes/export_resumes.py`):**
   - Converts single-column Markdown resumes (`resumes/*_ATS.md`) into crisp, ATS-parseable `.pdf` and `.docx` files using `reportlab` and `python-docx`.
3. **Interactive Workflows:**
   - Pre-fill ATS portal forms in the Antigravity Browser Pane (pausing cleanly before CAPTCHAs, logins, and Submit).
   - Convert job-post screenshots into tailored 1-page resumes and MX-verified outreach drafts.

---

## Requirements & Prerequisites

| Requirement | Details | Required? |
|---|---|---|
| **Operating System** | Windows 10/11 (PowerShell 5.1+ / CMD), macOS, or Linux | Required |
| **AI Agent / IDE** | Google Antigravity IDE (recommended) or any AI agent with shell, file read/write, and web search tools | Required |
| **Python** | Python `3.10+` with `python` and `pip` on `PATH` | Required |
| **Python Libraries** | `reportlab>=4.0.0`, `python-docx>=1.1.0` (listed in `requirements.txt`) | Required |
| **CLI Utilities** | `git`, `curl` (live URL verification), `nslookup` (built-in DNS MX lookup) | Required |
| **Gmail Integration** | Antigravity **`gmail`** plugin (OAuth2 connected to your job-search Gmail) — or an equivalent Gmail MCP/CLI | Required for email monitor & draft staging |
| **Browser Automation** | Antigravity **Browser Pane / `browser` subagent** (or Playwright MCP) | Optional (for multi-tab ATS form pre-fill) |
| **Google Sheets Sync** | Antigravity **`gsheets`** plugin | Optional |

---

## Option A — Human Setup (Step-by-Step)

### 1. Clone the Repository
```bash
git clone https://github.com/loki2002-tech/antigravity-daily-job-hunter.git daily-jobs
cd daily-jobs
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```
Verify the exporter compiles cleanly:
```bash
python -m py_compile resumes/export_resumes.py
```

### 3. Connect Gmail in Antigravity
1. Open `daily-jobs` as your workspace in **Google Antigravity IDE**.
2. Open **Plugins Manager** → install/enable the **`gmail`** plugin.
3. Click **Connect Account** and complete Google OAuth2 sign-in with your job-search Gmail account.
4. Verify in Antigravity chat or terminal:
   ```bash
   gmail --version
   gmail readonly drafts --max 5
   ```
   *(On Windows, if multiple accounts are connected, set `$env:AGY_ACCOUNT="your.email@gmail.com"` in PowerShell before running `gmail`.)*

### 4. Initialize Your Local Private Files (Git-Ignored)
Copy the starter templates into place and customize them (all of these paths are ignored by `.gitignore` so your personal data stays out of Git):

- **PowerShell (Windows):**
  ```powershell
  Copy-Item templates\AGENTS.template.md AGENTS.md
  Copy-Item templates\daily_search_playbook.template.md daily_search_playbook.md
  Copy-Item templates\application_tracker.template.csv application_tracker.csv
  Copy-Item templates\resume_ATS.template.md resumes\YourName_CV1_Role_ATS.md
  ```
- **macOS / Linux:**
  ```bash
  cp templates/AGENTS.template.md AGENTS.md
  cp templates/daily_search_playbook.template.md daily_search_playbook.md
  cp templates/application_tracker.template.csv application_tracker.csv
  cp templates/resume_ATS.template.md resumes/YourName_CV1_Role_ATS.md
  ```

### 5. Test the 1-Page ATS Resume Exporter
Edit `resumes/YourName_CV1_Role_ATS.md` with your real details, then run:
```bash
python resumes/export_resumes.py
```
This outputs `resumes/YourName_CV1_Role_ATS.pdf` and `.docx`. Open the PDF and confirm it fits cleanly on **1 page**.

### 6. Run Initial AI Setup & Enable Daily 9:00 AM Automation
Follow [Daily_Job_Hunter_Setup_Guide.md](./Daily_Job_Hunter_Setup_Guide.md) (Sections 3, 5, and 6) to:
- Generate your full `profile_and_gap_analysis.md`, `daily_search_playbook.md`, and `CV1–CV5` tracks.
- Configure `/automation` for your daily 9:00 AM sweep (remember to run the initial test once to save permissions).

---

## Option B — One-Prompt Setup for Any AI Assistant

If you want an AI assistant (Antigravity, Claude Code, Cursor, Gemini CLI, or Codex) to set up everything for you automatically:

1. Clone this repository and open the folder in your AI tool.
2. Attach your existing resume PDF/DOCX to the chat.
3. Fill in the `[BRACKETED]` fields below and paste this prompt:

```text
Set up the Antigravity Daily Job Hunter & ATS Resume System in this repository for me.

MY DETAILS (STRICT SOURCE OF TRUTH):
- Full Name: [YOUR_FULL_NAME]
- Email: [YOUR_GMAIL@gmail.com]
- Phone: [YOUR_PHONE_WITH_COUNTRY_CODE]
- LinkedIn / GitHub / Portfolio: [YOUR_LINKS]
- Current & Target Locations: [e.g., Bengaluru | Open to Hyderabad, Chennai, Remote India]
- Experience Summary: [e.g., 1.5 years total: 12m full-time at Company A + 6m intern at Company B]
- Notice Period / Availability: [e.g., Immediate Joiner / 0-day release / 15 days]
- Target Compensation: [e.g., ~INR 6 LPA / flexible]
- Target Job Titles: [e.g., Junior QA Engineer, SDET, Playwright Automation Engineer, Accessibility QA]
- STRICTLY EXCLUDED SKILLS (NEVER add to any resume or email): [List tools you do NOT know]

SETUP TASKS (DO NOT BREAK .gitignore OR COMMIT PERSONAL DATA):
1. Verify environment & requirements:
   - Check Python 3.10+, pip, git, curl, and nslookup.
   - Install dependencies from requirements.txt (`pip install -r requirements.txt`).
   - Check if the `gmail` CLI / Gmail MCP is installed and authenticated. If missing or unauthenticated, tell me the exact step to connect it and continue setting up all local files.
2. Create my git-ignored local workspace files from templates/ and Daily_Job_Hunter_Setup_Guide.md:
   - `AGENTS.md` (from `templates/AGENTS.template.md`, customized with my target band, Priority 1 ATS + custom `/careers` endpoint discovery, live HTTP 200 check, and dedup rules)
   - `profile_and_gap_analysis.md` (verified work timeline, strictly truthful skill inventory, strictly excluded tools list, callback gap analysis, and CV1-CV5 mapping)
   - `daily_search_playbook.md` (from `templates/daily_search_playbook.template.md`, customized with 90/10 Priority-1 channel strategy, tailored ATS Boolean queries, daily routine, and anti-scam rules)
   - `application_tracker.csv` (from `templates/application_tracker.template.csv`) and `application_tracker.md`
3. Author 3-5 single-column, 1-page-fit Markdown resumes in `resumes/<MyName>_CV1_<Role>_ATS.md` using `templates/resume_ATS.template.md` as structural reference, then run `python resumes/export_resumes.py` and verify every generated PDF renders to 1 page.
4. Safety verification:
   - Run `git status` and confirm NO personal files (`AGENTS.md`, `profile_and_gap_analysis.md`, `daily_search_playbook.md`, `application_tracker.*`, `resumes/*.pdf|*.docx|*_ATS.md`) appear as untracked/staged for Git.
5. Run an initial live job sweep following `Daily_Job_Hunter_Setup_Guide.md` (Section 5), verify links (`HTTP 200`) and email domains (`nslookup -type=mx`), stage Gmail drafts (NEVER auto-send), and write `daily_briefing_YYYY-MM-DD.md`.
```

---

## Using With Other AI Tools (Outside Antigravity)

The workflow and scripts work anywhere with minor tool substitutions:

| Capability | Google Antigravity IDE | Claude Code / Cursor / Gemini CLI / Codex |
|---|---|---|
| **Workspace Rules** | `AGENTS.md` | Copy rules into `CLAUDE.md`, `.cursorrules`, or `GEMINI.md` |
| **ATS Resume Export** | `python resumes/export_resumes.py` | Same (`python resumes/export_resumes.py`) |
| **Gmail Monitor & Drafts** | Built-in `gmail` plugin CLI | Connect a Gmail MCP server or Google Workspace CLI (never auto-send unattended) |
| **Scheduled Daily Sweep** | `/automation` (9:00 AM daily) | Windows Task Scheduler / macOS `launchd` / Linux `cron` invoking your CLI agent |
| **ATS Portal Pre-Fill** | Built-in `browser` subagent | Playwright MCP or manual 1-click apply from `daily_briefing_YYYY-MM-DD.md` |

---

## Repository Structure

```text
.
├── Daily_Job_Hunter_Setup_Guide.md        # Full setup guide, prompts, Boolean queries & rules
├── README.md                              # Prerequisites, human setup & AI bootstrap prompt
├── requirements.txt                       # reportlab>=4.0.0, python-docx>=1.1.0
├── .gitignore                             # Blocks personal resumes, trackers, briefings & PII
├── resumes/
│   └── export_resumes.py                  # Markdown (*_ATS.md) -> 1-page ATS PDF & DOCX exporter
└── templates/
    ├── AGENTS.template.md                 # Starter workspace rules & experience fit gate
    ├── application_tracker.template.csv   # 13-column CSV tracker header
    ├── daily_search_playbook.template.md  # Starter 90/10 ATS search & daily routine playbook
    └── resume_ATS.template.md             # Sample single-column ATS Markdown resume
```

---

## Safety & Privacy Guardrails

- **Draft-Only Unattended Mode:** Background automations only stage Gmail drafts (`gmail mutate create-draft`); outbound sends always require explicit human approval.
- **Zero-Fabrication Rule:** Never claim unverified tools from your `Strictly Excluded` list in resumes or emails.
- **DNS MX Pre-Check:** Always verify outbound domains with `nslookup -type=mx <domain> 8.8.8.8` before drafting to catch typos and dead domains.
- **Zero-Fee Anti-Scam Rule:** Reject unpaid traps or consultancies asking for registration/training fees or deposits.
- **PII Protection:** `.gitignore` prevents personal profiles, playbooks, trackers, briefings, `AGENTS.md`, filtered PDF exports, and generated `resumes/*.pdf|*.docx|*_ATS.md` from being tracked by Git.
- **Batch Follow-Up & Bounce Hygiene:** Always check `from:mailer-daemon` before and after follow-up runs, skip closed/rejected/bounced threads, and pass `--default-style ""` on `gmail mutate reply` batches to avoid unnecessary Sent-mail lookups triggering Gmail API query-cost limits (`403`).
