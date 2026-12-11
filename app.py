# app.py — VIC Clienteling Studio (LV-inspired)
import re
import streamlit as st

st.set_page_config(page_title="VIC · Clienteling Studio", page_icon="◆", layout="wide")

# ---------- LV-inspired CSS ----------
st.markdown("""
<style>
.stApp { background: #F7F4EE; color: #1A1A1A; }
h1, h2, h3 { font-family: 'Cormorant Garamond','Playfair Display',Georgia,serif !important;
             font-weight: 400 !important; letter-spacing: 0.02em; color: #1A1A1A; }
p, label, .stMarkdown, .stTextInput, .stSelectbox, .stRadio {
    font-family: 'Helvetica Neue','Inter',-apple-system,sans-serif; }

.brand-header { text-align:center; padding: 2.6rem 0 1.8rem 0; border-bottom: 1px solid #D4CFC4; }
.brand-mark { font-family:'Cormorant Garamond',Georgia,serif; font-size: 1.6rem;
              letter-spacing: 0.55em; text-transform: uppercase; color:#1A1A1A;
              margin-bottom: 0.4rem; padding-left: 0.55em; }
.brand-tagline { font-size: 0.65rem; letter-spacing: 0.32em; text-transform: uppercase;
                 color:#8B8378; }

.hero { text-align:center; padding: 3.4rem 0 2.4rem 0; }
.hero-title { font-family:'Cormorant Garamond',Georgia,serif; font-size: 2.9rem;
              font-weight: 400; line-height: 1.15; color:#1A1A1A; margin-bottom: 1rem; }
.hero-sub { font-size: 0.92rem; color:#6B6358; letter-spacing: 0.02em;
            max-width: 620px; margin: 0 auto; line-height: 1.75; }
.gold-rule { border: none; border-top: 1px solid #B59E5F; width: 48px; margin: 1.6rem auto; }

.section-label { font-size: 0.68rem; letter-spacing: 0.32em; text-transform: uppercase;
                 color:#8B8378; margin: 1.6rem 0 1rem 0; padding-bottom: 0.5rem;
                 border-bottom: 1px solid #D4CFC4; }

.message-card { background:#FFFFFF; border:1px solid #D4CFC4; padding: 2.4rem 2.6rem;
                font-family:'Cormorant Garamond',Georgia,serif; font-size: 1.05rem;
                line-height: 1.95; color:#1A1A1A; white-space: pre-wrap; min-height: 360px; }
.message-empty { background:#FFFFFF; border:1px dashed #D4CFC4; padding: 2.4rem 2.6rem;
                 font-family:'Cormorant Garamond',Georgia,serif; font-size: 1rem;
                 line-height: 1.9; color:#8B8378; min-height: 360px; font-style: italic; }

.stButton > button { background:#1A1A1A; color:#F7F4EE; border:none; border-radius:0;
                     padding: 0.9rem 2.4rem; font-family:'Helvetica Neue',sans-serif;
                     font-size: 0.7rem; letter-spacing: 0.28em; text-transform: uppercase;
                     font-weight: 500; }
.stButton > button:hover { background:#B59E5F; color:#FFFFFF; }
.stSelectbox div[data-baseweb="select"] > div, .stTextInput input {
    background:#FFFFFF !important; border:1px solid #D4CFC4 !important; border-radius:0 !important; }

.footer { text-align:center; padding: 2.6rem 0 1rem 0; font-size: 0.62rem;
          letter-spacing: 0.28em; text-transform: uppercase; color:#8B8378;
          border-top: 1px solid #D4CFC4; margin-top: 3.4rem; }

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem; max-width: 1120px; }
</style>
""", unsafe_allow_html=True)

# ---------- Data ----------
FASHION_BRANDS = [
    "Hermès","Louis Vuitton","Chanel","Dior","Gucci","Prada","Saint Laurent","Burberry",
    "Fendi","Balenciaga","Celine","Bottega Veneta","Loewe","Givenchy","Valentino","Versace",
    "Giorgio Armani","Alexander McQueen","Moncler","Brunello Cucinelli","Balmain",
    "Dolce & Gabbana","Tom Ford","Cartier","Rolex","Ralph Lauren","Calvin Klein",
    "Tommy Hilfiger","Coach","Chloé","Alaïa","Acne Studios","Comme des Garçons",
    "Carolina Herrera","Ferragamo","Tod's","Longchamp","Dsquared2",
]

BEAUTY_BRANDS = [
    "Estée Lauder","La Mer","SkinCeuticals","CeraVe","Clinique","Olay","Neutrogena",
    "NIVEA","Cetaphil","Aveeno","Vaseline","Drunk Elephant","Augustinus Bader",
    "La Prairie","Shiseido","SK-II","LANEIGE","Sulwhasoo","M.A.C Cosmetics","NARS",
    "Charlotte Tilbury","Fenty Beauty","Rare Beauty","YSL Beauty","Dior Beauty",
    "Chanel Beauty","Armani Beauty","Bobbi Brown","Lancôme","Huda Beauty",
    "Anastasia Beverly Hills","Laura Mercier","Innisfree","The Body Shop",
    "Bath & Body Works","Diptyque","Prada Beauty","K18","Living Proof","Too Faced",
    "Smashbox","Morphe","KIKO MILANO","Rimmel","essence","Aquaphor","Jergens",
    "Gold Bond","Victoria Beckham Beauty","Westman Atelier","Valmont","Tata Harper",
]

OUTREACH_SUBJECTS = [
    "Private Collection Previews & Early Access",
    "Exclusive VIP Events & Salon Experiences",
    "Bespoke & Made-to-Order Consultations",
    "Milestone & Life-Event Recognition",
    "Curated Styling & Wardrobe Edits",
    "After-Sales Care, Repairs & Maintenance",
    "Restock & Wishlist Alerts",
    "Travel & Destination Concierge Outreach",
    "Client Advisor Introduction & Transition",
    "Quiet Re-Engagement (Lapsed VIP Check-Ins)",
]

SUBJECT_CONTEXT = {
    "Private Collection Previews & Early Access": {
        "en": "the private preview for the new collection",
        "zh_hant": "新系列的私人預覽",
        "zh_hans": "新系列的私人预览",
        "cta_en": "Would you like me to reserve a quiet slot for you before it opens to the wider client base?",
        "cta_zh_hant": "您希望我為您在對外開放前預留一個安靜的時段嗎？",
        "cta_zh_hans": "您希望我为您在对外开放前预留一个安静的时段吗？",
    },
    "Exclusive VIP Events & Salon Experiences": {
        "en": "an intimate salon evening we are hosting",
        "zh_hant": "我們即將舉辦的一場私密 salon 晚宴",
        "zh_hans": "我们即将举办的一场私密 salon 晚宴",
        "cta_en": "If it sounds like something you would enjoy, I can hold a seat for you — no obligation at all.",
        "cta_zh_hant": "若這聽起來是您會喜歡的，我可為您留一個座位——完全沒有壓力。",
        "cta_zh_hans": "若这听起来是您会喜欢的，我可为您留一个座位——完全没有压力。",
    },
    "Bespoke & Made-to-Order Consultations": {
        "en": "a bespoke consultation",
        "zh_hant": "一次度身訂製的諮詢",
        "zh_hans": "一次度身定制的咨询",
        "cta_en": "If you are curious, I can arrange a one-to-one consultation at a time that suits you.",
        "cta_zh_hant": "若您有興趣，我可安排一個適合您的時間，做一次一對一諮詢。",
        "cta_zh_hans": "若您有兴趣，我可安排一个适合您的时间，做一次一对一咨询。",
    },
    "Milestone & Life-Event Recognition": {
        "en": "the milestone you mentioned recently",
        "zh_hant": "您最近提及的里程碑",
        "zh_hans": "您最近提及的里程碑",
        "cta_en": "I would love to help mark it in a small way — shall I pop a note in the post?",
        "cta_zh_hant": "我很想以小小的方式為您紀念——我可以寄一張手寫卡片給您嗎？",
        "cta_zh_hans": "我很想以小小的方式为您纪念——我可以寄一张手写卡片给您吗？",
    },
    "Curated Styling & Wardrobe Edits": {
        "en": "a small styling edit I put together",
        "zh_hant": "我為您整理的一份造型選輯",
        "zh_hans": "我为您整理的一份造型选辑",
        "cta_en": "If you would like, I can send the two or three pieces that came to mind — no rush to decide.",
        "cta_zh_hant": "若您想看，我可把想到的兩三件單品發給您——不用急著決定。",
        "cta_zh_hans": "若您想看，我可把想到的两三件单品发给您——不用急着决定。",
    },
    "After-Sales Care, Repairs & Maintenance": {
        "en": "the care and servicing of the pieces you own",
        "zh_hant": "您收藏作品的保養與維修",
        "zh_hans": "您收藏作品的保养与维修",
        "cta_en": "If it feels like the right moment, I can arrange a complimentary service check at your convenience.",
        "cta_zh_hant": "若時間合適，我可為您安排一次免費的保養檢查，時間由您決定。",
        "cta_zh_hans": "若时间合适，我可为您安排一次免费的保养检查，时间由您决定。",
    },
    "Restock & Wishlist Alerts": {
        "en": "the piece you had mentioned was on your wishlist",
        "zh_hant": "您提過在願望清單上的那一件",
        "zh_hans": "您提过在愿望清单上的那一件",
        "cta_en": "I have put one aside — let me know if you would like me to keep it or release it.",
        "cta_zh_hant": "我已為您留起一件——若您想保留或釋放，請告訴我。",
        "cta_zh_hans": "我已为您留起一件——若您想保留或释放，请告诉我。",
    },
    "Travel & Destination Concierge Outreach": {
        "en": "your upcoming trip",
        "zh_hant": "您即將展開的旅程",
        "zh_hans": "您即将展开的旅程",
        "cta_en": "If it helps, I can connect you with the boutique there for a quiet hour of shopping.",
        "cta_zh_hant": "若您需要，我可為您聯繫當地的精品店，安排一段安靜的購物時光。",
        "cta_zh_hans": "若您需要，我可为您联系当地的精品店，安排一段安静的购物时光。",
    },
    "Client Advisor Introduction & Transition": {
        "en": "the transition of your client advisor",
        "zh_hant": "您的客戶顧問交接",
        "zh_hans": "您的客户顾问交接",
        "cta_en": "I would be glad to be your point of contact going forward — if you would like, I can send a short hello.",
        "cta_zh_hant": "我很樂意成為您日後的對接人——若您願意，我可先向您簡單打個招呼。",
        "cta_zh_hans": "我很乐意成为您日后的对接人——若您愿意，我可先向您简单打个招呼。",
    },
    "Quiet Re-Engagement (Lapsed VIP Check-Ins)": {
        "en": "the fact that it has been a while",
        "zh_hant": "我們已有一段時間沒有聯絡",
        "zh_hans": "我们已有一段时间没有联络",
        "cta_en": "No agenda at all — just wanted to say hello. If you ever feel like a quiet coffee in the salon, I am here.",
        "cta_zh_hant": "沒有任何目的——只是想向您問好。若哪天想在 salon 安靜喝杯咖啡，我隨時在。",
        "cta_zh_hans": "没有任何目的——只是想向您问好。若哪天想在 salon 安静喝杯咖啡，我随时在。",
    },
}

LANGS = {"English": "en", "繁體中文": "zh_hant", "简体中文": "zh_hans"}

# ---------- Message generation ----------
def template_message(subject, brand, client_name, client_detail, item, lang):
    """Write to one real person, hook a real detail, tie to a specific item, end low-pressure."""
    ctx = SUBJECT_CONTEXT[subject]
    item_ref = {
        "en": f"the {item} from {brand}" if item else f"the pieces from {brand}",
        "zh_hant": f"{brand} 的 {item}" if item else f"{brand} 的作品",
        "zh_hans": f"{brand} 的 {item}" if item else f"{brand} 的作品",
    }[lang]

    if lang == "en":
        return (
            f"Dear {client_name},\n\n"
            f"I have been meaning to write to you personally, and {ctx['en']} gave me the reason.\n\n"
            f"{client_detail} came to mind as I was thinking through {item_ref} — "
            f"I thought you might enjoy seeing what has arrived, or simply hearing from me.\n\n"
            f"{ctx['cta_en']}\n\n"
            f"Always,\nYour Client Advisor\n\n"
            f"If you would prefer not to receive these notes, just let me know."
        )
    if lang == "zh_hant":
        return (
            f"{client_name} 您好：\n\n"
            f"一直想親自寫封信給您，{ctx['zh_hant']}正好給我一個理由。\n\n"
            f"整理 {item_ref} 時，我想起了{client_detail}——"
            f"覺得您或許會想看看這次到店的東西，或只是想收到我的一封短訊。\n\n"
            f"{ctx['cta_zh_hant']}\n\n"
            f"您的客戶顧問 敬上\n\n"
            f"如您不欲接收此類訊息，請告知。"
        )
    return (
        f"{client_name} 您好：\n\n"
        f"一直想亲自写封信给您，{ctx['zh_hans']}正好给我一个理由。\n\n"
        f"整理 {item_ref} 时，我想起了{client_detail}——"
        f"觉得您或许会想看看这次到店的东西，或只是想收到我的一封短信。\n\n"
        f"{ctx['cta_zh_hans']}\n\n"
        f"您的客户顾问 敬上\n\n"
        f"如您不愿接收此类信息，请告知。"
    )

# ---------- Guardrails ----------
def guardrails(text):
    issues = []
    if re.search(r"[$€¥£]\s?\d|\b\d{2,3},\d{3}\b", text):
        issues.append("Price or currency token detected")
    if re.search(r"(discount|sale|% off|折扣|優惠|优惠|促銷|促销)", text, re.I):
        issues.append("Discount language detected")
    if not (60 <= len(text) <= 1200):
        issues.append(f"Length {len(text)} outside [60, 1200]")
    if not re.search(r"(prefer not|let me know|請告知|请告知|不欲接收|不愿接收)", text, re.I):
        issues.append("Opt-out line missing")
    return issues

# ---------- Header ----------
st.markdown("""
<div class="brand-header">
  <div class="brand-mark">VIC · Clienteling Studio</div>
  <div class="brand-tagline">Private Client · WeCom Outreach · EN / 繁中 / 简中</div>
</div>
<div class="hero">
  <div class="hero-title">Write to one person,<br>not to a segment.</div>
  <div class="hero-sub">
    Compose a private note in the voice of a dedicated client advisor — anchored to a real
    detail you know about the client, tied to a specific house piece, and closed with a
    low-pressure next step.
  </div>
  <hr class="gold-rule">
</div>
""", unsafe_allow_html=True)

# ---------- Layout ----------
col_left, col_right = st.columns([1, 1.25], gap="large")

with col_left:
    st.markdown('<div class="section-label">Compose</div>', unsafe_allow_html=True)

    category = st.radio("Category", ["Fashion", "Beauty"], horizontal=True)
    brands = FASHION_BRANDS if category == "Fashion" else BEAUTY_BRANDS
    brand = st.selectbox(f"Maison / Brand ({len(brands)})", brands, index=0,
                         help="Type to search across the full maison list.")

    subject = st.selectbox("Outreach Subject", OUTREACH_SUBJECTS, index=0)

    client_name = st.text_input("Client first name",
                                placeholder="e.g., Mrs. Leung")
    client_detail = st.text_input(
        "A real detail you know about this client",
        placeholder="e.g., upcoming trip to Tokyo / prefers the smaller size / bought the Neverfull last spring",
        help="This is inserted verbatim into the message. Write it in the target language.",
    )
    item = st.text_input(
        "Specific piece or drop (optional)",
        placeholder="e.g., the Capucines mini in caramel",
    )

    lang_label = st.radio("Language", list(LANGS.keys()), horizontal=True)
    compose = st.button("Compose private note", use_container_width=True)

with col_right:
    st.markdown('<div class="section-label">The note</div>', unsafe_allow_html=True)

    if compose:
        if not client_name.strip() or not client_detail.strip():
            st.warning("Please enter a client name and at least one real detail.")
        else:
            lang = LANGS[lang_label]
            msg = template_message(
                subject, brand, client_name.strip(), client_detail.strip(), item.strip(), lang
            )
            st.markdown(f'<div class="message-card">{msg}</div>', unsafe_allow_html=True)

            st.markdown('<div class="section-label">Compliance</div>', unsafe_allow_html=True)
            issues = guardrails(msg)
            if issues:
                for i in issues:
                    st.error(i)
            else:
                st.success("All guardrails pass · no price · no discount · opt-out present")
    else:
        st.markdown(
            '<div class="message-empty">'
            "Enter a client name, one real detail you know about them, and choose a house and an outreach subject."
            "<br><br>Then press Compose — the note will be written to that one person, not to a segment."
            "</div>",
            unsafe_allow_html=True,
        )

# ---------- Footer ----------
st.markdown(
    '<div class="footer">Private Client · Written to one, not to many</div>',
    unsafe_allow_html=True,
)
