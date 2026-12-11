# app.py — VIC Clienteling & GenAI Prompt Engine · Maison Edition
# Louis Vuitton-inspired luxury theme. Runs on Streamlit Community Cloud.
# Template mode = no API key needed. LLM mode = OpenAI or DeepSeek.
import re
import streamlit as st

st.set_page_config(
    page_title="VIC Clienteling Copilot · Maison Edition",
    page_icon="◆",
    layout="wide",
)

# ============================================================
# LV Luxury Theme
# ============================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Montserrat:wght@300;400;500;600&display=swap');

    .stApp { background-color: #FAF6EF; }
    body, p, span, label, div { color: #3D2817; }

    h1, h2, h3, h4 {
        color: #3D2817 !important;
        font-family: 'Cormorant Garamond', 'Georgia', serif !important;
        letter-spacing: 0.5px;
    }
    .stCaption, [data-testid="stCaptionContainer"] p {
        color: #7A5C3F !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 12px !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #3D2817 0%, #2A1B0F 100%);
    }
    [data-testid="stSidebar"] * { color: #FAF6EF !important; }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #C9A227 !important;
        font-family: 'Cormorant Garamond', serif !important;
        letter-spacing: 1px;
    }
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stRadio label,
    [data-testid="stSidebar"] .stTextInput label {
        color: #C9A227 !important;
        font-family: 'Montserrat', sans-serif !important;
        font-size: 11px !important;
        letter-spacing: 2px !important;
        text-transform: uppercase !important;
    }

    .stButton > button {
        background-color: #3D2817 !important;
        color: #C9A227 !important;
        border: 1px solid #C9A227 !important;
        font-family: 'Cormorant Garamond', serif !important;
        font-weight: 600 !important;
        letter-spacing: 3px !important;
        text-transform: uppercase;
        padding: 12px 24px !important;
        border-radius: 2px !important;
    }
    .stButton > button:hover {
        background-color: #C9A227 !important;
        color: #3D2817 !important;
    }

    .brand-header {
        text-align: center;
        padding: 28px 0 20px 0;
        border-bottom: 2px solid #C9A227;
        margin-bottom: 28px;
    }
    .brand-header h1 {
        color: #3D2817 !important;
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 46px !important;
        font-weight: 600 !important;
        letter-spacing: 10px;
        margin: 0;
    }
    .brand-header .subtitle {
        color: #7A5C3F;
        font-family: 'Montserrat', sans-serif;
        font-size: 11px;
        letter-spacing: 6px;
        text-transform: uppercase;
        margin-top: 10px;
    }
    .brand-header .monogram {
        color: #C9A227;
        font-size: 18px;
        letter-spacing: 14px;
        margin-top: 12px;
    }

    .stTextArea textarea {
        background-color: #FFFFFF !important;
        border: 1px solid #C9A227 !important;
        border-radius: 2px !important;
        font-family: 'Cormorant Garamond', serif !important;
        font-size: 15px !important;
        color: #3D2817 !important;
        line-height: 1.75 !important;
    }

    .stSelectbox > div > div {
        background-color: #FAF6EF !important;
        border-color: #C9A227 !important;
    }

    [data-testid="stAlert"] {
        background-color: #FAF6EF !important;
        border: 1px solid #C9A227 !important;
        border-left: 4px solid #C9A227 !important;
    }
    [data-testid="stAlert"] * { color: #3D2817 !important; }

    hr { border-color: #C9A227 !important; }

    .section-label {
        font-family: 'Montserrat', sans-serif;
        font-size: 11px;
        letter-spacing: 3px;
        text-transform: uppercase;
        color: #C9A227;
        margin: 18px 0 10px 0;
        padding-bottom: 4px;
        border-bottom: 1px solid #C9A227;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="brand-header">
    <h1>VIC CLIENTELING</h1>
    <div class="subtitle">GenAI Prompt Engine</div>
    <div class="monogram">◆ ◆ ◆</div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# Data
# ============================================================
CRM_SUBJECTS = [
    "1. Private Collection Previews & Early Access",
    "2. Exclusive VIP Events & Salon Experiences",
    "3. Bespoke & Made-to-Order Consultations",
    "4. Milestone & Life-Event Recognition",
    "5. Curated Styling & Wardrobe Edits",
    "6. After-Sales Care, Repairs & Maintenance",
    "7. Restock & Wishlist Alerts",
    "8. Travel & Destination Concierge Outreach",
    "9. Client Advisor Introduction & Transition",
    "10. Quiet Re-Engagement (Lapsed VIP Check-Ins)",
]

CRM_ANGLES = {
    "1. Private Collection Previews & Early Access": {
        "opening": {
            "en": "Before the collection reaches the floor, I wanted to offer you a private preview.",
            "zh_hant": "在系列正式陳列之前，我想先邀請您蒞臨私人預覽。",
            "zh_hans": "在系列正式陈列之前，我想先邀请您莅临私人预览。",
        },
        "cta": {
            "en": "I would be glad to arrange a private viewing at your convenience, including a quiet hour before opening if you prefer.",
            "zh_hant": "如您方便，我可為您安排私人鑑賞時段；若您偏好更安靜的環境，亦可安排開店前的專屬時段。",
            "zh_hans": "如您方便，我可为您安排私人鉴赏时段；若您偏好更安静的环境，亦可安排开店前的专属时段。",
        },
    },
    "2. Exclusive VIP Events & Salon Experiences": {
        "opening": {
            "en": "We are hosting an intimate salon evening for a small circle of clients, and your presence would mean a great deal.",
            "zh_hant": "我們正為少數尊貴客戶舉辦一場私密沙龍晚宴，若您能撥冗出席，將是我們的榮幸。",
            "zh_hans": "我们正为少数尊贵客户举办一场私密沙龙晚宴，若您能拨冗出席，将是我们的荣幸。",
        },
        "cta": {
            "en": "May I reserve a place for you?",
            "zh_hant": "可否為您預留席位？",
            "zh_hans": "可否为您预留席位？",
        },
    },
    "3. Bespoke & Made-to-Order Consultations": {
        "opening": {
            "en": "A bespoke piece is not ordered — it is composed, over a conversation about how you live.",
            "zh_hant": "訂製之作並非訂購而得——它源於一場關於您生活方式的對話。",
            "zh_hans": "订制之作并非订购而得——它源于一场关于您生活方式的对话。",
        },
        "cta": {
            "en": "I would be glad to schedule a private consultation with our atelier specialist.",
            "zh_hant": "我很樂意為您安排與工坊專家的私人諮詢。",
            "zh_hans": "我很乐意为您安排与工坊专家的私人咨询。",
        },
    },
    "4. Milestone & Life-Event Recognition": {
        "opening": {
            "en": "I was thinking of you this week, and of the milestones you have shared with us over the years.",
            "zh_hant": "這週我想起您，以及您這些年與我們分享的每個重要時刻。",
            "zh_hans": "这周我想起您，以及您这些年与我们分享的每个重要时刻。",
        },
        "cta": {
            "en": "It would be my pleasure to prepare something special, purely as a small token of our regard.",
            "zh_hant": "若蒙您允許，我希望能為您備上一份心意，聊表我們的敬意。",
            "zh_hans": "若蒙您允许，我希望能为您备上一份心意，聊表我们的敬意。",
        },
    },
    "5. Curated Styling & Wardrobe Edits": {
        "opening": {
            "en": "I have put together a small edit for you, drawn from the pieces I know you wear most.",
            "zh_hant": "我為您整理了一份小選輯，取自我所知您最常穿著的單品。",
            "zh_hans": "我为您整理了一份小选辑，取自我所知您最常穿着的单品。",
        },
        "cta": {
            "en": "Would you like me to send the lookbook through, or walk you through it in the salon?",
            "zh_hant": "您希望我將造型冊發送給您，還是在沙龍中為您逐一介紹？",
            "zh_hans": "您希望我将造型册发送给您，还是在沙龙中为您逐一介绍？",
        },
    },
    "6. After-Sales Care, Repairs & Maintenance": {
        "opening": {
            "en": "I was reviewing your pieces and thought this might be the right moment to offer a spa treatment or servicing.",
            "zh_hant": "我正檢視您的收藏，覺得此刻或許適合為您安排一次護理或保養服務。",
            "zh_hans": "我正检视您的收藏，觉得此刻或许适合为您安排一次护理或保养服务。",
        },
        "cta": {
            "en": "Our atelier can collect and return the piece within the usual turnaround — shall I arrange it?",
            "zh_hant": "我們的工坊可在一般工期內取件並送回，可否為您安排？",
            "zh_hans": "我们的工坊可在一般工期内取件并送回，可否为您安排？",
        },
    },
    "7. Restock & Wishlist Alerts": {
        "opening": {
            "en": "A piece you had expressed interest in has just arrived, and I wanted you to be the first to know.",
            "zh_hant": "您曾表示興趣的一件作品剛剛到店，我想第一時間通知您。",
            "zh_hans": "您曾表示兴趣的一件作品刚刚到店，我想第一时间通知您。",
        },
        "cta": {
            "en": "Shall I reserve it for your viewing?",
            "zh_hant": "可否為您預留鑑賞？",
            "zh_hans": "可否为您预留鉴赏？",
        },
    },
    "8. Travel & Destination Concierge Outreach": {
        "opening": {
            "en": "I noticed you may be travelling soon, and wanted to connect you with our boutique there.",
            "zh_hant": "我留意到您或許即將出行，希望能為您聯繫當地精品店。",
            "zh_hans": "我留意到您或许即将出行，希望能为您联系当地精品店。",
        },
        "cta": {
            "en": "Would a private appointment at your destination be helpful?",
            "zh_hant": "在您的目的地安排一場私人預約，是否方便？",
            "zh_hans": "在您的目的地安排一场私人预约，是否方便？",
        },
    },
    "9. Client Advisor Introduction & Transition": {
        "opening": {
            "en": "I would like to personally introduce a colleague who will be looking after you going forward, chosen carefully to match your tastes.",
            "zh_hant": "我想親自向您介紹一位今後將為您服務的同事，她/他經細心挑選，以契合您的品味。",
            "zh_hans": "我想亲自向您介绍一位今后将为您服务的同事，她/他经细心挑选，以契合您的品味。",
        },
        "cta": {
            "en": "Would you be open to a brief introduction over coffee in the salon?",
            "zh_hant": "您是否願意在沙龍中以一杯咖啡的時間，讓我們為您介紹？",
            "zh_hans": "您是否愿意在沙龙中以一杯咖啡的时间，让我们为您介绍？",
        },
    },
    "10. Quiet Re-Engagement (Lapsed VIP Check-Ins)": {
        "opening": {
            "en": "It has been some months since we last spoke, and you crossed my mind — I hope this finds you well.",
            "zh_hant": "距離上次聯絡已有一段時日，我忽然想起您——盼您一切安好。",
            "zh_hans": "距离上次联络已有一段时日，我忽然想起您——盼您一切安好。",
        },
        "cta": {
            "en": "There is no occasion behind this note — only a quiet invitation to visit when it suits you.",
            "zh_hant": "此訊並無特別事由——僅是一份輕聲邀請，待您方便時蒞臨。",
            "zh_hans": "此讯并无特别事由——仅是一份轻声邀请，待您方便时莅临。",
        },
    },
}

FASHION_BRANDS = [
    "Louis Vuitton", "Hermès", "Chanel", "Dior", "Gucci", "Prada",
    "Saint Laurent", "Burberry", "Fendi", "Balenciaga", "Celine",
    "Bottega Veneta", "Loewe", "Givenchy", "Valentino", "Versace",
    "Giorgio Armani", "Alexander McQueen", "Moncler", "Brunello Cucinelli",
    "Balmain", "Dolce & Gabbana", "Tom Ford", "Cartier", "Rolex",
    "Ralph Lauren", "Calvin Klein", "Tommy Hilfiger", "Coach", "Chloé",
    "Alaïa", "Acne Studios", "Comme des Garçons", "Carolina Herrera",
    "Ferragamo", "Tod's", "Longchamp", "Dsquared2",
]

BEAUTY_BRANDS = [
    "La Mer", "Estée Lauder", "SkinCeuticals", "CeraVe", "Clinique",
    "Olay", "Neutrogena", "NIVEA", "Cetaphil", "Aveeno",
    "Vaseline", "Drunk Elephant", "Augustinus Bader", "La Prairie",
    "Shiseido", "SK-II", "LANEIGE", "Sulwhasoo", "M.A.C Cosmetics",
    "NARS", "Charlotte Tilbury", "Fenty Beauty", "Rare Beauty",
    "YSL Beauty", "Dior Beauty", "Chanel Beauty", "Armani Beauty",
    "Bobbi Brown", "Lancôme", "Huda Beauty", "Anastasia Beverly Hills",
    "Laura Mercier", "Innisfree", "The Body Shop", "Bath & Body Works",
    "Diptyque", "Prada Beauty", "K18", "Living Proof", "Too Faced",
    "Smashbox", "Morphe", "KIKO MILANO", "Rimmel", "essence",
    "Aquaphor", "Jergens", "Gold Bond", "Victoria Beckham Beauty",
    "Westman Atelier", "Valmont", "Tata Harper",
]

FASHION_PRODUCTS = [
    {
        "name": "Signature Leather Tote",
        "collection": "Icons",
        "story": {
            "en": "A structured leather tote, hand-finished with the maison's signature saddle-stitch — the same stitch that has carried the atelier's reputation for generations.",
            "zh_hant": "結構化皮革托特包，以品牌標誌性鞍縫手工完成——同一針法，承載工坊世代聲譽。",
            "zh_hans": "结构化皮革托特包，以品牌标志性鞍缝手工完成——同一针法，承载工坊世代声誉。",
        },
    },
    {
        "name": "Cashmere Travel Set",
        "collection": "Travel",
        "story": {
            "en": "A cashmere travel set, woven in the maison's historic atelier and finished with hand-rolled edges — made for the client who moves between cities.",
            "zh_hant": "喀什米爾旅行套裝，於品牌歷史工坊織造，並以手工捲邊完成——為穿梭城市的客戶而設。",
            "zh_hans": "喀什米尔旅行套装，于品牌历史工坊织造，并以手工卷边完成——为穿梭城市的客户而设。",
        },
    },
    {
        "name": "Allocation-Only Timepiece",
        "collection": "Haute Horlogerie",
        "story": {
            "en": "An allocation-only timepiece, released in a strictly limited series and reserved for the maison's most established clients.",
            "zh_hant": "配額限定腕錶，以嚴格限量系列發佈，專為品牌最資深客戶保留。",
            "zh_hans": "配额限定腕表，以严格限量系列发布，专为品牌最资深客户保留。",
        },
    },
]

BEAUTY_PRODUCTS = [
    {
        "name": "Renewing Night Serum",
        "collection": "Skincare",
        "story": {
            "en": "A renewing night serum, formulated with the maison's signature botanical complex and tested over twelve weeks.",
            "zh_hant": "賦活夜間精華，以品牌標誌性植物複合物配方，經十二週測試。",
            "zh_hans": "赋活夜间精华，以品牌标志性植物复合物配方，经十二周测试。",
        },
    },
    {
        "name": "Signature Eau de Parfum",
        "collection": "Fragrance",
        "story": {
            "en": "The maison's signature eau de parfum, built around a single rare flower and layered with warm woods.",
            "zh_hant": "品牌標誌性淡香精，以單一珍稀花卉為核心，疊加溫暖木質調。",
            "zh_hans": "品牌标志性淡香精，以单一珍稀花卉为核心，叠加温暖木质调。",
        },
    },
    {
        "name": "Velvet Lip Collection",
        "collection": "Makeup",
        "story": {
            "en": "A velvet lip collection, released in seasonal editions and finished with the maison's signature embossing.",
            "zh_hant": "絲絨唇妝系列，以季節限定版本發佈，並以品牌標誌性壓印完成。",
            "zh_hans": "丝绒唇妆系列，以季节限定版本发布，并以品牌标志性压印完成。",
        },
    },
]

# ============================================================
# Logic
# ============================================================
def pick_product(category, crm_subject):
    base = FASHION_PRODUCTS if category == "Fashion" else BEAUTY_PRODUCTS
    if "Restock" in crm_subject or "Wishlist" in crm_subject:
        return base[2]
    if "Travel" in crm_subject:
        return base[1]
    return base[0]


def template_message(crm_subject, lang, brand, category, product):
    salutation = {
        "en": "Dear client,",
        "zh_hant": "尊敬的客戶：",
        "zh_hans": "尊敬的客户：",
    }[lang]
    opening = CRM_ANGLES[crm_subject]["opening"][lang]
    story = product["story"][lang]
    cta = CRM_ANGLES[crm_subject]["cta"][lang]
    optout = {
        "en": "If you would prefer not to receive these notes, just let me know and I will adjust.",
        "zh_hant": "如您不欲接收此類訊息，請告知，我會為您調整聯絡安排。",
        "zh_hans": "如您不愿接收此类信息，请告知，我会为您调整联络安排。",
    }[lang]
    intro = {
        "en": f"I am writing from {brand}.",
        "zh_hant": f"我來自 {brand}，特此致函。",
        "zh_hans": f"我来自 {brand}，特此致函。",
    }[lang]
    return f"{salutation}\n\n{intro} {opening}\n\n{story}\n\n{cta}\n\n{optout}"


def llm_message(crm_subject, lang_label, brand, category, product, client, model):
    prompt = f"""You are a senior clienteling manager for {brand}, a luxury {category.lower()} maison.

CRM OUTREACH SUBJECT: {crm_subject}
OUTREACH ANGLE: {CRM_ANGLES[crm_subject]['opening']['en']}

FEATURED PIECE:
- {product['name']} ({product['collection']})
- Storytelling (English): {product['story']['en']}
- Storytelling (Traditional Chinese): {product['story']['zh_hant']}
- Storytelling (Simplified Chinese): {product['story']['zh_hans']}

HARD RULES:
1. No price, currency, discount, promotion, or availability language.
2. No invented specifications, materials, or history beyond the storytelling above.
3. No exclamation marks, no superlatives.
4. 60–1200 characters.
5. End with a soft opt-out line.
6. Tone: restrained, peer-to-peer, not salesy.
7. Write only in {lang_label}. Do not mix languages.

Return only the message body — no preamble, no quotes."""
    resp = client.chat.completions.create(
        model=model,
        temperature=0.4,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content.strip()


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


# ============================================================
# Sidebar
# ============================================================
with st.sidebar:
    st.markdown("### Configuration")

    category = st.radio(
        "Brand category",
        ["Fashion", "Beauty"],
        horizontal=True,
    )

    brand_pool = FASHION_BRANDS if category == "Fashion" else BEAUTY_BRANDS
    default_brand = brand_pool[0]

    brand = st.selectbox(
        f"{category} brand (type to search)",
        brand_pool,
        index=0,
        help="Start typing to filter the list.",
    )

    crm_subject = st.selectbox(
        "CRM outreach subject",
        CRM_SUBJECTS,
    )

    lang_label = st.radio(
        "Language",
        ["English", "繁體中文", "简体中文"],
        horizontal=True,
    )
    lang = {"English": "en", "繁體中文": "zh_hant", "简体中文": "zh_hans"}[lang_label]

    st.markdown("---")
    st.markdown("### API (optional)")
    provider = st.selectbox("Provider", ["Template (no key)", "DeepSeek", "OpenAI"])
    api_key = ""
    model = ""
    if provider != "Template (no key)":
        api_key = st.text_input("API key", type="password")
        model = "deepseek-chat" if provider == "DeepSeek" else "gpt-4o-mini"
    st.caption("Template mode runs with no key. Retrieval and guardrails are identical.")

# ============================================================
# Main
# ============================================================
col1, col2 = st.columns([1, 2])

with col1:
    st.markdown('<div class="section-label">Outreach Brief</div>', unsafe_allow_html=True)
    st.markdown(f"**Brand:** {brand}")
    st.markdown(f"**Category:** {category}")
    st.markdown(f"**Subject:** {crm_subject}")
    st.markdown(f"**Language:** {lang_label}")
    generate = st.button("Generate Outreach", type="primary", use_container_width=True)

with col2:
    if generate:
        product = pick_product(category, crm_subject)

        st.markdown('<div class="section-label">Featured Piece</div>', unsafe_allow_html=True)
        st.markdown(f"**{product['name']}** · {product['collection']}")
        st.caption(product["story"][lang])

        client = None
        if provider != "Template (no key)" and api_key:
            from openai import OpenAI
            base = "https://api.deepseek.com" if provider == "DeepSeek" else None
            client = OpenAI(api_key=api_key, base_url=base)

        with st.spinner("Composing…"):
            msg = (
                llm_message(crm_subject, lang_label, brand, category, product, client, model)
                if client
                else template_message(crm_subject, lang, brand, category, product)
            )

        st.markdown('<div class="section-label">WeCom Message</div>', unsafe_allow_html=True)
        st.text_area("Copy-ready", msg, height=300, label_visibility="collapsed")

        st.markdown('<div class="section-label">Compliance Check</div>', unsafe_allow_html=True)
        issues = guardrails(msg)
        if issues:
            for i in issues:
                st.error(i)
        else:
            st.success("All guardrails pass")
    else:
        st.info("Select a category, a brand, and a CRM outreach subject, then press Generate.")
