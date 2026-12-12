# app.py — VIC Clienteling Copilot (Editorial Luxury + Rule-Based Personalization Engine)
# Template mode now behaves like a small expert system, not a mail-merge.
import re
import hashlib
import streamlit as st

st.set_page_config(page_title="VIC Clienteling Copilot", page_icon="◆", layout="wide")

# ---------- Constants (unchanged) ----------
FASHION_THEMES = [
    "Private Collection Previews & Early Access", "Dedicated Client Advisor Introductions",
    "Bespoke & Made-to-Order Invitations", "VIP Salon & Trunk Show Invitations",
    "Wardrobe Curation & Styling Follow-Ups", "Aftercare, Restoration & Longevity Services",
    "High-Touch Milestone & Birthday Recognition", "Heritage & Craftsmanship Storytelling",
    "Discreet Restock & Wishlist Alerts", "Traveling & Destination Concierge Outreach",
]
BEAUTY_THEMES = [
    "Predictive Replenishment & Routine Continuity", "Private Masterclasses & Facialist Consultations",
    "Bespoke Engraving & Fragrance Monogramming", "Sensory Storytelling & Ingredient Provenance",
    "Deluxe Miniature & Discovery Gifting", "Seasonal Regimen Transitions",
    "VIP Counter & Spa Suite Invitations", "Refillable Packaging & Sustainability Milestones",
    "Limited-Edition & Vault Releases", "Post-Treatment & Aesthetic Recovery Care",
]
FASHION_BRANDS = [
    "Hermès", "Louis Vuitton", "Chanel", "Dior", "Gucci", "Prada",
    "Saint Laurent", "Burberry", "Fendi", "Balenciaga", "Celine",
    "Bottega Veneta", "Loewe", "Givenchy", "Valentino", "Versace",
    "Giorgio Armani", "Alexander McQueen", "Moncler", "Brunello Cucinelli",
    "Balmain", "Dolce & Gabbana", "Tom Ford", "Cartier", "Rolex",
    "Ralph Lauren", "Calvin Klein", "Tommy Hilfiger", "Coach", "Chloé",
    "Alaïa", "Acne Studios", "Comme des Garçons", "Carolina Herrera",
    "Ferragamo", "Tod's", "Longchamp", "Dsquared2",
]
BEAUTY_BRANDS = [
    "Estée Lauder", "La Mer", "SkinCeuticals", "CeraVe", "Clinique",
    "Olay", "Neutrogena", "NIVEA", "Cetaphil", "Aveeno", "Vaseline",
    "Drunk Elephant", "Augustinus Bader", "La Prairie", "Shiseido",
    "SK-II", "LANEIGE", "Sulwhasoo", "M.A.C Cosmetics", "NARS",
    "Charlotte Tilbury", "Fenty Beauty", "Rare Beauty", "YSL Beauty",
    "Dior Beauty", "Chanel Beauty", "Armani Beauty", "Bobbi Brown",
    "Lancôme", "Huda Beauty", "Anastasia Beverly Hills", "Laura Mercier",
    "Innisfree", "The Body Shop", "Bath & Body Works", "Diptyque",
    "Prada Beauty", "K18", "Living Proof", "Too Faced", "Smashbox",
    "Morphe", "KIKO MILANO", "Rimmel", "essence", "Aquaphor",
    "Jergens", "Gold Bond", "Victoria Beckham Beauty", "Westman Atelier",
    "Valmont", "Tata Harper",
]
SEGMENTS = {
    "VVIC (Very Very Important Client)": {"tone": "private, concierge-level, first-name"},
    "VIC (Very Important Client)": {"tone": "warm, specific, anticipatory"},
    "Core / Repeat Client": {"tone": "familiar, considerate, relationship-led"},
    "Aspirational & Entry-Level": {"tone": "welcoming, curious, discovery-focused"},
}
LANGS = {"English": "en", "繁體中文": "zh_hant", "简体中文": "zh_hans"}

# ---------- Deterministic variant selection ----------
def _hash(*parts):
    return int(hashlib.md5("|".join(str(p) for p in parts).encode("utf-8")).hexdigest(), 16)

def pick(pool, *seed_parts):
    return pool[_hash(*seed_parts) % len(pool)]

# ---------- Piece inference (no fake SKUs — only category phrases) ----------
def infer_piece(category, brand, theme):
    if category == "Fashion":
        if any(k in theme for k in ("Salon", "Trunk Show")):
            return f"the {brand} salon pieces this season"
        if any(k in theme for k in ("Wardrobe", "Styling")):
            return "a small edit built around pieces you already wear"
        if any(k in theme for k in ("Bespoke", "Made-to-Order")):
            return "the made-to-order atelier"
        if any(k in theme for k in ("Heritage", "Craftsmanship")):
            return "the piece with the archive story behind it"
        if any(k in theme for k in ("Restock", "Wishlist")):
            return "the piece back from the archive"
        if any(k in theme for k in ("Travel", "Destination")):
            return "a few pieces that travel well"
        if any(k in theme for k in ("Aftercare", "Restoration")):
            return "the aftercare programme"
        if any(k in theme for k in ("Milestone", "Birthday")):
            return "the anniversary pieces"
        return f"the new {brand} arrivals this week"
    if any(k in theme for k in ("Replenishment", "Routine")):
        return "your routine refills"
    if any(k in theme for k in ("Masterclass", "Facialist")):
        return "the seasonal masterclass"
    if any(k in theme for k in ("Engraving", "Monogramming")):
        return "the engraving service this season"
    if any(k in theme for k in ("Sensory", "Ingredient")):
        return "the new ingredient story"
    if any(k in theme for k in ("Discovery", "Miniature")):
        return "the discovery set"
    if any(k in theme for k in ("Seasonal", "Regimen")):
        return "the seasonal regimen update"
    if any(k in theme for k in ("Counter", "Spa")):
        return "the new treatment suite"
    if any(k in theme for k in ("Refillable", "Sustainability")):
        return "the refill programme"
    if any(k in theme for k in ("Limited", "Vault")):
        return "the vault release"
    if any(k in theme for k in ("Post-Treatment", "Aesthetic")):
        return "the post-treatment care"
    return f"the new {brand} arrivals this week"

# ---------- Opening variants per angle ----------
OPENERS = {
    "trip": {
        "en": [
            "I hope {trip} is coming together just the way you want it to.",
            "With {trip} on the horizon, I wanted to write before your calendar fills up.",
            "I've been thinking about your {trip}.",
            "As {trip} approaches, one small thing came to mind for you.",
        ],
        "zh_hant": [
            "希望 {trip} 一切已按您的心意安排妥當。",
            "隨著 {trip} 臨近，趁您的日程還沒排滿，我想先寫幾句。",
            "我一直記掛著您的 {trip}。",
            "{trip} 將近，我有一件小事想在您出發前先說。",
        ],
        "zh_hans": [
            "希望 {trip} 一切已按您的心意安排妥当。",
            "随着 {trip} 临近，趁您的日程还没排满，我想先写几句。",
            "我一直记挂着您的 {trip}。",
            "{trip} 将近，我有一件小事想在您出发前先说。",
        ],
    },
    "recent": {
        "en": [
            "I was looking at your {recent} again last week — it still feels so right on you.",
            "Your {recent} has stayed on my mind — it's become part of how I picture your wardrobe.",
            "I still remember the day we chose your {recent}.",
        ],
        "zh_hant": [
            "上週又想起您的 {recent}——它仍然是我最喜歡的選擇之一。",
            "您的 {recent} 一直在我心上——它已成為我對您衣櫥印象的一部分。",
            "我仍然記得我們一起挑選 {recent} 的那一天。",
        ],
        "zh_hans": [
            "上周又想起您的 {recent}——它仍然是我最喜欢的选择之一。",
            "您的 {recent} 一直在我心上——它已成为我对您衣橱印象的一部分。",
            "我仍然记得我们一起挑选 {recent} 的那一天。",
        ],
    },
    "piece": {
        "en": [
            "When {piece} arrived at the boutique, you were the first person I thought of.",
            "{piece} came in this week, and I wanted you to see it before anyone else.",
            "I set {piece} aside before it went anywhere else.",
            "There's something about {piece} that felt like you the moment it arrived.",
        ],
        "zh_hant": [
            "{piece} 到店那天，我第一個想到的就是您。",
            "{piece} 這週到了，我想讓您第一個看到它。",
            "在它被放到陳列架之前，我已為您把 {piece} 留了下來。",
            "{piece} 到來的那一刻，我總覺得它像您。",
        ],
        "zh_hans": [
            "{piece} 到店那天，我第一个想到的就是您。",
            "{piece} 这周到了，我想让您第一个看到它。",
            "在它被放到陈列架之前，我已为您把 {piece} 留了下来。",
            "{piece} 到来的那一刻，我总觉得它像您。",
        ],
    },
    "notes": {
        "en": [
            "You mentioned {notes} last time — that's stayed with me.",
            "I've kept what you told me about {notes} close.",
            "What you said about {notes} has been on my mind.",
        ],
        "zh_hant": [
            "上次您提到 {notes}——我一直放在心上。",
            "您告訴我有關 {notes} 的事，我記得很清楚。",
            "您提到 {notes}，這些天我一直惦記著。",
        ],
        "zh_hans": [
            "上次您提到 {notes}——我一直放在心上。",
            "您告诉我有关于 {notes} 的事，我记得很清楚。",
            "您提到 {notes}，这些天我一直惦记着。",
        ],
    },
    "generic": {
        "en": [
            "I was thinking of you when this came in.",
            "A small note — this felt like you.",
            "You crossed my mind the moment this arrived.",
        ],
        "zh_hant": [
            "這件作品到店時，我想到您。",
            "簡短寫幾句——總覺得這很適合您。",
            "它到來的那一刻，您就浮現在我心裡。",
        ],
        "zh_hans": [
            "这件作品到店时，我想到您。",
            "简短写几句——总觉得这很适合您。",
            "它到来的那一刻，您就浮现在我心裡。",
        ],
    },
}

# ---------- Bridge variants ----------
BRIDGES = {
    "en": [
        "{brand}'s {piece} has just arrived, and I thought of you immediately.",
        "{brand} has opened {theme_short} to a small list this week — {piece} sits at the centre of it.",
        "{brand}'s {piece} came in today; it's the most quietly confident thing we've had all season.",
        "As {brand} opens {theme_short}, I'd like you to see {piece} first.",
        "{piece} from {brand} is now in the {category_lc} room — and it's the piece I keep returning to.",
    ],
    "zh_hant": [
        "{brand} 的 {piece} 剛到店，我立刻想到您。",
        "{brand} 本週以小範圍方式開放 {theme_short}——{piece} 正是當中的核心。",
        "{brand} 的 {piece} 今天到店，是今季最低調而有把握的一件。",
        "趁 {brand} 展開 {theme_short}，我想讓您先看到 {piece}。",
        "{brand} 的 {piece} 現已進入 {category_lc} 展間——是我一直回味的那一件。",
    ],
    "zh_hans": [
        "{brand} 的 {piece} 刚到店，我立刻想到您。",
        "{brand} 本周以小范围方式开放 {theme_short}——{piece} 正是其中的核心。",
        "{brand} 的 {piece} 今天到店，是今季最低调而有把握的一件。",
        "趁 {brand} 展开 {theme_short}，我想让您先看到 {piece}。",
        "{brand} 的 {piece} 现已进入 {category_lc} 展间——是我一直回味的那一件。",
    ],
}

# ---------- Weaving variants (sizing) ----------
WEAVES = {
    "sizing": {
        "en": [
            "Knowing you prefer {sizing}, I've already checked the fit sheet and put one aside.",
            "{sizing} in this silhouette is exactly what I pictured on you.",
            "I kept your {sizing} in mind as I set this piece aside.",
        ],
        "zh_hant": [
            "考慮到您偏好 {sizing}，我已核對尺碼表並為您預留了一件。",
            "{sizing} 在這個剪裁上，正正是我想像中您的樣子。",
            "為您保留這件作品時，我一直記著您的 {sizing}。",
        ],
        "zh_hans": [
            "考虑到您偏好 {sizing}，我已核对尺码表并为您预留了一件。",
            "{sizing} 在这个剪裁上，正正是我想象中您的样子。",
            "为您保留这件作品时，我一直记着您的 {sizing}。",
        ],
    },
}

# ---------- CTA variants per segment per language ----------
CTAS = {
    "VVIC (Very Very Important Client)": {
        "en": [
            "If it's useful, I'll hold it privately for you — no need to reply today, and no rush on my end.",
            "If you'd like, I'll keep it off the floor until I hear from you.",
            "If the timing works, I'll set it aside in your name — reply whenever suits.",
        ],
        "zh_hant": [
            "如合用，我會私下為您保留——今天不必回覆，我這邊也不急。",
            "如您願意，我會把它留在後場、直到收到您的回覆。",
            "如時間合適，我會以您的名義預留——您方便時再回覆即可。",
        ],
        "zh_hans": [
            "如合用，我会私下为您保留——今天不必回复，我这边也不急。",
            "如您愿意，我会把它留在后场、直到收到您的回复。",
            "如时间合适，我会以您的名义预留——您方便时再回复即可。",
        ],
    },
    "VIC (Very Important Client)": {
        "en": [
            "If it feels right, tell me a day that suits and I'll set it aside.",
            "Happy to send one more photograph before you decide.",
            "If it helps, I can hold it for a few days.",
        ],
        "zh_hant": [
            "如合適，告訴我一個方便的日子，我會為您預留。",
            "如您願意，我可再寄一張照片供您決定。",
            "如有需要，我可為您保留數天。",
        ],
        "zh_hans": [
            "如合适，告诉我一个方便的日子，我会为您预留。",
            "如您愿意，我可再寄一张照片供您决定。",
            "如有需要，我可为您保留数天。",
        ],
    },
    "Core / Repeat Client": {
        "en": [
            "Let me know if you'd like a closer look — happy to send more detail or hold it a few days.",
            "If you're curious, I can send a short video.",
            "If it's interesting, I'll keep it aside until Thursday.",
        ],
        "zh_hant": [
            "如想看更清楚，告訴我——我可以再寄細節，或為您保留數天。",
            "如您好奇，我可以寄一段短片。",
            "如有興趣，我可保留至週四。",
        ],
        "zh_hans": [
            "如想看更清楚，告诉我——我可以再寄细节，或为您保留数天。",
            "如您好奇，我可以寄一段短片。",
            "如有兴趣，我可保留至周四。",
        ],
    },
    "Aspirational & Entry-Level": {
        "en": [
            "If you'd like to see it in person, I'd be glad to walk you through it whenever suits.",
            "No obligation — just tell me if you'd like to try it on.",
            "If you're curious, I'll be glad to show you next time you're in.",
        ],
        "zh_hant": [
            "如想親眼看看，我很樂意為您介紹——您方便就好。",
            "沒有任何義務——只是想看的話，告訴我即可。",
            "如您好奇，下次到店時我很樂意為您展示。",
        ],
        "zh_hans": [
            "如想亲眼看看，我很乐意为您介绍——您方便就好。",
            "没有任何义务——只是想看的话，告诉我即可。",
            "如您好奇，下次到店时我很乐意为您展示。",
        ],
    },
}

# ---------- Opt-out variants ----------
OPTOUTS = {
    "en": [
        "If you'd rather not receive these notes, just tell me — I'll adjust without a second thought.",
        "Should you prefer fewer messages, say the word and I'll change how I reach you.",
        "If these notes aren't useful, tell me and I'll stop — no explanation needed.",
    ],
    "zh_hant": [
        "如您不欲接收這類訊息，告訴我一聲——我會立即為您調整。",
        "如您希望減少訊息往來，一句話便可，我會調整聯絡方式。",
        "如這些訊息對您沒有幫助，告訴我即可，我會停止——不需解釋。",
    ],
    "zh_hans": [
        "如您不愿接收这类信息，告诉我一声——我会立即为您调整。",
        "如您希望减少信息往来，一句话便可，我会调整联络方式。",
        "如这些信息对您没有帮助，告诉我即可，我会停止——不需解释。",
    ],
}

# ---------- Piece article handling ----------
def _article(phrase, lang):
    if not phrase:
        return phrase
    if lang == "en":
        low = phrase.lower()
        if low.startswith(("the ", "a ", "an ")):
            return phrase
        if any(w in low for w in ("pieces", "arrivals", "atelier", "programme", "service", "set", "release", "suite", "refills", "collection")):
            return phrase
        return "the " + phrase
    return phrase

# ---------- Angle selection ----------
def _pick_angle(trip, sizing, piece, recent, notes):
    if notes:
        return "notes"
    if trip and piece:
        return "trip"
    if trip:
        return "trip"
    if recent and piece:
        return "recent"
    if recent:
        return "recent"
    if piece:
        return "piece"
    if sizing:
        return "generic"
    return "generic"

# ---------- The rule-based composer ----------
def build_template(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes):
    angle = _pick_angle(trip, sizing, piece, recent, notes)
    inferred = piece if piece else infer_piece(category, brand, theme)
    piece_phrase = _article(inferred, lang_key) if lang_key == "en" else inferred
    theme_short = theme.split(" & ")[0].split(":")[0]
    category_lc = category.lower()

    seed = (brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes, angle)

    # 1) Opener
    opener_pool = OPENERS[angle][lang_key]
    opener_tpl = pick(opener_pool, *seed, "opener")
    opener = opener_tpl.format(trip=trip or "", recent=recent or "", piece=piece_phrase, notes=notes or "")

    # 2) Bridge — skip if angle is "piece" (opener already introduces it)
    if angle == "piece":
        bridge = ""
    else:
        bridge_tpl = pick(BRIDGES[lang_key], *seed, "bridge")
        bridge = bridge_tpl.format(brand=brand, piece=piece_phrase, theme_short=theme_short, category_lc=category_lc)

    # 3) Weave — sizing detail, natural connection
    weave = ""
    if sizing:
        weave_tpl = pick(WEAVES["sizing"][lang_key], *seed, "weave")
        weave = weave_tpl.format(sizing=sizing)

    # 4) CTA
    cta = pick(CTAS[segment][lang_key], *seed, "cta")

    # 5) Opt-out
    optout = pick(OPTOUTS[lang_key], *seed, "optout")

    parts = [p for p in (opener, bridge, weave, cta, optout) if p]
    return "\n\n".join(parts)

# ---------- LLM builder (unchanged in spirit) ----------
def build_llm(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes, api_key, provider):
    from openai import OpenAI
    base = "https://api.deepseek.com" if provider == "DeepSeek" else None
    client = OpenAI(api_key=api_key, base_url=base)
    model = "deepseek-chat" if provider == "DeepSeek" else "gpt-4o-mini"
    lang_name = {"en": "English", "zh_hant": "Traditional Chinese (HK/Macau register)", "zh_hans": "Simplified Chinese"}[lang_key]
    prompt = f"""You are a senior client advisor at {brand}, writing a personal WeCom message to ONE real client.

WRITE TO ONE PERSON, NOT A LIST. This should read like a note to a friend who happens to love {brand}.

SEGMENT: {segment} — tone: {SEGMENTS[segment]['tone']}

WHAT YOU KNOW
- Trip/event: {trip or '(none)'}
- Size/fit/preference: {sizing or '(none)'}
- Piece/drop: {piece or '(infer a plausible one)'}
- Recent purchase: {recent or '(none)'}
- Other: {notes or '(none)'}

THEME: "{theme}"

DO THREE THINGS
1. Open with one specific detail from the client context — natural, never forced.
2. Connect to a specific {brand} item/drop for this theme.
3. Close with one easy, low-pressure next step.

HARD RULES
- 60–150 words (80–200 CJK chars).
- No price, discount, promotion, availability.
- No exclamation marks, emojis, superlatives.
- Never start with "Dear Valued Client".
- End with a soft opt-out line.
- Write in {lang_name}.
Return only the message body."""
    resp = client.chat.completions.create(
        model=model, temperature=0.6,
        messages=[{"role": "system", "content": "You write restrained, personal luxury clienteling messages."},
                  {"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content.strip()

# ---------- Guardrails (unchanged) ----------
def guardrails(text, lang_key):
    issues = []
    if re.search(r"[$€¥£]\s?\d|\b\d{2,3},\d{3}\b", text): issues.append("Price/currency token detected")
    if re.search(r"(discount|sale|% off|折扣|優惠|优惠|促銷|促销)", text, re.I): issues.append("Discount language detected")
    if re.search(r"[!！]", text): issues.append("Exclamation mark found")
    if re.search(r"[\U0001F300-\U0001FAFF]", text): issues.append("Emoji found")
    if not re.search(r"(prefer not|let me know|please tell me|請告知|请告知|不欲接收|不愿接收|告訴我|告诉我|adjust|調整|调整)", text, re.I): issues.append("Opt-out missing")
    cjk = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    if cjk > len(text) / 3:
        if not (60 <= len(text) <= 500): issues.append(f"Length {len(text)} outside [60,500] CJK")
    else:
        w = len(text.split())
        if not (40 <= w <= 200): issues.append(f"Length {w} words outside [40,200]")
    return issues

# ---------- UI (unchanged) ----------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Inter:wght@300;400;500&display=swap');
.stApp { background: #F5F1EA; color: #221E1A; font-family: 'Inter', sans-serif; font-weight: 300; }
h1, h2, h3 { font-family: 'Cormorant Garamond', serif !important; font-weight: 500 !important; color: #221E1A; }
.main-title { font-size: 3.4rem !important; line-height: 1.1 !important; margin: 0.5rem 0 0.3rem !important; }
.main-subtitle { font-size: 0.95rem; color: rgba(34,30,26,0.55); margin: 0 0 2rem; letter-spacing: 0.02em; }
.section-title { font-size: 1.6rem !important; margin: 2rem 0 0.4rem !important; }
.section-hint { font-size: 0.85rem; color: rgba(34,30,26,0.55); margin: 0 0 1.2rem; font-style: italic; }
.hero-surface { background: radial-gradient(circle at 20% 30%, #EDE5D8 0%, #E5DCCC 55%, #DCD1BD 100%); padding: 56px 24px; margin: 0 0 2rem; position: relative; border: 1px solid rgba(34,30,26,0.06); }
.hero-phone { background: #FBF8F2; max-width: 340px; margin: 0 auto; padding: 26px 22px 30px; box-shadow: 0 40px 80px rgba(34,30,26,0.14); border: 1px solid rgba(34,30,26,0.08); }
.hero-notch { width: 64px; height: 4px; background: rgba(34,30,26,0.14); border-radius: 2px; margin: 0 auto 18px; }
.hero-image { height: 240px; background: linear-gradient(135deg, #D4C4B0 0%, #A8875A 55%, #6B5A4A 100%); margin-bottom: 18px; position: relative; }
.hero-image-label { position: absolute; bottom: 12px; left: 14px; font-size: 0.65rem; letter-spacing: 0.22em; text-transform: uppercase; color: rgba(245,241,234,0.92); }
.hero-eyebrow { font-size: 0.65rem; letter-spacing: 0.22em; text-transform: uppercase; color: #A8875A; text-align: center; margin-bottom: 6px; }
.hero-title { font-size: 1.7rem !important; text-align: center; margin: 0 0 6px !important; }
.hero-caption { text-align: center; font-size: 0.78rem; color: rgba(34,30,26,0.5); font-style: italic; margin: 0 0 16px; }
.hero-divider { border: none; border-top: 1px solid rgba(34,30,26,0.1); margin: 14px 0; }
.hero-body { font-size: 0.8rem; line-height: 1.7; color: rgba(34,30,26,0.72); text-align: center; margin: 0; }
.message-card { background: #FBF8F2; border: 1px solid rgba(34,30,26,0.1); border-left: 3px solid #A8875A; padding: 28px 30px; font-size: 0.95rem; line-height: 1.85; color: #221E1A; white-space: pre-wrap; margin: 1rem 0 1.5rem; }
div[data-testid="stSelectbox"] label, div[data-testid="stTextInput"] label, div[data-testid="stTextArea"] label, div[data-testid="stRadio"] label { font-size: 0.72rem !important; letter-spacing: 0.12em !important; text-transform: uppercase !important; color: rgba(34,30,26,0.6) !important; font-weight: 500 !important; }
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div { border-radius: 0 !important; border-color: rgba(34,30,26,0.15) !important; background: #FBF8F2 !important; }
.stButton > button { background: #221E1A !important; color: #F5F1EA !important; border: none !important; border-radius: 0 !important; letter-spacing: 0.15em !important; text-transform: uppercase !important; font-size: 0.72rem !important; padding: 0.85rem 2rem !important; font-weight: 500 !important; }
.stButton > button:hover { background: #A8875A !important; }
[data-testid="stSidebar"] { background: #EFE9E1 !important; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

st.markdown("""
<div class="hero-surface"><div class="hero-phone"><div class="hero-notch"></div>
<div class="hero-image"><div class="hero-image-label">SS26 · PRIVATE PREVIEW</div></div>
<div class="hero-eyebrow">The Lookbook</div>
<div class="hero-title">The Nocturne Collection</div>
<div class="hero-caption">For the client who already knows.</div>
<hr class="hero-divider" />
<div class="hero-body">A private appointment can be arranged before the collection opens to the floor.</div>
</div></div>
""", unsafe_allow_html=True)
st.markdown('<h1 class="main-title">Clienteling Studio</h1>', unsafe_allow_html=True)
st.markdown('<p class="main-subtitle">One client. One message. Written like a note, not a blast.</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## Settings")
    lang_label = st.radio("Language", list(LANGS.keys()))
    lang_key = LANGS[lang_label]
    st.divider()
    st.markdown("## API (optional)")
    provider = st.selectbox("Provider", ["Template (no key)", "DeepSeek", "OpenAI"])
    api_key = ""
    if provider != "Template (no key)":
        try:
            api_key = st.secrets.get("DEEPSEEK_API_KEY" if provider == "DeepSeek" else "OPENAI_API_KEY", "")
        except Exception:
            api_key = ""
        if not api_key:
            api_key = st.text_input("API key", type="password")
    st.caption("Template mode now uses rule-based personalization. No key needed.")

st.markdown('<h2 class="section-title">The Brief</h2>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1: category = st.selectbox("Brand Category", ["Fashion", "Beauty"])
with c2: brand = st.selectbox("Brand", FASHION_BRANDS if category == "Fashion" else BEAUTY_BRANDS)
with c3: segment = st.selectbox("VIC Segment", list(SEGMENTS.keys()))
theme = st.selectbox("CRM Outreach Subject", FASHION_THEMES if category == "Fashion" else BEAUTY_THEMES)

st.markdown('<h2 class="section-title">What I Know About This Client</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-hint">Even one specific detail changes the message from a blast into a note.</p>', unsafe_allow_html=True)
r1, r2 = st.columns(2)
with r1: trip = st.text_input("Upcoming trip, event, or moment", placeholder="e.g., traveling to Paris in early March")
with r2: sizing = st.text_input("Size, fit, or preference", placeholder="e.g., size 38, prefers neutral tones")
piece = st.text_input("Specific piece or drop to reference (optional)", placeholder="e.g., Cassette bag in Fondant, or Nocturne Ultra-Thin")
r3, r4 = st.columns(2)
with r3: recent = st.text_input("Recent purchase or interaction", placeholder="e.g., bought the Cassette bag in November")
with r4: notes = st.text_input("Anything else that makes this personal", placeholder="e.g., daughter's wedding in June")

st.markdown('<hr />', unsafe_allow_html=True)
compose = st.button("Compose the message", type="primary")

if "msg" not in st.session_state: st.session_state["msg"] = None

if compose:
    if not (trip or sizing or piece or recent or notes):
        st.warning("Add at least one thing you know about this client — otherwise this is a mass blast.")
    else:
        with st.spinner("Composing…"):
            use_llm = provider != "Template (no key)" and api_key
            try:
                msg = (build_llm(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes, api_key, provider)
                       if use_llm else
                       build_template(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes))
            except Exception as e:
                st.error(f"LLM failed: {e}. Falling back to template.")
                msg = build_template(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes)
            st.session_state["msg"] = msg
            st.session_state["lang_key"] = lang_key

if st.session_state.get("msg"):
    st.markdown('<h2 class="section-title">The Message</h2>', unsafe_allow_html=True)
    st.markdown(f'<div class="message-card">{st.session_state["msg"]}</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Compliance</h2>', unsafe_allow_html=True)
    issues = guardrails(st.session_state["msg"], st.session_state.get("lang_key", "en"))
    if issues:
        for i in issues: st.error(i)
    else:
        st.success("All checks pass — no price, no discount, no exclamation marks, opt-out present")
