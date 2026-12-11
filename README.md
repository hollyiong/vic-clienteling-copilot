# VIC Clienteling & GenAI Prompt Engine

A live web tool that generates hyper-personalised WeCom clienteling scripts
and cross-sell recommendations for luxury VIC segments — in English,
Traditional Chinese, and Simplified Chinese — with code-level compliance guardrails.

## Live demo
[Replace with your Streamlit URL after deployment]

## What it does
- Select a VIC segment (High-Frequency Leather Goods Buyer, Dormant VIP, Emerging High-Spender, Anniversary Buyer)
- Choose a seasonal campaign and preferred language
- The app retrieves the most relevant product storytelling, then renders a restrained, peer-to-peer outreach message
- Every output passes through four compliance checks: no price tokens, no discount language, length bounds, opt-out line

## Why it exists
At DFS/LVMH I ran VIC outreach manually — 1,000 personalised messages → 37 appointments → US$21K.
At 61 clienteling associates, the bottleneck was never effort; it was consistency and compliance.
This tool turns that workflow into a repeatable, auditable prompt engine.

## Modes
- **Template mode** — runs with no API key, deterministic output
- **LLM mode** — OpenAI or DeepSeek, same retrieval and guardrails

## Run locally
\`\`\`bash
pip install -r requirements.txt
streamlit run app.py
\`\`\`
