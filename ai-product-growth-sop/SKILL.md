---
name: ai-product-growth-sop
description: Execute AI product growth SOPs for SaaS, AI tools, utility sites, quiz/test sites, creator tools, and indie products. Use when the user asks for a growth plan, launch sprint, Product Hunt plan, SEO/content plan, trend hijacking workflow, Google indexing rush, multilingual/regional replay strategy, viral social loop, payment-window monetization, backlink plan, or a repeatable SOP to turn traffic into registrations and paid users.
---

# AI Product Growth SOP

Use this skill to turn a product, trend, or launch goal into an execution plan that moves from traffic to registration, activation, sharing, and payment.

## Operating Principle

Optimize for a paid growth flywheel, not raw traffic:

`trend/search/social exposure -> landing page -> signup -> activation -> share/replay -> payment`

Every plan must include:

- Fast shipping path: what can go live in hours.
- Conversion path: where signup, activation, and payment happen.
- Replay path: which language, region, device, platform, or timing variant can repeat the same demand.
- Measurement path: UTM, events, GSC, page indexing, signup, activation, paid conversion.
- Stop/scale rules: what data triggers expansion, rewrite, monetization, or shutdown.

## Workflow

### 1. Classify the Growth Job

Choose the primary job before planning:

- **Trend hijacking**: A keyword, meme, product, quiz, model, or social topic is spiking now.
- **Regional replay**: A trend has peaked in one market and can be localized into other regions or languages.
- **SEO compounding**: Build information, template, comparison, alternative, prompt, and tool pages.
- **Skill/template virality**: Package a repeatable workflow that users share after getting a result.
- **Launch event**: Product Hunt, directory launch, GitHub project, creator campaign, or report release.
- **Conversion repair**: Traffic exists but signup, activation, or paid conversion is weak.

Read the relevant references:

- Trend and regional replay: `references/trend-regional-replay.md`
- Full AI product growth playbook: `references/growth-playbook.md`
- Templates and operating tables: `references/templates.md`
- Detailed source SOP from the YouMind growth interview: `references/yoomind-growth-sop.md`

### 2. Define the Funnel

For every channel or page, state the expected funnel:

```text
Source:
User intent:
Landing page:
Primary CTA:
Signup event:
Activation event:
Share event:
Payment event:
Scale threshold:
Stop threshold:
```

Do not approve a plan that only says "get traffic" without conversion events.

### 3. Build the Fastest Viable Asset

For trend-driven work, prioritize speed:

- Ship a thin but useful landing page first.
- Submit indexing immediately.
- Add payment as soon as there is buyer intent.
- Add languages and regional variants while the first market is still peaking.
- Fill content depth after the page is live, not before.

For evergreen work, prioritize compounding:

- Build keyword clusters and internal links.
- Add CTA above the fold, mid-page, and at the bottom.
- Package templates or workflows as shareable assets.
- Build backlinks through directories, resource pages, GitHub, creator reviews, and Product Hunt.

### 4. Generate a Sprint Artifact

When the user wants a concrete execution doc, run:

```bash
python3 <skill-dir>/scripts/make_growth_sprint.py \
  --product "Product name" \
  --trend "trend or launch angle" \
  --market "US, Thailand, Vietnam" \
  --languages "en,th,vi" \
  --goal "paid subscriptions" \
  --output-dir ./growth-sprint
```

Then adapt the generated plan to the user's product, stack, analytics, timeline, and resources.

### 5. Apply Stop/Scale Rules

Use these first-pass thresholds unless the product already has better baselines:

- Search or social traffic with signup rate below 3%: inspect intent mismatch or page promise.
- Signup rate 5%-10%: improve CTA, proof, examples, onboarding.
- Signup rate 10%-20%: duplicate the page pattern and channel.
- Signup rate above 20%: expand languages, regions, templates, and paid conversion immediately.
- Activation below 25%: fix first-run experience, default examples, and empty states.
- Trend traffic spike with payment intent: add payment within the same day.

### 6. Produce the Final Output

For user-facing responses, return:

- A prioritized action plan.
- A 24-hour or 7-day checklist when urgency matters.
- A 30-day sprint when the product needs a repeatable operating cadence.
- Required pages/assets.
- Analytics events and success thresholds.
- Risks and what to stop doing.

Keep recommendations concrete: page types, keywords, languages, CTAs, tracking events, outreach targets, and exact next actions.

## Post-Indexing Operating Loop (After GSC/GA/Bing/Yandex/Clarity)

When webmaster + analytics setup is already completed, shift from "submission task" to weekly operating mode.  
Always hand off this three-track loop:

- **Track A: Continuous content**
  - Ship demand-led pages weekly: alternatives, use-cases, comparisons, templates, examples, FAQ/support pages.
  - For each new page: canonical 200, in sitemap, internal links, and clear CTA.
  - Trigger sitemap + IndexNow after publish.
- **Track B: Conversion optimization**
  - Separate visibility metrics (`indexing/impressions/CTR`) from business metrics (`signup/activation/purchase`).
  - Use GA4 + Clarity weekly:
    - high-impression low-CTR pages => rewrite title/description/intro intent match,
    - high-entry low-conversion pages => fix above-the-fold CTA, proof blocks, form friction.
  - Keep a controlled experiment queue instead of random edits.
- **Track C: Stable backlinks**
  - Run a weekly backlink queue from relevant sources (directories, resource pages, communities, partner pages).
  - Record source, target URL, anchor intent, status, live date.
  - Avoid spammy bulk links during early indexing stabilization.

Default cadence:

- Weekly: 1 technical check + 2-5 pages + 5-20 backlinks + 1-2 conversion fixes.
- Biweekly: GSC query-intent review + GA4/Clarity funnel review.
- Monthly: summarize what improved indexing, what improved conversion, and what to stop.

## Skill Routing: When To Use local-seo-growth

Use `ai-product-growth-sop` as the default for product-level growth systems and launch loops.  
Switch to `local-seo-growth` when the request is primarily about local business SEO operations, including:

- Google Business Profile optimization and local pack visibility.
- Service-area/city pages for local intent.
- Review mining/reply systems for local conversion.
- Citation consistency and local entity cleanup.

If both are needed:

- Use `ai-product-growth-sop` for top-level growth plan and operating cadence.
- Pull `local-seo-growth` deliverables for the local SEO execution slice only.
