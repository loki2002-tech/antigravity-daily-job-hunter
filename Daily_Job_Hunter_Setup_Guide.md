# Antigravity Daily Job Hunter & Auto-Outreach System — Complete Laptop Setup Guide

A repeatable AI-powered job search operating system built on **Antigravity IDE** + **Gmail Plugin** + **Browser Subagent** + **1-Page ATS PDF Generator** + **Scheduled Daily Automation (`/automation`)**.

---

## 1. What This Setup Does For You

1. **Automated 9:00 AM Daily Sweep (`/automation`):**
   - Scans your **Gmail inbox** for interview calls, assessment deadlines, portal verification links, and bounce failures.
   - Deduplicates against your **Sent Mail**, **Gmail Drafts**, and **`application_tracker.csv`** so you never email the same recruiter or company twice.
   - Searches live `<24h–72h` job postings on direct company ATS boards (`Greenhouse`, `Lever`, `Ashby`, `Rippling`, `SmartRecruiters`, `Keka`, `Zoho Recruit`, `Freshteam`, niche job feeds) and extracts verified HR/career emails.
   - Pre-checks email domains via **DNS MX (`nslookup -type=mx`)** to prevent bounces before staging drafts.
   - Stages tailored **Gmail Drafts with the matched 1-page ATS PDF resume attached** — waiting cleanly in **Gmail → Drafts** for your final review (never auto-sent unattended).
   - Writes a scannable **`daily_briefing_YYYY-MM-DD.md`** report and updates your trackers.
2. **On-Demand Interactive Workflows (Via Chat):**
   - **Targeted 1-Page ATS Resume Builder:** Exports clean single-column PDF & DOCX resumes using Python (`reportlab` + `python-docx`), enforcing strict truthfulness (zero hallucinated tools).
   - **Screenshot-to-Application:** Drop any LinkedIn/social hiring post screenshot → AI researches the company, verifies the email domain MX record (catching typos!), creates a role-custom 1-page PDF resume, and stages/sends the email.
   - **Browser Pane Form Filling:** Opens portal applications (`Greenhouse`, `Lever`, `Zoho`, `Workday`, `Keka`) in the built-in Antigravity Browser Pane, attaches your tailored resume, pre-fills answers, and pauses right at logins, CAPTCHAs, or Submit so you finish safely.
   - **Follow-Up & Interview Assistant:** Tracks 3-day/7-day follow-ups, flags urgent assessment expirations, and drafts interview prep or reschedule emails.

---

## 2. Prerequisites on the New Laptop (~15 Minutes)

### Step 2.1 — Software & Python Packages
1. Install **Google Antigravity IDE** and sign in.
2. Install **Python 3.10+** (ensure `python` and `pip` are on `PATH`).
3. Install the two libraries used for generating crisp 1-page ATS PDFs and Word DOCX resumes:
   ```bash
   pip install reportlab python-docx
   ```

### Step 2.2 — Connect the Official Gmail Plugin
1. Inside Antigravity, open **Plugins Manager** (`Plugins` / Marketplace).
2. Install/enable the **`gmail`** plugin (Google Workspace Gmail CLI plugin). *(Optional: also install **`gsheets`** if you want Google Sheets sync.)*
3. Click **Connect Account** on `gmail` and complete Google OAuth2 sign-in using your job-search Gmail account (`[YOUR_GMAIL@gmail.com]`).
4. Verify in Antigravity chat or terminal:
   ```bash
   gmail --version
   gmail readonly drafts --max 5
   ```

### Step 2.3 — Create Your Workspace Folder
Create a dedicated folder and open it as your Antigravity workspace:
- **Windows example:** `C:\Users\<YOUR_USER>\Downloads\daily-jobs\`
- **Mac/Linux example:** `~/Downloads/daily-jobs/`

Inside it, create one subfolder:
```text
daily-jobs/
|-- resumes/
|   +-- export_resumes.py
|-- profile_and_gap_analysis.md
|-- daily_search_playbook.md
|-- application_tracker.csv
|-- application_tracker.md
+-- daily_briefing_YYYY-MM-DD.md
```

---

## 3. Step 1: Initial Workspace Setup Prompt (Run Once in Chat)

Open the empty `daily-jobs` folder in Antigravity, attach your **existing resume PDF(s)** in chat, fill in the `[BRACKETED]` fields below, and send this prompt:

```text
Set up my complete Daily Job Hunter & ATS Resume system inside this workspace folder.

MY DETAILS (STRICT SOURCE OF TRUTH):
- Full Name: [YOUR_FULL_NAME]
- Email: [YOUR_GMAIL@gmail.com]
- Phone: [YOUR_PHONE_WITH_COUNTRY_CODE]
- LinkedIn / GitHub / Portfolio: [YOUR_LINKS]
- Current Location & Target Locations: [e.g., Bengaluru | Open to Hyderabad, Chennai, Remote India]
- Experience Summary: [e.g., 14 months total: 10m full-time at Company A + 4m intern at Company B]
- Notice Period / Availability: [e.g., Immediate Joiner / 0-day release / 30 days]
- Target Salary / Package: [e.g., ~INR 6 LPA / flexible]
- Target Job Titles: [e.g., Junior QA Engineer, SDET, Playwright Automation Engineer, Accessibility QA]
- STRICTLY EXCLUDED SKILLS (NEVER add to any resume or email): [e.g., REST Assured, JMeter, XPath, Kubernetes — list tools on your wish-list that you do NOT actually know]

TASKS TO EXECUTE:
1. Inspect my attached resume(s) and generate `profile_and_gap_analysis.md` documenting:
   - Verified timeline & strict truth inventory
   - Strictly excluded tools list (zero fabrication rule)
   - Callback gap analysis (notice-period framing, experience filters, ATS keywords)
   - Top 3–5 tailored resume tracks (`CV1` through `CV4/CV5`) matched to my target roles.
2. Generate `daily_search_playbook.md` (starting from `templates/daily_search_playbook.template.md` if present) tailored to your domain with:
   - 90/10 Priority-1 channel strategy (Direct Company ATS & custom `/careers` endpoints + Direct Verified HR Outreach)
   - Reusable Google Boolean queries for Workday, Greenhouse, Lever, Ashby, Rippling, SmartRecruiters, Keka, Zoho Recruit, Recruitee, and Freshteam
   - Morning (9:00 AM) + Evening (6:00 PM) routine and scam/fee-charging consultancy red flags.
3. Author 4–5 distinct, 1-page-fit single-column ATS Markdown resumes (`resumes/[YourName]_CV1_<Role>_ATS.md`, etc.) with truthful bullets and quantified impact, and export crisp PDF + DOCX binaries using `resumes/export_resumes.py` (verify every PDF renders to strictly 1 page!).
4. Initialize `application_tracker.csv` and `application_tracker.md` with columns:
   `Company,Role,Location,Work Arrangement,Employment Type,Priority Tier,Score,Application Date,Resume Version,Status,Follow-up Date,Direct Link,HR Contact`
   (Rule: Keep all unsubmitted rows as `Ready to Apply` or `Not Applied` — never mark `Applied` until actually submitted.)
5. Run an initial live sweep (`<72h` verified active openings + verified HR emails using DNS MX checks `nslookup -type=mx`), stage Gmail Drafts with the matched 1-page PDF attached (do NOT send automatically), and save `daily_briefing_TODAY.md`.
```

---

## 4. Step 2: Reusable 1-Page ATS PDF/DOCX Generator (`resumes/export_resumes.py`)

Save this exact script as **`resumes/export_resumes.py`** inside your workspace. Whenever you author or customize any `resumes/*_ATS.md` file (around `38–42` lines of concise single-column Markdown), running `python resumes/export_resumes.py` outputs matching ATS-parseable `.pdf` and `.docx` files.

```python
"""
ATS Resume Exporter: Converts authored Markdown resumes in resumes/*.md
into clean, single-column ATS-parseable DOCX and PDF binaries.
"""

import glob
import os
import re
from xml.sax.saxutils import escape

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer


NAVY = HexColor("#1B365D")
DARK = HexColor("#1E293B")
MUTED = HexColor("#475569")
RULE_COLOR = HexColor("#CBD5E1")

DOCX_NAVY = RGBColor(0x1B, 0x36, 0x5D)
DOCX_DARK = RGBColor(0x1E, 0x29, 0x3B)
DOCX_MUTED = RGBColor(0x47, 0x55, 0x69)


def strip_md_links(text: str) -> str:
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", text)


def md_inline_to_reportlab(text: str) -> str:
    pattern = r"(\[[^\]]+\]\(https?://[^)]+\)|\*\*[^*]+\*\*|`[^`]+`)"
    parts = re.split(pattern, text)
    out = []
    for part in parts:
        if not part:
            continue
        link_m = re.fullmatch(r"\[([^\]]+)\]\((https?://[^)]+)\)", part)
        if link_m:
            out.append(f'<a href="{escape(link_m.group(2))}" color="#1B365D">{escape(link_m.group(1))}</a>')
        elif part.startswith("**") and part.endswith("**"):
            inner = part[2:-2].replace("`", "")
            out.append(f"<b>{escape(inner)}</b>")
        elif part.startswith("`") and part.endswith("`"):
            out.append(escape(part[1:-1]))
        else:
            out.append(escape(part.replace("`", "")))
    return "".join(out)


def add_bottom_border(paragraph) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "1B365D")
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_docx_formatted_runs(paragraph, text: str, base_size: float = 9.0, base_color=DOCX_DARK) -> None:
    clean = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", text)
    parts = re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", clean)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2].replace("`", ""))
            run.bold = True
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
        else:
            run = paragraph.add_run(part.replace("`", ""))
        run.font.name = "Calibri"
        run.font.size = Pt(base_size)
        run.font.color.rgb = base_color


def parse_resume_lines(md_path: str) -> list[str]:
    with open(md_path, "r", encoding="utf-8") as f:
        return [line.rstrip() for line in f]


def export_pdf(lines: list[str], pdf_path: str) -> None:
    doc = SimpleDocTemplate(
        pdf_path, pagesize=LETTER,
        leftMargin=0.42 * inch, rightMargin=0.42 * inch,
        topMargin=0.33 * inch, bottomMargin=0.32 * inch,
    )
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle("NameStyle", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=14.2, leading=16, textColor=NAVY, spaceAfter=1, alignment=TA_LEFT)
    sub_style = ParagraphStyle("SubStyle", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=10.5, textColor=DARK, spaceAfter=1)
    meta_style = ParagraphStyle("MetaStyle", parent=styles["Normal"], fontName="Helvetica", fontSize=8.0, leading=10.0, textColor=MUTED, spaceAfter=1.2)
    h2_style = ParagraphStyle("H2Style", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9.2, leading=11.0, textColor=NAVY, spaceBefore=4.5, spaceAfter=1.5, keepWithNext=True)
    h3_style = ParagraphStyle("H3Style", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=10.2, textColor=DARK, spaceBefore=2.5, spaceAfter=0.5, keepWithNext=True)
    italic_meta_style = ParagraphStyle("ItalicMeta", parent=styles["Normal"], fontName="Helvetica-Oblique", fontSize=7.8, leading=9.6, textColor=MUTED, spaceAfter=1.2, keepWithNext=True)
    body_style = ParagraphStyle("BodyStyle", parent=styles["Normal"], fontName="Helvetica", fontSize=8.0, leading=10.0, textColor=DARK, spaceAfter=1.5)
    bullet_style = ParagraphStyle("BulletStyle", parent=styles["Normal"], fontName="Helvetica", fontSize=7.9, leading=9.85, textColor=DARK, leftIndent=10, firstLineIndent=-7, spaceAfter=1.3)

    story = []
    header_idx = 0
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        if s == "---":
            story.append(Spacer(1, 1))
            story.append(HRFlowable(width="100%", thickness=0.5, color=RULE_COLOR, spaceBefore=0.5, spaceAfter=2))
            continue
        if s.startswith("# "):
            story.append(Paragraph(escape(s[2:].strip()), name_style))
            header_idx = 1
            continue
        if s.startswith("## "):
            story.append(Paragraph(escape(s[3:].strip()), h2_style))
            story.append(HRFlowable(width="100%", thickness=0.65, color=NAVY, spaceBefore=0, spaceAfter=2))
            continue
        if s.startswith("### "):
            story.append(Paragraph(escape(s[4:].strip()), h3_style))
            continue
        if s.startswith("*") and s.endswith("*") and not s.startswith("**"):
            story.append(Paragraph(escape(s.strip("*")), italic_meta_style))
            continue
        if s.startswith("- "):
            story.append(Paragraph("•  " + md_inline_to_reportlab(s[2:].strip()), bullet_style))
            continue
        if header_idx == 1 and s.startswith("**"):
            story.append(Paragraph(md_inline_to_reportlab(s), sub_style))
            header_idx = 2
            continue
        if header_idx in (1, 2) and ("@gmail.com" in s or "linkedin.com" in s or "Availability:" in s):
            story.append(Paragraph(md_inline_to_reportlab(s), meta_style))
            continue
        story.append(Paragraph(md_inline_to_reportlab(s), body_style))

    doc.build(story)


def export_docx(lines: list[str], docx_path: str) -> None:
    doc = Document()
    for sec in doc.sections:
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        sec.top_margin = Inches(0.35)
        sec.bottom_margin = Inches(0.32)
        sec.left_margin = Inches(0.44)
        sec.right_margin = Inches(0.44)

    for raw in lines:
        s = raw.strip()
        if not s or s == "---":
            continue
        if s.startswith("# "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1.5)
            r = p.add_run(s[2:].strip())
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(14.5)
            r.font.color.rgb = DOCX_NAVY
            continue
        if s.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s[3:].strip())
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(9.8)
            r.font.color.rgb = DOCX_NAVY
            add_bottom_border(p)
            continue
        if s.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(0.5)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s[4:].strip())
            r.bold = True
            r.font.name = "Calibri"
            r.font.size = Pt(9.0)
            r.font.color.rgb = DOCX_DARK
            continue
        if s.startswith("*") and s.endswith("*") and not s.startswith("**"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(s.strip("*"))
            r.italic = True
            r.font.name = "Calibri"
            r.font.size = Pt(8.2)
            r.font.color.rgb = DOCX_MUTED
            continue
        if s.startswith("- "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.16)
            p.paragraph_format.first_line_indent = Inches(-0.11)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1.2)
            r = p.add_run("• ")
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.color.rgb = DOCX_DARK
            add_docx_formatted_runs(p, s[2:].strip(), 8.4, DOCX_DARK)
            continue
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.5)
        is_meta = ("@gmail.com" in s or "linkedin.com" in s or "Availability:" in s)
        clean_s = strip_md_links(s) if is_meta else s
        add_docx_formatted_runs(p, clean_s, 8.3 if is_meta else 8.5, DOCX_MUTED if is_meta else DOCX_DARK)

    doc.save(docx_path)


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    md_files = sorted(glob.glob(os.path.join(base_dir, "*_ATS.md")))
    for md in md_files:
        stem = os.path.splitext(md)[0]
        lines = parse_resume_lines(md)
        export_pdf(lines, stem + ".pdf")
        export_docx(lines, stem + ".docx")
        print(f"Exported: {os.path.basename(stem)}.pdf & .docx")


if __name__ == "__main__":
    main()
```

---

## 5. Step 3: Set Up the Daily 9:00 AM Automation (`/automation`)

In Antigravity chat inside your `daily-jobs` workspace:
1. Type **`/automation`** and hit Enter.
2. When prompted:
   - **Cadence:** `Daily`
   - **Time:** `9:00 AM` (in your timezone, e.g., `Asia/Kolkata`)
   - **Task Prompt:** Paste the customizable prompt below (replace every `[BRACKETED]` value with your actual paths, Gmail, and role keywords).
3. When Antigravity offers an **optional initial Test Run**, click **Yes / Run Once** — this records the required `agent_permissions` (`gmail readonly`, `gmail mutate create-draft`, `nslookup`, `python`, file read/write) so future 9:00 AM background runs execute smoothly.
4. Enable the automation in Antigravity's **Automations** dashboard (`Daily Job Hunter and Inbox Monitor`).

### Copy-Paste Automation Task Prompt

```text
Run [YOUR_FULL_NAME]'s daily [TARGET_DOMAIN, e.g. Software / QA / Data] job hunt, HR email outreach draft builder, and Gmail inbox monitor:

1. SETUP & CONTEXT: Read the installed Gmail plugin SKILL.md if needed, verify bare gmail CLI is active, and target [YOUR_GMAIL@gmail.com] ($env:AGY_ACCOUNT="[YOUR_GMAIL@gmail.com]" in PowerShell). Read [WORKSPACE_PATH]\profile_and_gap_analysis.md, [WORKSPACE_PATH]\daily_search_playbook.md, and [WORKSPACE_PATH]\application_tracker.csv.

2. INBOX MONITOR & DEDUP CHECK (READONLY): Search Gmail for recent messages (gmail readonly search "newer_than:2d" --max 30), recent sent outreach (gmail readonly search "in:sent newer_than:14d" --max 25), and existing drafts (gmail readonly drafts --max 25). Use gmail readonly get / get-draft on promising recruiter replies, interview invites, assessment links/reminders, portal verifications, or bounce alerts (from:mailer-daemon). Do NOT mark any row Applied unless evidence shows the candidate submitted it.

3. FRESH JOB & VERIFIED HR EMAIL DISCOVERY: Use search_web and HTTP checks against accessible ATS boards and company career/contact pages (never bypass CAPTCHAs or 403 anti-bot gates) — including Greenhouse, Lever, Ashby, Rippling, Keka, Zoho Recruit, Freshteam, and niche domain boards — to find active recently posted (24-72h) [EXPERIENCE_RANGE, e.g. 0-2 yr] [ROLE_KEYWORDS] roles prioritizing [LOCATION_PRIORITY, e.g. Bengaluru > Chennai > Hyderabad > Remote India], paired with verified HR/careers email addresses. Verify every outbound email domain with DNS MX (`nslookup -type=mx <domain> 8.8.8.8`) so non-existent domains are caught before drafting.

4. STRICT VERIFICATION & TRUTH RULES: Verify every link is live and eligible per profile_and_gap_analysis.md (never claim any tool in the Strictly Excluded list). Keep only score >=50/100; reject unpaid internships, fee-charging consultancies, expired links, duplicates, or mismatched seniority cutoffs. Deduplicate against application_tracker.csv, Sent mail, and Drafts so no company is contacted twice.

5. DAILY DRAFTS WITH TAILORED PDF ATTACHMENTS: For each newly discovered role with an MX-verified HR/careers email (up to 8 high-quality drafts per run), write a natural, concise plain-text email highlighting only verified experience and availability, save it as UTF-8 in [WORKSPACE_PATH]\_tmp_draft_body.txt via write_file (never shell redirection), create a Gmail draft via gmail mutate create-draft --to ... --subject ... --body-file "[WORKSPACE_PATH]\_tmp_draft_body.txt" --file "[WORKSPACE_PATH]\resumes\<matching_CV>.pdf" (avoiding quotes, %, and unspaced &|<> in inline --subject flags), and delete _tmp_draft_body.txt afterward. NEVER run mutate send or mutate send-draft unattended.

6. UPDATE WORKSPACE & RESPONSE FORMAT: Update application_tracker.md and application_tracker.csv (keep unsubmitted rows as Ready to Apply or Not Applied; avoid unquoted commas inside CSV fields), and write today's briefing to [WORKSPACE_PATH]\daily_briefing_YYYY-MM-DD.md. Always present newly discovered verified roles in the 7-column table format:
| # | Company & Role | Location | Score | Direct Apply Link | HR / Recruiter Contact | Attach Resume |
using clickable [Apply Here](URL) links and clickable file links to [WORKSPACE_PATH]\resumes\<CV>.pdf.
```

---

## 6. Daily & Interactive Commands Cheat Sheet (Paste Any Time in Chat)

### A. Review Inbox, Send Approved Drafts & Run 3-Day Follow-Ups
```text
Check my Gmail for any interview invites, assessments, recruiter replies, or bounces.
Run DNS MX checks on my staged drafts, send all ready job drafts that pass MX check,
and send polite in-thread 3-day follow-ups for applications with no reply after 3+ days.
Update application_tracker.csv and application_tracker.md and confirm 0 bounces.
```

### B. Multi-Tab Form Filling in Antigravity Browser Pane
```text
Open all "Ready to Apply" portal links (Greenhouse / Lever / Ashby / Zoho / Keka / Workday)
one by one in the Antigravity Browser Pane, attach the matching 1-page PDF resume from resumes/,
pre-fill all standard fields using profile_and_gap_analysis.md, and stop right before CAPTCHAs,
logins, or final Submit so I can review and click Submit myself.
```

### C. Screenshot of LinkedIn / Hiring Post → Research + Custom PDF + Email
```text
[Attach screenshot of LinkedIn / X / WhatsApp hiring post]
Research this company and role, verify the recruiter's email domain with nslookup -type=mx
(flag any typo), create a custom 1-page ATS resume PDF tailored to this exact JD using
resumes/export_resumes.py, stage/send the tailored application email with the PDF attached,
and log it in application_tracker.csv and application_tracker.md.
```

### D. Interview Prep / Assessment Audit / Reschedule Help
```text
Check my Gmail for [Company Name] interview invites or assessment details, verify who the
interviewer and company office location are, tell me which resume version I applied with,
and draft a professional reply / reschedule email for my approval.
```

---

## 7. Reusable ATS Boolean Queries (Customise `[ROLE]` & `[CITY]`)

Run in Google Search (`Tools → Past 24 hours` or `Past week`):
- **Global / Startup ATS (Greenhouse, Lever, Ashby, Rippling, SmartRecruiters):**
  ```text
  ("[ROLE_1]" OR "[ROLE_2]" OR "[SKILL_1]") ("0-1" OR "0-2" OR "1 year" OR "Associate" OR "Junior" OR "Fresher") ("[CITY_1]" OR "[CITY_2]" OR "Remote India") (site:job-boards.greenhouse.io OR site:boards.greenhouse.io OR site:jobs.lever.co OR site:jobs.ashbyhq.com OR site:ats.rippling.com OR site:jobs.smartrecruiters.com)
  ```
- **Indian Mid-Size & Startup ATS (Keka, Zoho Recruit, Freshteam):**
  ```text
  ("[ROLE_1]" OR "[ROLE_2]") ("Fresher" OR "0-1" OR "0-2" OR "1-2" OR "1-3" OR "Intern") ("[CITY_1]" OR "[CITY_2]" OR "Remote") (site:keka.com/careers OR site:zohorecruit.in OR site:zohorecruit.com OR site:freshteam.com)
  ```

---

## 8. Critical Rules & Gotchas Learned in Production

1. **Always Verify Domain MX Before Emailing (`nslookup -type=mx domain.com 8.8.8.8`):** Recruiters regularly make typos in LinkedIn posts (e.g., extra letter in company domain). MX verification catches dead domains (`NXDOMAIN`) before your email hard-bounces.
2. **Draft-Only Unattended Safety:** Never auto-send emails during background cron runs. Stage drafts with `--file <resume>.pdf`, review quickly at morning coffee, and explicitly tell Antigravity `"send them"`.
3. **Windows PowerShell Gmail CLI Quoting:** On Windows, always write multi-line email bodies to a UTF-8 file using `write_file` (never `>` / `Out-File`, which can write UTF-16) and pass `--body-file`. Avoid `"`, `%`, and unspaced `&|<>` inside inline `--subject` strings.
4. **CSV Comma Hygiene:** Never put unquoted commas inside `HR Contact` or `Status` columns of `application_tracker.csv` (use `|` or `;` or `-` instead) so spreadsheet imports and parsers stay aligned at 13 columns.
5. **100% Resume Truth Rule:** Keep your `Strictly Excluded` list updated inside `profile_and_gap_analysis.md` so every tailored PDF stays 100% honest during live technical interviews.
6. **Zero-Fee Anti-Scam Rule:** Reject any consultancy/email asking for training fees, security deposits, paid certifications, or generic `"shortlisted"` mass promo blasts.
7. **Batch Follow-Ups Without Gmail Query-Cost Limits (`--default-style ""`) & Post-Send Bounce Check:** When dispatching multiple in-thread follow-ups with `gmail mutate reply`, pass `--default-style ""` alongside `--md --body-file ... --include-history` so the CLI skips automatic Sent-mail style lookups that can trigger Gmail API `403 Total Query Cost` rate limits, exclude already closed/rejected/bounced threads, and run a final `gmail readonly search "from:mailer-daemon newer_than:6h"` check afterward.
8. **Custom `/careers` Endpoint Inspection & Experience Gate Enforcement:** Don't stop at surface search snippets when a company doesn't use a standard Greenhouse/Lever URL — probe direct `/careers`, `/career`, `/current-openings`, and `/jobs` pages for embedded JSON/ATS feeds (`*.keka.com/careers/jobdetails/*`, `wday/cxs`, `hcmRestApi`, `wp-json`, `kula-job-board`, Next.js chunks) and inspect full JD text via `curl -s -L` before listing or applying.
