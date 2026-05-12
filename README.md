# AI Product Growth SOP Skill

Reusable Codex skill for turning AI product, SaaS, utility-site, quiz/test, and indie-tool growth ideas into executable SOPs.

The skill covers:

- Trend hijacking and Google indexing rushes.
- Regional and multilingual replay of viral demand.
- SEO page clusters and backlinks.
- Skill/template virality.
- Product Hunt and launch events.
- Signup, activation, sharing, and payment conversion.
- Post-indexing operating loops: continuous content, conversion optimization, and stable backlinks.

## Works With local-seo-growth

Use this skill for product-level growth systems.  
Use `local-seo-growth` for local business execution details (GBP, citations, service-area pages, review systems).

Recommended split:

- `ai-product-growth-sop`: strategy, sprint cadence, growth flywheel, scale/stop rules.
- `local-seo-growth`: local SEO audits, local page briefs, GBP and citation operations.

## Install

Clone this repository, then copy or symlink the skill folder:

```bash
git clone https://github.com/kenchikuliu/ai-product-growth-sop-skill.git
ln -s "$PWD/ai-product-growth-sop-skill/ai-product-growth-sop" "$HOME/.codex/skills/ai-product-growth-sop"
```

## Use

Ask Codex:

```text
Use $ai-product-growth-sop to build a 30-day growth plan for my AI product.
```

Or:

```text
Use $ai-product-growth-sop for a trend hijacking plan. The trend is SBTI, target markets are Thailand and Vietnam, languages are th and vi, and the goal is paid test reports.
```

## Included Script

```bash
python3 ai-product-growth-sop/scripts/make_growth_sprint.py \
  --product "My Product" \
  --trend "SBTI" \
  --market "Thailand,Vietnam" \
  --languages "th,vi" \
  --goal "paid test reports" \
  --output-dir ./growth-sprint
```

This generates a 30-day sprint, experiment backlog, and localization matrix.
