# VIC Clienteling Copilot

A quiet-luxury editorial web tool that turns a brief about one real client
into a personalised WeCom message — in English, Traditional Chinese, or
Simplified Chinese — for any Fashion or Beauty brand, any VIC segment, and
any of the 20 top CRM outreach themes.

## Live demo
https://vic-clienteling-copilot.streamlit.app/

## What it does
1. Pick a brand category (Fashion / Beauty), then a brand from a curated list.
2. Pick a VIC segment: VVIC, VIC, Core / Repeat, or Aspirational & Entry-Level.
3. Pick a CRM outreach theme (10 per category).
4. Fill in "What I Know About This Client" — trip, sizing, recent purchase, specific piece.
5. Generate. The message opens with a real detail, ties to a specific brand piece, and ends with a low-pressure next step — never a mass blast.
6. Every output passes six guardrails: no price, no discount, no exclamations, no emojis, length bounds, opt-out present.

## Why it exists
At DFS/LVMH I ran VIC outreach manually — 1,000 personalised messages → 37 appointments → US$21K.
The bottleneck was never effort; it was consistency, personalisation, and compliance.
This tool encodes that discipline as a repeatable prompt engine.

## Modes
- **Template mode** — runs offline, no API key, deterministic output
- **LLM mode** — OpenAI or DeepSeek, same client-context grounding and guardrails

## Design
Editorial luxury: alabaster palette, espresso ink, brushed-gold accent.
Cormorant Garamond for headings, Inter for body. Hairline dividers.
A mock product-discovery phone card at the top, inspired by the SS26 lookbook.

## Run locally
\`\`\`bash
pip install -r requirements.txt
streamlit run app.py
\`\`\`
