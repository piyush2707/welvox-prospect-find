# welvox-prospect-finder

A Claude Code skill that finds companies in a niche, works out who their customers are, and tells you who to contact at each one. Every claim in the report comes with a source link.

## About

Prospecting usually looks like this: ten open tabs, a half-filled spreadsheet, and a lot of guessing about who the right person is. Most of that time goes into digging, not thinking.

This skill does the digging. You tell it your niche and what you sell. It searches the public web, builds a short profile of each company, and picks the role most likely to care about your offer. At the end you get a clean report and a CSV.

It was built by Welvox as part of a growing set of open-source agent skills. The goal is simple: small, honest tools that do one job well and don't make things up.

## What it does

1. Finds startups and businesses that match your niche and region
2. Reads their sites to work out who their customers are
3. Picks the right role to contact based on what you sell
4. Looks for that person in public sources
5. Writes a report sorted by best fit
6. Exports everything to a CSV for Excel or Google Sheets

## Install

Copy the folder into your Claude Code skills directory.

For all projects:

```
~/.claude/skills/welvox-prospect-finder/
```

For one project only:

```
.claude/skills/welvox-prospect-finder/
```

Or clone it straight in:

```
git clone https://github.com/<your-username>/welvox-prospect-finder ~/.claude/skills/welvox-prospect-finder
```

Python 3 is needed for the CSV export. It uses only the standard library, so there is nothing else to install.

## Usage

Ask in plain language:

```
Find 10 AI startups in India that sell to e-commerce brands
and tell me who to contact. I sell AI automation.
```

If something is missing, it will ask. It needs:

- **Niche or industry**
- **Region** (optional)
- **Company stage or size** (optional)
- **What you sell**, so it can pick the right role

More examples:

```
Find 15 SaaS companies in Europe with under 50 people that sell to
recruiters. I sell website design.
```

```
Find fintech startups in Singapore and show me who their customers
are. I sell developer tools.
```

## What you get

**A report** with one section per company:

- What they do and their stage or size
- Fit score with a one-line reason
- Who their customers are, with a source
- The right person to contact: name, role, and source
- A short outreach angle based on something real from their site or news
- A confidence rating, plus a note on anything thin or outdated

**A summary table** at the end, and a **Gaps** list showing what the search could not find, so you know what to check by hand.

**A CSV** (`prospects.csv`) with the same data, ready to open in Excel or Sheets.

## How it works

```
Your niche + offer
       |
       v
 Find companies  ->  Map their customers  ->  Pick the right role
       |
       v
 Search public sources for the person
       |
       v
 Report (markdown)  +  prospects.json  ->  prospects.csv
```

The role is chosen from `references/roles.md`, which maps what you sell to who usually buys it. For companies under about 20 people, it defaults to the founder.

## Project structure

```
welvox-prospect-finder/
├── SKILL.md                # the workflow Claude follows
├── references/
│   └── roles.md            # which role to target for what you sell
├── templates/
│   └── output.md           # the report format
├── scripts/
│   └── export_csv.py       # turns the JSON data into a CSV
└── README.md
```

## Rules it follows

- Public sources only
- Every claim has a source URL
- No invented companies, names, roles, emails, or customers
- If something can't be found, it says "not found"
- Anything older than 12 months is flagged as possibly outdated
- It tells you honestly when a search came up thin

## Limits

- Results depend on what is publicly available and what web search returns
- Very small or new companies often have little public information
- Company pages change, so always check the source link before you reach out
- Named contacts are only as current as the page they came from
- It does not find private emails or phone numbers, and it should not be used to

## Responsible use

This tool is for research. Use it to find the right people and write relevant, honest outreach.

- Follow the laws that apply to you, including email and data protection rules in your region
- Respect each website's terms
- Give people an easy way to opt out
- Don't use it for spam, harassment, or scraping behind logins

## Customize it

- **Roles:** edit `references/roles.md` to add your own offers and target titles
- **Report format:** edit `templates/output.md` to change what each company section includes
- **Number of results:** change the default in `SKILL.md`, or just ask for more in your prompt
- **CSV columns:** edit the `FIELDS` list in `scripts/export_csv.py`

## Contributing

Found a case where it picks the wrong role or misses an obvious company? Open an issue and include the prompt you used. Improvements to `references/roles.md` are especially welcome.

## Roadmap

- Duplicate detection across runs
- Support for saving results straight to Google Sheets
- More role mappings for niche industries

## License

MIT

Built by Piyush.
