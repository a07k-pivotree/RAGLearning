# fetch_docs.py
# Theme: order lifecycle / orchestration in Fluent Commerce (public docs only)
import os
import re

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

URLS = [
    "https://docs.fluentcommerce.com/essential-knowledge/orchestration-audit-events",
    "https://docs.fluentcommerce.com/essential-knowledge/workflows-and-workflow-builder",
    "https://docs.fluentcommerce.com/essential-knowledge/what-are-fluent-oms-entities-entity",
    "https://docs.fluentcommerce.com/essential-knowledge/order-workflow-templates-overview",
    "https://docs.fluentcommerce.com/building-blocks/createfulfilment",
    "https://docs.fluentcommerce.com/essential-knowledge/workflow-naming-convention",
    "https://docs.fluentcommerce.com/essential-knowledge/order-management-experience-omx",
    "https://docs.fluentcommerce.com/by-type/create-an-empty-workflow",
    "https://docs.fluentcommerce.com/by-type/glossary_term/orchestration-event",
    "https://docs.fluentcommerce.com/by-type/glossary_term/ruleset",
    "https://docs.fluentcommerce.com/by-type/glossary_term/cross-workflow-event",
    "https://docs.fluentcommerce.com/building-blocks/inventory-catalogue-workflow-template",
    "https://docs.fluentcommerce.com/by-type/add-a-new-order-and-fulfillment-type-to-fluent-store",
]

os.makedirs("data", exist_ok=True)

for i, url in enumerate(URLS, 1):
    try:
        resp = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
        resp.raise_for_status()
    except requests.RequestException as e:
        print(f"FAILED doc_{i:02d}: {url} ({e})")
        continue
    soup = BeautifulSoup(resp.text, "html.parser")
    main = soup.find("main") or soup.body
    # drop non-content elements before converting
    for tag in main.find_all(["script", "style", "nav", "footer", "aside", "form", "img"]):
        tag.decompose()
    text = md(str(main), heading_style="ATX").strip()
    # skip pages hidden behind a login wall
    if "Sign in with your business email" in text:
        print(f"SKIPPED doc_{i:02d}: login required ({url})")
        continue
    # drop the site header/menu that comes before the page title
    start = text.find("\n# ")
    if start != -1:
        text = text[start:].strip()
    # remove only the author/contributors block (content can follow it on long pages)
    text = re.sub(
        r"\n### \[[^\]]+\]\(https://docs\.fluentcommerce\.com/author/[^)]*\)"
        r"(\s*\n#####\s*Contributors:\s*\n+[^\n]*)?",
        "\n",
        text,
    )
    # drop trailing "Explore This Category" navigation link
    text = re.sub(r"\[Explore This Category\]\([^)]*\)\s*$", "", text).strip()
    with open(f"data/doc_{i:02d}.md", "w", encoding="utf-8") as f:
        f.write(f"SOURCE: {url}\n\n{text}")
    print(f"saved doc_{i:02d}.md  ({len(text)} chars)")
