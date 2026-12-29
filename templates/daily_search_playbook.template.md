# Daily Job Search & Callback Optimization Playbook (Template)

Copy this file to `daily_search_playbook.md` in your workspace root and replace all `[BRACKETED]` placeholders with your own details.

**Candidate:** `[YOUR_FULL_NAME]` | **Target:** `[TARGET_COMPENSATION & ROLE LEVEL, e.g., Fast Conversion / ~INR 6 LPA flexible]`  
**Target Locations:** `[CITY_1]` > `[CITY_2]` > `[CITY_3]` > `Remote` > `Relocation`  
**Availability:** `[e.g., Immediate Joiner / 0-day release / 15-day notice]`

---

## 1. High-Conversion Channel Strategy (90/10 Rule)

1. **Avoid Blind Portal Saturation:** Generic job-board "Easy Apply" listings attract hundreds of automated filters that reject early-career applicants on missing `"0-day notice"` signals or hard cutoff rules.
2. **Focus 90% on Priority 1 Official Company Career Sites & Enterprise ATS Portals:**
   - Search directly on `Workday` (`myworkdayjobs.com`), `Greenhouse`, `AshbyHQ`, `SmartRecruiters`, `Workable`, `Oracle Cloud`, `Siemens Careers`, `Lever`, `Keka Hire`, `Zoho Recruit`, `Recruitee`, and custom `/careers` endpoints.
   - Verify live `HTTP 200 OK` and inspect the full JD so experience requirements match your **Primary Target Band** (`[e.g., 0–1 Yrs, 1+ Yrs, 0–2 Yrs, Junior, Associate, Trainee]`).
3. **10% Direct Recruiter / Hiring-Manager Outreach:**
   - Only contact verified corporate emails tied to an active matching role or post, after verifying domain MX (`nslookup -type=mx <domain> 8.8.8.8`).
   - Strictly skip bulk scraped blog emails, unpaid traps, and fee-charging consultancies.

---

## 2. Daily 60-Minute Execution Routine

### Morning Block (30 mins — Highest Recruiter Open Rates)
1. **Inbox Triage, Follow-Ups & Bounce Hygiene (15 mins):**
   - Scan Gmail for interview invites, expiring assessment links, recruiter replies, and `from:mailer-daemon` bounces.
   - Send in-thread follow-ups (`3-day` / `7-day`) for un-replied applications; exclude closed, rejected, or bounced threads.
2. **Staged Draft Review & Priority-1 Portals (15 mins):**
   - Review Gmail drafts + attached 1-page PDFs staged by `/automation`, approve sends, and check `<24h–72h` niche Startup/ATS postings (`Wellfound`, `Cutshort`, direct company career feeds).

### Evening Block (30 mins — Fresh ATS Discovery)
1. **Direct ATS Boolean Discovery & Endpoint Probing (20 mins):** Run Section 3 queries and inspect direct `/careers` HTML/JSON endpoints (`keka.com`, `wday/cxs`, `hcmRestApi`, `wp-json`, `kula-job-board`).
2. **Targeted Referrals (10 mins):** Send concise connection notes referencing the exact company req ID you applied to that day.

---

## 3. Reusable Multi-Source Boolean Search Queries

Run in Google Search (`Tools -> Past 24 hours` or `Past week`):

1. **Global & Growth-Stage ATS (Greenhouse / Lever / Ashby / Rippling / SmartRecruiters):**
   ```text
   ("[ROLE_1]" OR "[ROLE_2]" OR "[CORE_SKILL]") ("0-1" OR "0-2" OR "1 year" OR "Associate" OR "Junior" OR "Trainee") ("[CITY_1]" OR "[CITY_2]" OR "Remote") (site:job-boards.greenhouse.io OR site:boards.greenhouse.io OR site:jobs.lever.co OR site:jobs.ashbyhq.com OR site:ats.rippling.com OR site:jobs.smartrecruiters.com)
   ```
2. **Regional / Startup ATS (Keka / Zoho Recruit / Freshteam / Recruitee):**
   ```text
   ("[ROLE_1]" OR "[ROLE_2]") ("Fresher" OR "0-1" OR "0-2" OR "1-2" OR "Intern") ("[CITY_1]" OR "[CITY_2]" OR "Remote") (site:keka.com/careers OR site:zohorecruit.in OR site:zohorecruit.com OR site:freshteam.com OR site:recruitee.com)
   ```
3. **Niche Differentiator Skill Search:**
   ```text
   ("[NICHE_SKILL_1]" OR "[NICHE_SKILL_2]") ("[ROLE_KEYWORD]") ("[CITY_1]" OR "Remote") -senior -lead -"5+ years" -"4+ years"
   ```

---

## 4. Hygiene & Anti-Scam Rules

- **Headline & Availability Clarity:** State your notice period (`Immediate Joiner / [X]-Day Notice`) clearly at the top of resumes and job-portal headlines.
- **Role-Matched 1-Page PDFs:** Pair each job with its matching variant (`CV1`, `CV2`, etc.); never claim tools from your `Strictly Excluded` list.
- **CSV Schema Discipline:** Keep `application_tracker.csv` clean (`13` columns; avoid unquoted commas inside Notes/Status fields).
- **Zero-Fee Rejection Policy:** Never pay registration, training, assessment, or laptop-deposit fees.
