#!/usr/bin/env python3
"""Generate a 30-day AI product growth sprint scaffold."""

from __future__ import annotations

import argparse
from pathlib import Path
from textwrap import dedent


def split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def localization_pairs(markets: list[str], languages: list[str]) -> list[tuple[str, str]]:
    if len(markets) == len(languages):
        return list(zip(markets, languages, strict=True))
    return [(market, language) for market in markets for language in languages]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate AI product growth sprint files.")
    parser.add_argument("--product", required=True, help="Product or site name")
    parser.add_argument("--trend", default="core product demand", help="Trend, keyword, or launch angle")
    parser.add_argument("--market", default="US", help="Comma-separated markets or regions")
    parser.add_argument("--languages", default="en", help="Comma-separated language codes or names")
    parser.add_argument("--goal", default="paid subscriptions", help="Primary business goal")
    parser.add_argument("--output-dir", default="./growth-sprint", help="Directory for generated files")
    args = parser.parse_args()

    markets = split_csv(args.market)
    languages = split_csv(args.languages)
    out = Path(args.output_dir).expanduser().resolve()

    plan = f"""
    # 30-Day Growth Sprint: {args.product}

    Primary goal: {args.goal}

    Trend or launch angle: {args.trend}

    Markets: {", ".join(markets)}

    Languages: {", ".join(languages)}

    ## North Star

    Build a measurable growth loop:

    `trend/search/social exposure -> landing page -> signup -> activation -> share/replay -> payment`

    ## First 24 Hours

    1. Confirm search and social demand for `{args.trend}`.
    2. Ship one mobile-first landing page with exact-match title, H1, CTA, FAQ, and analytics.
    3. Submit the page for indexing and add it to sitemap/internal links.
    4. Publish one demo/result post on the highest-fit social channel.
    5. Track visit, start, signup, activation, share, and payment events.
    6. If completion or signup is strong, add payment or a paid deeper result the same day.

    ## Days 2-3: Social Peak and Conversion

    1. Add shareable result cards or public result pages.
    2. Publish 3-5 social posts showing real outputs, interpretations, or use cases.
    3. Patch landing page copy based on comments and search queries.
    4. Add one-tap login if saving or paid upgrade requires identity.
    5. Add payment if users request deeper results, exports, history, reports, or pro features.

    ## Days 3-7: Regional Replay

    1. Launch localized pages for: {", ".join(languages)}.
    2. Prioritize markets: {", ".join(markets)}.
    3. Keep the original trend name plus local translations on each page.
    4. Add local examples, result labels, social copy, and FAQ.
    5. Publish region-specific posts and contact local creators or group contributors.

    ## Days 8-14: SEO Cluster

    Build pages for:

    - `{args.trend} test`
    - `{args.trend} meaning`
    - `{args.trend} results`
    - `{args.trend} for [persona]`
    - `{args.trend} [market/language]`
    - `{args.trend} alternative`

    Add internal links between all related pages.

    ## Days 15-21: Distribution and Backlinks

    1. Submit to relevant directories and resource lists.
    2. Contact creators who already discuss the topic.
    3. Publish one public case study or data recap.
    4. Convert high-performing social content into evergreen SEO pages.

    ## Days 22-30: Scale or Stop

    Scale if:

    - Signup rate is above 10%.
    - Completion rate is above 40%.
    - Share rate is above 5%.
    - Paid conversion appears within 72 hours of monetization.
    - Search impressions keep rising across regions.

    Stop or narrow if:

    - Traffic is high but users do not start.
    - Completion is below 20%.
    - Localized pages get impressions but no starts.
    - Payment appears before value and hurts completion.

    ## Required Events

    - `page_view`
    - `cta_click`
    - `flow_start`
    - `signup`
    - `activation`
    - `share_click`
    - `payment_start`
    - `purchase`
    """

    experiments = "experiment_id,day,channel,asset,hypothesis,primary_metric,scale_threshold,stop_threshold,status\n"
    experiments += "EXP-001,1,SEO,trend landing page,Exact-match page can capture spike traffic,signup_rate,>10%,<3%,planned\n"
    experiments += "EXP-002,2,Social,result card,Shareable result card can drive viral loop,share_rate,>5%,<1%,planned\n"
    experiments += "EXP-003,3,Localization,regional replay pages,Adjacent markets can replay the trend,start_rate,>20%,<5%,planned\n"
    experiments += "EXP-004,4,Monetization,paid deeper result,High-intent users will pay after seeing value,purchase_rate,>1%,0%,planned\n"

    localization = "market,language,page,status,notes\n"
    for market, language in localization_pairs(markets, languages):
        slug_market = market.lower().replace(" ", "-")
        slug_lang = language.lower().replace(" ", "-")
        localization += f"{market},{language},/{slug_lang}/{slug_market}/{args.trend.lower().replace(' ', '-')}/,planned,localize examples result labels and FAQ\n"

    write(out / "growth-sprint.md", dedent(plan))
    write(out / "experiments.csv", experiments)
    write(out / "localization-matrix.csv", localization)

    print(f"Generated growth sprint files in {out}")


if __name__ == "__main__":
    main()
