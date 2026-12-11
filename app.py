# app.py — VIC Clienteling Copilot (Editorial Luxury + CRM Outreach Engine)
# Runs on Streamlit Community Cloud. Template mode = no API key needed.
import re
import streamlit as st

st.set_page_config(page_title="VIC Clienteling Copilot", page_icon="◆", layout="wide")

# ---------- Constants ----------
FASHION_THEMES = [
    "Private Collection Previews & Early Access",
    "Dedicated Client Advisor Introductions",
    "Bespoke & Made-to-Order Invitations",
    "VIP Salon & Trunk Show Invitations",
    "Wardrobe Curation & Styling Follow-Ups",
    "Aftercare, Restoration & Longevity Services",
    "High-Touch Milestone & Birthday Recognition",
    "Heritage & Craftsmanship Storytelling",
    "Discreet Restock & Wishlist Alerts",
    "Traveling & Destination Concierge Outreach",
]
BEAUTY_THEMES = [
    "Predictive Replenishment & Routine Continuity",
    "Private Masterclasses & Facialist Consultations",
    "Bespoke Engraving & Fragrance Monogramming",
    "Sensory Storytelling & Ingredient Provenance",
    "Deluxe Miniature & Discovery Gifting",
    "Seasonal Regimen Transitions",
    "VIP Counter & Spa Suite Invitations",
    "Refillable Packaging & Sustainability Milestones",
    "Limited-Edition & Vault Releases",
    "Post-Treatment & Aesthetic Recovery Care",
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
    "VVIC (Very Very Important Client)": {
        "tone": "extremely private, concierge-level, first-name, no-sell",
        "cadence": "personally written, no template feel, no rush",
        "cta_style": "a private appointment you can accept or decline freely",
    },
    "VIC (Very Important Client)": {
        "tone": "warm, specific, anticipatory — a peer not a seller",
        "cadence": "personal but efficient, one clear next step",
        "cta_style": "a private viewing or a soft hold",
    },
    "Core / Repeat Client": {
        "tone": "familiar, considerate, relationship-led",
        "cadence": "no urgency, no pressure, helpful",
        "cta_style": "a closer look, a photo, or a hold for a few days",
    },
    "Aspirational & Entry-Level": {
        "tone": "welcoming, curious, never condescending",
        "cadence": "invitation-led, discovery-focused",
        "cta_style": "a first look or a no-obligation visit",
    },
}
LANGS = {"English": "en", "繁體中文": "zh_hant", "简体中文": "zh_hans"}
THEME_TYPES = {
    "Private Collection Previews & Early Access": "invitation",
    "Dedicated Client Advisor Introductions": "relationship",
    "Bespoke & Made-to-Order Invitations": "bespoke",
    "VIP Salon & Trunk Show Invitations": "invitation",
    "Wardrobe Curation & Styling Follow-Ups": "styling",
    "Aftercare, Restoration & Longevity Services": "aftercare",
    "High-Touch Milestone & Birthday Recognition": "milestone",
    "Heritage & Craftsmanship Storytelling": "heritage",
    "Discreet Restock & Wishlist Alerts": "restock",
    "Traveling & Destination Concierge Outreach": "travel",
    "Predictive Replenishment & Routine Continuity": "restock",
    "Private Masterclasses & Facialist Consultations": "invitation",
    "Bespoke Engraving & Fragrance Monogramming": "bespoke",
    "Sensory Storytelling & Ingredient Provenance": "heritage",
    "Deluxe Miniature & Discovery Gifting": "discovery",
    "Seasonal Regimen Transitions": "seasonal",
    "VIP Counter & Spa Suite Invitations": "invitation",
    "Refillable Packaging & Sustainability Milestones": "sustainability",
    "Limited-Edition & Vault Releases": "restock",
    "Post-Treatment & Aesthetic Recovery Care": "aftercare",
}
HOOKS = {
    "invitation": {"en": "a small private preview I'd like to hold for you before it opens to the floor",
        "zh_hant": "一個在公開展示前、我想先為您保留的私人預覽",
        "zh_hans": "一个在公开展示前、我想先为您保留的私人预览"},
    "relationship": {"en": "a note to introduce myself properly as your advisor for what's ahead",
        "zh_hant": "一封正式的自我介紹，作為您未來的專屬顧問",
        "zh_hans": "一封正式的自我介绍，作为您未来的专属顾问"},
    "bespoke": {"en": "a made-to-order conversation I think you'd want to be part of",
        "zh_hant": "一場我認為您會想參與的訂製對話",
        "zh_hans": "一场我认为您会想参与的定制对话"},
    "styling": {"en": "a small edit built around pieces you already wear",
        "zh_hant": "一組以您現有衣櫥為基礎的小小選品",
        "zh_hans": "一组以您现有衣橱为基础的小小选品"},
    "aftercare": {"en": "a way to keep what you own looking the way it did on day one",
        "zh_hant": "一個讓您擁有的作品保持如初的方法",
        "zh_hans": "一个让您拥有的作品保持如初的方法"},
    "milestone": {"en": "a moment I didn't want to let pass without saying something",
        "zh_hant": "一個我不想讓它就這樣過去、想親口說點什麼的時刻",
        "zh_hans": "一个我不想让它就这样过去、想亲口说点什么的时刻"},
    "heritage": {"en": "a story behind the piece that I think you'd enjoy hearing",
        "zh_hant": "一段我認為您會喜歡聽的作品背後的故事",
        "zh_hans": "一段我认为您会喜欢听的作品背后的故事"},
    "restock": {"en": "something back in stock that I know you've been waiting on",
        "zh_hant": "一件我知道您一直在等待、剛回到店裡的作品",
        "zh_hans": "一件我知道您一直在等待、刚回到店里的作品"},
    "travel": {"en": "a small service while you're away, or something to see when you arrive",
        "zh_hant": "您外出期間的一點小服務，或抵達後值得一看的事物",
        "zh_hans": "您外出期间的一点小服务，或抵达后值得一看的事物"},
    "discovery": {"en": "a discovery set I'd like you to try before deciding",
        "zh_hant": "一組在您決定之前、我想請您先試的體驗組",
        "zh_hans": "一组在您决定之前、我想请您先试的体验组"},
    "seasonal": {"en": "a small adjustment to your routine that the season seems to call for",
        "zh_hant": "一個似乎因應季節變化、值得微調的日常步驟",
        "zh_hans": "一个似乎因应季节变化、值得微调的日常步骤"},
    "sustainability": {"en": "a refill or renewal that keeps the original object in your hands longer",
        "zh_hant": "一個讓原本的物件留在您手上更久的補充或更新",
        "zh_hans": "一个让原本的物件留在您手上更久的补充或更新"},
}
SEGMENT_CTA = {
    "VVIC (Very Very Important Client)": {
        "en": "If it's useful, I'll hold the piece privately for you — no need to reply today, and no rush on my end.",
        "zh_hant": "如合用，我會私下為您保留這件作品——今天不必回覆，我這邊也不急。",
        "zh_hans": "如合用，我会私下为您保留这件作品——今天不必回复，我这边也不急。"},
    "VIC (Very Important Client)": {
        "en": "If it feels right, tell me a day that suits and I'll set it aside.",
        "zh_hant": "如合適，告訴我一個方便的日子，我會為您預留。",
        "zh_hans": "如合适，告诉我一个方便的日子，我会为您预留。"},
    "Core / Repeat Client": {
        "en": "Let me know if you'd like a closer look — happy to send more detail or hold it for a few days.",
        "zh_hant": "如想看更清楚，告訴我——我可以再寄細節，或為您保留數天。",
        "zh_hans": "如想看更清楚，告诉我——我可以再寄细节，或为您保留数天。"},
    "Aspirational & Entry-Level": {
        "en": "If you'd like to see it in person, I'd be glad to walk you through it whenever suits.",
        "zh_hant": "如想親眼看看，我很樂意為您介紹——您方便就好。",
        "zh_hans": "如想亲眼看看，我很乐意为您介绍——您方便就好。"},
}

# ---------- CSS ----------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Inter:wght@300;400;500&display=swap');
.stApp { background: #F5F1EA; color: #221E1A; font-family: 'Inter', sans-serif; font-weight: 300; }
h1, h2, h3, h4 { font-family: 'Cormorant Garamond', serif !important; font-weight: 500 !important; letter-spacing: 0.005em; color: #221E1A; }
.main-title { font-size: 3.4rem !important; line-height: 1.1 !important; margin: 0.5rem 0 0.3rem !important; font-weight: 400 !important; }
.main-subtitle { font-family: 'Inter', sans-serif; font-size: 0.95rem; color: rgba(34,30,26,0.55); margin: 0 0 2rem; letter-spacing: 0.02em; }
.section-title { font-size: 1.6rem !important; margin: 2rem 0 0.4rem !important; font-weight: 500 !important; }
.section-hint { font-size: 0.85rem; color: rgba(34,30,26,0.55); margin: 0 0 1.2rem; font-style: italic; }
.hero-surface { background: radial-gradient(circle at 20% 30%, #EDE5D8 0%, #E5DCCC 55%, #DCD1BD 100%); padding: 56px 24px; margin: 0 0 2rem; position: relative; overflow: hidden; border: 1px solid rgba(34,30,26,0.06); }
.hero-surface::before { content: ""; position: absolute; inset: 0; background-image: radial-gradient(circle at 15% 25%, rgba(255,255,255,0.18) 0%, transparent 45%), radial-gradient(circle at 85% 75%, rgba(0,0,0,0.05) 0%, transparent 55%); pointer-events: none; }
.hero-phone { background: #FBF8F2; max-width: 340px; margin: 0 auto; padding: 26px 22px 30px; position: relative; box-shadow: 0 40px 80px rgba(34,30,26,0.14), 0 8px 24px rgba(34,30,26,0.06); border: 1px solid rgba(34,30,26,0.08); }
.hero-notch { width: 64px; height: 4px; background: rgba(34,30,26,0.14); border-radius: 2px; margin: 0 auto 18px; }
.hero-image { height: 240px; background: linear-gradient(135deg, #D4C4B0 0%, #A8875A 55%, #6B5A4A 100%); margin-bottom: 18px; position: relative; }
.hero-image-label { position: absolute; bottom: 12px; left: 14px; font-family: 'Inter', sans-serif; font-size: 0.65rem; letter-spacing: 0.22em; text-transform: uppercase; color: rgba(245,241,234,0.92); }
.hero-eyebrow { font-family: 'Inter', sans-serif; font-size: 0.65rem; letter-spacing: 0.22em; text-transform: uppercase; color: #A8875A; text-align: center; margin-bottom: 6px; }
.hero-title { font-family: 'Cormorant Garamond', serif !important; font-size: 1.7rem !important; line-height: 1.15 !important; color: #221E1A; text-align: center; margin: 0 0 6px !important; font-weight: 500 !important; }
.hero-caption { text-align: center; font-family: 'Inter', sans-serif; font-size: 0.78rem; color: rgba(34,30,26,0.5); font-style: italic; margin: 0 0 16px; }
.hero-divider { border: none; border-top: 1px solid rgba(34,30,26,0.1); margin: 14px 0; }
.hero-body { font-family: 'Inter', sans-serif; font-size: 0.8rem; line-height: 1.7; color: rgba(34,30,26,0.72); text-align: center; margin: 0; }
.message-card { background: #FBF8F2; border: 1px solid rgba(34,30,26,0.1); border-left: 3px solid #A8875A; padding: 28px 30px; font-family: 'Inter', sans-serif; font-size: 0.95rem; line-height: 1.85; color: #221E1A; white-space: pre-wrap; margin: 1rem 0 1.5rem; }
div[data-testid="stSelectbox"] label, div[data-testid="stTextInput"] label, div[data-testid="stTextArea"] label, div[data-testid="stRadio"] label { font-family: 'Inter', sans-serif !important; font-size: 0.72rem !important; letter-spacing: 0.12em !important; text-transform: uppercase !important; color: rgba(34,30,26,0.6) !important; font-weight: 500 !important; }
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div { border-radius: 0 !important; border-color: rgba(34,30,26,0.15) !important; background: #FBF8F2 !important; }
.stButton > button { background: #221E1A !important; color: #F5F1EA !important; border: none !important; border-radius: 0 !important; font-family: 'Inter', sans-serif !important; letter-spacing: 0.15em !important; text-transform: uppercase !important; font-size: 0.72rem !important; padding: 0.85rem 2rem !important; font-weight: 500 !important; }
.stButton > button:hover { background: #A8875A !important; }
[data-testid="stSidebar"] { background: #EFE9E1 !important; }
[data-testid="stSidebar"] h2 { font-size: 1.2rem !important; }
hr { border: none; border-top: 1px solid rgba(34,30,26,0.1) !important; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ---------- Hero ----------
st.markdown("""
<div class="hero-surface">
  <div class="hero-phone">
    <div class="hero-notch"></div>
    <div class="hero-image"><div class="hero-image-label">SS26 · PRIVATE PREVIEW</div></div>
    <div class="hero-eyebrow">The Lookbook</div>
    <div class="hero-title">The Nocturne Collection</div>
    <div class="hero-caption">For the client who already knows.</div>
    <hr class="hero-divider" />
    <div class="hero-body">A private appointment can be arranged before the collection opens to the floor.</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-title">Clienteling Studio</h1>', unsafe_allow_html=True)
st.markdown('<p class="main-subtitle">One client. One message. Written like a note, not a blast.</p>', unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## Settings")
    lang_label = st.radio("Language", list(LANGS.keys()))
    lang_key = LANGS[lang_label]
    st.divider()
    st.markdown("## API (optional)")
    provider = st.selectbox("Provider", ["Template (no key)", "DeepSeek", "OpenAI"])
    api_key = ""
    model = ""
    if provider != "Template (no key)":
        try:
            if provider == "DeepSeek":
                api_key = st.secrets.get("DEEPSEEK_API_KEY", "")
            else:
                api_key = st.secrets.get("OPENAI_API_KEY", "")
        except Exception:
            api_key = ""
        if not api_key:
            api_key = st.text_input("API key", type="password")
        model = "deepseek-chat" if provider == "DeepSeek" else "gpt-4o-mini"
    st.caption("Template mode runs offline. Retrieval and guardrails are identical.")

# ---------- The Brief ----------
st.markdown('<h2 class="section-title">The Brief</h2>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    category = st.selectbox("Brand Category", ["Fashion", "Beauty"])
with c2:
    brand = st.selectbox("Brand", FASHION_BRANDS if category == "Fashion" else BEAUTY_BRANDS)
with c3:
    segment = st.selectbox("VIC Segment", list(SEGMENTS.keys()))
theme = st.selectbox("CRM Outreach Subject",
                     FASHION_THEMES if category == "Fashion" else BEAUTY_THEMES)

# ---------- What I Know ----------
st.markdown('<h2 class="section-title">What I Know About This Client</h2>', unsafe_allow_html=True)
st.markdown('<p class="section-hint">Even one specific detail changes the message from a blast into a note. Fill what you have.</p>', unsafe_allow_html=True)

r1, r2 = st.columns(2)
with r1:
    trip = st.text_input("Upcoming trip, event, or moment", placeholder="e.g., traveling to Paris in early March")
with r2:
    sizing = st.text_input("Size, fit, or preference", placeholder="e.g., size 38, prefers neutral tones")

piece = st.text_input("Specific piece or drop to reference (optional)", placeholder="e.g., the Cassette bag in Fondant, or the Nocturne Ultra-Thin")

r3, r4 = st.columns(2)
with r3:
    recent = st.text_input("Recent purchase or interaction", placeholder="e.g., bought the Cassette bag in November")
with r4:
    notes = st.text_input("Anything else that makes this personal", placeholder="e.g., daughter's wedding in June")

st.markdown('<hr />', unsafe_allow_html=True)
compose = st.button("Compose the message", type="primary")

# ---------- Generate ----------
def build_template(brand, segment, theme, lang_key, trip, sizing, piece, recent, notes):
    t = THEME_TYPES.get(theme, "relationship")
    hook = HOOKS[t][lang_key]
    if trip:
        opener = {"en": f"I hope the trip is shaping up the way you want it to.",
                  "zh_hant": f"希望這趟旅程一切如您所願。",
                  "zh_hans": f"希望这趟旅程一切如您所愿。"}[lang_key]
    elif recent:
        opener = {"en": f"I was looking at your {recent} again the other day — it's still one of my favourite choices on you.",
                  "zh_hant": f"前幾天又想起您的 {recent}——它仍然是我最喜歡的選擇之一。",
                  "zh_hans": f"前几天又想起您的 {recent}——它仍然是我最喜欢的选择之一。"}[lang_key]
    elif notes:
        opener = {"en": f"What you mentioned last time stayed with me.",
                  "zh_hant": f"上次您提到的，我一直放在心上。",
                  "zh_hans": f"上次您提到的，我一直放在心上。"}[lang_key]
    else:
        opener = {"en": f"I was thinking of you when this came in.",
                  "zh_hant": f"這件作品到店時，我想到您。",
                  "zh_hans": f"这件作品到店时，我想到您。"}[lang_key]
    if piece:
        bridge = {"en": f"{brand}'s {piece} has arrived, and I thought of you immediately.",
                  "zh_hant": f"{brand} 的 {piece} 已經到店，我立刻想到您。",
                  "zh_hans": f"{brand} 的 {piece} 已经到店，我立刻想到您。"}[lang_key]
    else:
        bridge = {"en": f"{brand} is opening {hook}, and I thought you'd want to see it before it goes wider.",
                  "zh_hant": f"{brand} 正在展開{hook}，我想您會希望在它更公開之前先看到。",
                  "zh_hans": f"{brand} 正在展开{hook}，我想您会希望在它更公开之前先看到。"}[lang_key]
    sizing_line = ""
    if sizing:
        sizing_line = {"en": f"Knowing you prefer {sizing}, I've kept that in mind as I've set it aside.",
                       "zh_hant": f"考慮到您偏好 {sizing}，我為您保留時已把這一點放在心上。",
                       "zh_hans": f"考虑到您偏好 {sizing}，我为您保留时已把这一点放在心上。"}[lang_key]
    cta = SEGMENT_CTA[segment][lang_key]
    optout = {"en": "If you'd rather not receive these notes, just tell me and I'll adjust.",
              "zh_hant": "如您不欲接收這類訊息，告訴我一聲，我會為您調整。",
              "zh_hans": "如您不愿接收这类信息，告诉我一声，我会为您调整。"}[lang_key]
    parts = [p for p in [opener, bridge, sizing_line, cta, optout] if p]
    return "\n\n".join(parts)

def build_llm(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes, api_key, provider):
    from openai import OpenAI
    base = "https://api.deepseek.com" if provider == "DeepSeek" else None
    client = OpenAI(api_key=api_key, base_url=base)
    model = "deepseek-chat" if provider == "DeepSeek" else "gpt-4o-mini"
    seg = SEGMENTS[segment]
    lang_name = {"en": "English", "zh_hant": "Traditional Chinese (Hong Kong/Macau register)",
                 "zh_hans": "Simplified Chinese"}[lang_key]
    prompt = f"""You are a senior client advisor at {brand}, writing a personal WeCom message to ONE real client.

WRITE TO ONE PERSON, NOT A LIST. This should read like a note to a friend who happens to love {brand} — never a marketing blast.

CLIENT SEGMENT: {segment}
Tone: {seg['tone']}
Cadence: {seg['cadence']}
Next step style: {seg['cta_style']}

WHAT YOU KNOW ABOUT THIS CLIENT
- Upcoming trip, event, or moment: {trip or '(not provided)'}
- Size, fit, or preference: {sizing or '(not provided)'}
- Specific piece or drop: {piece or '(not provided — infer a plausible one for the theme)'}
- Recent purchase or interaction: {recent or '(not provided)'}
- Anything else: {notes or '(not provided)'}

CRM OUTREACH THEME
"{theme}"

THE MESSAGE MUST DO THREE THINGS
1. Open with one specific detail from "what you know about this client" — natural, never forced.
2. Connect to a specific item or drop from {brand} for this theme. If no piece is provided, infer a plausible one that fits {category} and the theme — never invent a price or SKU.
3. Close with one easy, low-pressure next step. No hard sell.

HARD RULES
- 60–150 words (or 80–200 CJK characters).
- No price, discount, promotion, or availability language.
- No exclamation marks, no emojis, no superlatives.
- Never start with "Dear Valued Client" or "We are pleased to announce".
- Use the client's first name if provided; otherwise no salutation.
- End with a soft opt-out line, in the client's language.
- Write entirely in {lang_name}.

Return only the message body."""
    resp = client.chat.completions.create(
        model=model, temperature=0.5,
        messages=[{"role": "system", "content": "You write personal, restrained luxury clienteling messages."},
                  {"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content.strip()

def guardrails(text, lang_key):
    issues = []
    if re.search(r"[$€¥£]\s?\d|\b\d{2,3},\d{3}\b", text):
        issues.append("Price or currency token detected")
    if re.search(r"(discount|sale|% off|折扣|優惠|优惠|促銷|促销)", text, re.I):
        issues.append("Discount language detected")
    if re.search(r"[!！]", text):
        issues.append("Exclamation mark found")
    if re.search(r"[\U0001F300-\U0001FAFF]", text):
        issues.append("Emoji found")
    if not re.search(r"(prefer not|let me know|please tell me|請告知|请告知|不欲接收|不愿接收|告訴我|告诉我|adjust|調整|调整)", text, re.I):
        issues.append("Opt-out line missing")
    cjk = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    if cjk > len(text) / 3:
        if not (60 <= len(text) <= 500):
            issues.append(f"Length {len(text)} outside [60,500] for CJK")
    else:
        words = len(text.split())
        if not (40 <= words <= 200):
            issues.append(f"Length {words} words outside [40,200]")
    return issues

# ---------- Output ----------
if "msg" not in st.session_state:
    st.session_state["msg"] = None

if compose:
    if not (trip or sizing or piece or recent or notes):
        st.warning("Add at least one thing you know about this client — otherwise this is a mass blast.")
    else:
        with st.spinner("Composing…"):
            use_llm = provider != "Template (no key)" and api_key
            try:
                msg = (build_llm(brand, category, segment, theme, lang_key, trip, sizing, piece, recent, notes, api_key, provider)
                       if use_llm else
                       build_template(brand, segment, theme, lang_key, trip, sizing, piece, recent, notes))
                st.session_state["msg"] = msg
                st.session_state["lang_key"] = lang_key
            except Exception as e:
                st.error(f"Generation failed: {e}. Falling back to template.")
                st.session_state["msg"] = build_template(brand, segment, theme, lang_key, trip, sizing, piece, recent, notes)
                st.session_state["lang_key"] = lang_key

if st.session_state.get("msg"):
    st.markdown('<h2 class="section-title">The Message</h2>', unsafe_allow_html=True)
    st.markdown(f'<div class="message-card">{st.session_state["msg"]}</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Compliance</h2>', unsafe_allow_html=True)
    issues = guardrails(st.session_state["msg"], st.session_state.get("lang_key", "en"))
    if issues:
        for i in issues:
            st.error(i)
    else:
        st.success("All checks pass — no price, no discount, no exclamation marks, opt-out present")
