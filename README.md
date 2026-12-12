# VIC Clienteling Copilot

A quiet-luxury editorial web tool that turns a brief about one real client into
a personalised WeCom message — without an API key, and with the option to
upgrade to an LLM.

## Live demo
https://vic-clienteling-copilot.streamlit.app/

## What it does
1. Pick a brand category (Fashion / Beauty), a brand, a VIC segment, and a CRM
   outreach theme.
2. Choose a **narrative angle** or leave it on Auto — the engine picks the angle
   that matches the client context you've filled in.
3. Fill in "What I Know About This Client" — trip, size, recent purchase,
   specific piece, notes.
4. Generate. The message renders from a **modular Spintax library** — four
   modules (greeting, context hook, core message, soft CTA) joined
   deterministically per client, so the same inputs produce a stable message
   and different clients produce genuinely different letters.
5. Every output passes six guardrails: no price, no discount, no exclamations,
   no emojis, length bounds, opt-out present.

## Modes
- **Template mode** — runs offline, no API key, spintax library
- **LLM mode** — OpenAI or DeepSeek, same client context and guardrails

## Architecture
- `data/templates.json` — spintax template library (themes × angles × modules × languages)
- `src/spintax.py` — variable substitution + deterministic spintax resolution + angle selection
- `app.py` — UI, guardrails, mode switching

## Extending the library
Each theme in `data/templates.json` follows the same shape:

\`\`\`json
{
  "category": "fashion|beauty",
  "angles": [
    {
      "id": "...",
      "name": {"en": "...", "zh_hant": "...", "zh_hans": "..."},
      "trigger": {"trip": 3, "recent": 2, "piece": 1, "notes": 1, "sizing": 1},
      "greeting":      {"en": "...", "zh_hant": "...", "zh_hans": "..."},
      "context_hook":  {"en": "...", "zh_hant": "...", "zh_hans": "..."},
      "core_message":  {"en": "...", "zh_hant": "...", "zh_hans": "..."},
      "soft_cta":      {"en": "...", "zh_hant": "...", "zh_hans": "..."}
    }
  ]
}
\`\`\`

Add new themes as you go — any theme not yet in the library automatically uses
the `fallback` block, so the app never breaks.

## Run locally
\`\`\`bash
pip install -r requirements.txt
streamlit run app.py
\`\`\`
