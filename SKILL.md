---
name: welvox-prospect-finder
description: Finds businesses and startups in a given niche, maps who their customers are, and identifies the right decision-makers to contact, using public web sources only. Use when the user asks to find leads, startups, target companies, their customers, or the right person to reach out to.
---

# Prospect Finder

## Inputs
Ask the user for anything missing:
- Niche or industry
- Region (optional)
- Company stage or size (optional)
- What the user sells (needed to pick the right role)

## Workflow

### 1. Find companies
- Search the web for companies in the niche. Use several different queries.
- For each one, record: name, website, what they do, stage or size, source URL.
- Aim for 10 companies unless the user asks for more.

### 2. Map their customers
- Read each company's site: customer pages, case studies, pricing, logos.
- Write who they sell to (customer type, size, industry) in one line.
- Only use what the sources actually say. If it is unclear, write "not stated".

### 3. Find the right people
- Use `references/roles.md` to pick the target role based on what the user sells.
- Search public sources only: company site, team page, public LinkedIn posts, news, podcasts.
- Record name, role, source URL. If no one is found, write "not found".

### 4. Output
Fill `templates/output.md` for each company. Sort by best fit first.

### 5. Export
After the report, also save the same data as `prospects.json` in the working folder, using this shape:

{"companies": [{"company": "", "website": "", "what_they_do": "", "stage_size": "", "fit": "", "customers": "", "customer_source": "", "contact_name": "", "contact_role": "", "contact_source": "", "outreach_angle": "", "confidence": ""}]}

Then run:

python3 scripts/export_csv.py prospects.json prospects.csv

Tell the user where the CSV was saved.
## Rules
- Never invent companies, names, roles, emails or customers.
- Every claim needs a source URL.
- Public information only. No guessing private emails, no scraping behind logins.
- Flag anything older than 12 months as possibly outdated.
- Tell the user honestly when a search came up thin.
