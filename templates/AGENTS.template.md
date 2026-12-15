# Workspace Job Search & Application Rules (Template)

Copy this file to `AGENTS.md` in your workspace root and fill in the `[BRACKETED]` sections with your own profile details.

## 1. Priority 1 Sourcing Directive
- **ALWAYS prioritize Priority 1 Official Company Career Sites & Enterprise ATS Portals** first:
  - Workday (`*.myworkdayjobs.com` via `wday/cxs` JSON)
  - Greenhouse (`job-boards.greenhouse.io` / `boards.greenhouse.io`)
  - AshbyHQ (`jobs.ashbyhq.com`)
  - SmartRecruiters (`jobs.smartrecruiters.com`)
  - Workable (`apply.workable.com`)
  - Oracle Cloud Recruiting (`*.oraclecloud.com/hcmUI/...` via `hcmRestApi`)
  - Lever (`jobs.lever.co`), Keka Hire (`*.keka.com`), Recruitee (`*.recruitee.com`), Zoho Recruit (`*.zohorecruit.in` / `.com`)
- **NEVER rely on low-signal aggregators or bulk scraped blog emails** unless explicitly requested.

## 2. Candidate Profile & Experience Fit Gate
- **Profile:** `[YOUR_FULL_NAME]` — `[YOUR_TARGET_ROLE]` (`[YOUR_EXPERIENCE_SUMMARY]`; `[YOUR_CORE_SKILLS]`).
- **Target Band:**
  - **Primary (`Priority 1` Sweet Spot):** `[e.g., 0–2 Yrs, Associate, Junior, Trainee, Graduate, Entry-Level]`
  - **Secondary (Only if fewer than 10 primary roles exist):** `[e.g., 1–3 Yrs exact-match]`
  - **Hard Exclude:** `[e.g., 3+ Yrs, 5+ Yrs, Staff/Lead/Manager titles, unpaid internships, fee-charging consultancies]`

## 3. Mandatory Verification & Tracker Rules
1. **Live Check + Full-JD Inspection:** Verify `HTTP 200 OK` and active status before listing any job (`curl.exe -s -L` handles Workday/SmartRecruiters/Workable reliably on Windows; inspect full JD text so hidden seniority requirements are never missed).
2. **Zero Duplicates:** Cross-check normalized `Job URL` and `(Company, Role)` against `application_tracker.csv` before adding any new role.
3. **Accurate Status & ATS Resume Mapping:** Default new unsubmitted roles to `Ready to Apply` (never mark `Applied` without actual submission) and pair with the matching tailored 1-page PDF in `resumes/`.
4. **File Edit Rule:** Edit workspace files directly with `edit_file` / `write_file` (never modify project files via scripts).
