# app.py — VIC Clienteling Copilot · Hermès Quiet Luxury Edition
import html
import re
import streamlit as st

st.set_page_config(
    page_title="The Quiet Note · VIC Clienteling",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============ EDITORIAL LUXURY CSS ============
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Inter:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #1F1B16;
}
.stApp {
    background-color: #F5F1EA;
    background-image:
        radial-gradient(circle at 15% 0%, rgba(201,169,97,0.06) 0%, transparent 45%),
        radial-gradient(circle at 85% 100%, rgba(139,111,71,0.05) 0%, transparent 45%);
}
[data-testid="stSidebar"] {
    background-color: #EDE6DA;
    border-right: 1px solid rgba(31,27,22,0.08);
}
[data-testid="stSidebar"] > div:first-child { padding-top: 2rem; }

h1, h2, h3, h4 {
    font-family: 'Cormorant Garamond', Georgia, serif !important;
    font-weight: 400 !important;
    color: #1F1B16 !important;
    letter-spacing: 0.02em;
}
h1 { font-size: 2.6rem !important; line-height: 1.1; }
h2 { font-size: 1.8rem !important; line-height: 1.2; }
h3 { font-size: 1.05rem !important; letter-spacing: 0.14em; text-transform: uppercase; font-weight: 500 !important; }

p, li, label, .stMarkdown, .stMarkdown p {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    line-height: 1.65;
    color: #2A2420;
}
hr, [data-testid="stDivider"] {
    border: none !important;
    border-top: 1px solid rgba(31,27,22,0.12) !important;
    margin: 1.5rem 0 !important;
}
.stButton > button {
    background-color: #1F1B16;
    color: #F5F1EA;
    border: none;
    border-radius: 0;
    padding: 0.85rem 1.5rem;
    font-family: 'Inter', sans-serif;
    font-weight: 400;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    font-size: 0.7rem;
    transition: all 0.3s ease;
}
.stButton > button:hover {
    background-color: #8B6F47;
    color: #F5F1EA;
    border: none;
}
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
    background-color: rgba(255,255,255,0.5) !important;
    border: 1px solid rgba(31,27,22,0.15) !important;
    border-radius: 0 !important;
    color: #1F1B16 !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 300 !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #B8956A !important;
    box-shadow: none !important;
}
label[data-testid="stWidgetLabel"] {
    font-size: 0.62rem !important;
    letter-spacing: 0.25em !important;
    text-transform: uppercase !important;
    color: #8B6F47 !important;
    font-weight: 400 !important;
    margin-bottom: 0.35rem !important;
}
.stRadio > div { gap: 0.4rem; }
.stRadio > div > label {
    background-color: rgba(255,255,255,0.4);
    border: 1px solid rgba(31,27,22,0.1);
    padding: 0.35rem 0.9rem;
    border-radius: 0;
    font-size: 0.7rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    cursor: pointer;
}
#MainMenu, footer { visibility: hidden; }

/* Editorial header */
.editorial-header {
    text-align: center;
    padding: 2.2rem 1rem 1.4rem 1rem;
    border-bottom: 1px solid rgba(31,27,22,0.12);
    margin-bottom: 2rem;
}
.editorial-kicker {
    font-family: 'Inter', sans-serif;
    font-size: 0.62rem;
    letter-spacing: 0.32em;
    text-transform: uppercase;
    color: #8B6F47;
    margin-bottom: 1rem;
}
.editorial-title {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 3rem;
    font-weight: 300;
    color: #1F1B16;
    line-height: 1.05;
    letter-spacing: 0.01em;
    margin: 0;
}
.editorial-subtitle {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-style: italic;
    font-size: 1rem;
    color: #5A4A3A;
    margin-top: 0.7rem;
    font-weight: 300;
}

/* Cards */
.lux-card {
    background-color: rgba(255,255,255,0.45);
    border: 1px solid rgba(31,27,22,0.08);
    padding: 1.6rem 1.4rem;
    margin: 0.85rem 0;
    border-radius: 0;
}
.lux-card-label {
    font-family: 'Inter', sans-serif;
    font-size: 0.6rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: #8B6F47;
    margin-bottom: 0.55rem;
}
.lux-card-title {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 1.45rem;
    font-weight: 400;
    color: #1F1B16;
    line-height: 1.2;
    margin-bottom: 0.45rem;
}
.lux-card-body {
    font-family: 'Inter', sans-serif;
    font-size: 0.86rem;
    font-weight: 300;
    color: #3A3128;
    line-height: 1.65;
}
.product-meta {
    display: flex;
    gap: 0.9rem;
    margin-top: 1rem;
    font-family: 'Inter', sans-serif;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #8B6F47;
}

/* Message */
.message-output {
    background-color: #FAF7F2;
    border-left: 2px solid #B8956A;
    padding: 1.9rem 1.9rem 1.9rem 1.6rem;
    margin: 1.2rem 0;
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 1.08rem;
    line-height: 1.8;
    color: #1F1B16;
    white-space: pre-wrap;
}

/* Compliance */
.compliance-pass {
    border: 1px solid #8B6F47;
    color: #6B5236;
    background-color: rgba(184,149,106,0.08);
    padding: 0.9rem 1.2rem;
    font-family: 'Inter', sans-serif;
    font-size: 0.68rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
}
.compliance-fail {
    border: 1px solid #9B4A3A;
    color: #8A3A2A;
    background-color: rgba(155,74,58,0.06);
    padding: 0.9rem 1.2rem;
    font-family: 'Inter', sans-serif;
    font-size: 0.8rem;
    margin-bottom: 0.5rem;
}

/* Empty state */
.empty-state {
    padding: 3.5rem 2rem;
    text-align: center;
    border: 1px solid rgba(31,27,22,0.1);
    background: rgba(255,255,255,0.3);
}
.empty-state-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.9rem;
    color: #5A4A3A;
    font-style: italic;
    font-weight: 300;
}
.empty-state-sub {
    font-family: 'Inter', sans-serif;
    font-size: 0.68rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #8B6F47;
    margin-top: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# ============ DATA ============
BRAND_LISTS = {
    "Fashion": [
        "Hermès","Louis Vuitton","Chanel","Dior","Gucci","Prada","Saint Laurent",
        "Burberry","Fendi","Balenciaga","Celine","Bottega Veneta","Loewe","Givenchy",
        "Valentino","Versace","Giorgio Armani","Alexander McQueen","Moncler",
        "Brunello Cucinelli","Balmain","Dolce & Gabbana","Tom Ford","Cartier","Rolex",
        "Ralph Lauren","Calvin Klein","Tommy Hilfiger","Coach","Chloé","Alaïa",
        "Acne Studios","Comme des Garçons","Carolina Herrera","Ferragamo","Tod's",
        "Longchamp","Dsquared2",
    ],
    "Beauty": [
        "Estée Lauder","La Mer","SkinCeuticals","CeraVe","Clinique","Olay",
        "Neutrogena","NIVEA","Cetaphil","Aveeno","Vaseline","Drunk Elephant",
        "Augustinus Bader","La Prairie","Shiseido","SK-II","LANEIGE","Sulwhasoo",
        "M.A.C","NARS","Charlotte Tilbury","Fenty Beauty","Rare Beauty","YSL Beauty",
        "Dior Beauty","Chanel Beauty","Armani Beauty","Bobbi Brown","Lancôme",
        "Huda Beauty","Anastasia Beverly Hills","Laura Mercier","Innisfree",
        "The Body Shop","Bath & Body Works","Diptyque","Prada Beauty","K18",
        "Living Proof","Too Faced","Smashbox","Morphe","KIKO MILANO","Rimmel",
        "essence","Aquaphor","Jergens","Gold Bond","Victoria Beckham Beauty",
        "Westman Atelier","Valmont","Tata Harper",
    ],
}

CRM_SUBJECTS = [
    {"en": "Private Collection Previews & Early Access",
     "zh_hant": "私人系列預覽與優先鑑賞", "zh_hans": "私人系列预览与优先鉴赏"},
    {"en": "Exclusive VIP Events & Salon Experiences",
     "zh_hant": "獨家 VIP 活動與沙龍體驗", "zh_hans": "独家 VIP 活动与沙龙体验"},
    {"en": "Bespoke & Made-to-Order Consultations",
     "zh_hant": "訂製與度身諮詢", "zh_hans": "订制与度身咨询"},
    {"en": "Milestone & Life-Event Recognition",
     "zh_hant": "里程碑與人生大事致意", "zh_hans": "里程碑与人生大事致意"},
    {"en": "Curated Styling & Wardrobe Edits",
     "zh_hant": "精選造型與衣櫥策劃", "zh_hans": "精选造型与衣橱策划"},
    {"en": "After-Sales Care, Repairs & Maintenance",
     "zh_hant": "售後保養、維修與維護", "zh_hans": "售后保养、维修与维护"},
    {"en": "Restock & Wishlist Alerts",
     "zh_hant": "補貨與願望清單通知", "zh_hans": "补货与愿望清单通知"},
    {"en": "Travel & Destination Concierge Outreach",
     "zh_hant": "旅程與目的地禮賓問候", "zh_hans": "旅程与目的地礼宾问候"},
    {"en": "Client Advisor Introduction & Transition",
     "zh_hant": "客戶顧問介紹與交接", "zh_hans": "客户顾问介绍与交接"},
    {"en": "Quiet Re-Engagement (Lapsed VIP Check-Ins)",
     "zh_hant": "靜默重新聯繫（沉寂 VIP 問候）", "zh_hans": "静默重新联系（沉寂 VIP 问候）"},
]

SEGMENTS = {
    "High-Frequency Leather Goods Buyer": {
        "profile": "Buys leather goods every 6–8 weeks · avg spend $8K · loves new arrivals",
        "affinity": ["leather goods","new arrivals"],
        "interests": ["handbags","accessories","craftsmanship"],
    },
    "Dormant VIP": {
        "profile": "LTV > $200K · no purchase in 6+ months · previously top-tier",
        "affinity": ["haute horlogerie","high jewellery"],
        "interests": ["investment","collector","exclusive access"],
    },
    "Emerging High-Spender": {
        "profile": "2–3 purchases in 12 months · avg $15K · growing wallet share",
        "affinity": ["fine watches","jewellery"],
        "interests": ["milestone","gifting","travel"],
    },
    "Anniversary / Milestone Buyer": {
        "profile": "Purchases tied to milestones · responds to storytelling",
        "affinity": ["high jewellery","dress watches"],
        "interests": ["anniversary","gifting"],
    },
}

CLIENT_DETAILS = {
    "Upcoming trip to Paris": {
        "en": "she is travelling to Paris in three weeks",
        "zh_hant": "她三星期後會前往巴黎",
        "zh_hans": "她三星期后会前往巴黎"},
    "Past purchase: black leather tote, 6 months ago": {
        "en": "she last purchased the black leather tote six months ago",
        "zh_hant": "她六個月前購入了黑色皮革 tote",
        "zh_hans": "她六个月前购入了黑色皮革 tote"},
    "Size preference: 38 / medium": {
        "en": "her size is 38 and she prefers the medium silhouette",
        "zh_hant": "她的尺碼是 38，偏好中號輪廓",
        "zh_hans": "她的尺码是 38，偏好中号轮廓"},
    "Anniversary next month": {
        "en": "her wedding anniversary is next month",
        "zh_hant": "她的結婚紀念日在下個月",
        "zh_hans": "她的结婚纪念日在下个月"},
    "Dormant 8 months": {
        "en": "she has not visited the boutique in eight months",
        "zh_hant": "她已八個月未踏足專門店",
        "zh_hans": "她已八个月未踏足专门店"},
    "Waiting on a wishlist item": {
        "en": "she has been waiting on a specific piece from her wishlist",
        "zh_hant": "她一直在等願望清單上的一件作品",
        "zh_hans": "她一直在等愿望清单上的一件作品"},
    "New promotion at work": {
        "en": "she was recently promoted at work",
        "zh_hant": "她最近在工作上獲得晉升",
        "zh_hans": "她最近在工作上获得晋升"},
    "Birthday this month": {
        "en": "her birthday is this month",
        "zh_hant": "她的生日就在本月",
        "zh_hans": "她的生日就在本月"},
    "Prefers quiet mornings, no crowd": {
        "en": "she prefers quiet morning appointments with no crowd",
        "zh_hant": "她偏好安靜的上午時段、不喜歡人多",
        "zh_hans": "她偏好安静的上午时段、不喜欢人多"},
    "Attending a gala next month": {
        "en": "she is attending a gala next month",
        "zh_hant": "她下個月將出席一場晚宴",
        "zh_hans": "她下个月将出席一场晚宴"},
}

LANGS = {"English": "en", "繁體中文": "zh_hant", "简体中文": "zh_hans"}

CATALOG_BY_BRAND = {
    "Hermès": [
        {"name": "Birkin 25 Togo Gold", "line": "Birkin",
         "story_en": "A 25 cm Birkin in Togo leather with gold hardware — the piece that carries a lifetime, not a season.",
         "story_hant": "25 公分 Togo 皮革 Birkin，配金色金屬件——此作承載一生，而非一季。",
         "story_hans": "25 公分 Togo 皮革 Birkin，配金色金属件——此作承载一生，而非一季。",
         "tags": ["leather goods","handbags","collector"]},
        {"name": "Kelly 28 Sellier Noir", "line": "Kelly",
         "story_en": "The Sellier construction holds its line for decades — a silhouette built to age, not soften.",
         "story_hant": "Sellier 結構歷經數十年仍守其線條——此輪廓為歲月而設，而非為軟化。",
         "story_hans": "Sellier 结构历经数十年仍守其线条——此轮廓为岁月而设，而非为软化。",
         "tags": ["leather goods","handbags","craftsmanship"]},
        {"name": "Cape Cod Chaîne d'Ancre", "line": "Cape Cod",
         "story_en": "The Chaîne d'Ancre bracelet, first cast in 1938, remains the maison's quietest signature.",
         "story_hant": "Chaîne d'Ancre 手鍊於 1938 年首鑄，至今仍是品牌最安靜的簽名。",
         "story_hans": "Chaîne d'Ancre 手链于 1938 年首铸，至今仍是品牌最安静的签名。",
         "tags": ["fine watches","jewellery","collector"]},
    ],
    "Chanel": [
        {"name": "Classic Flap Medium Caviar", "line": "Classic Flap",
         "story_en": "The caviar leather holds its grain for years; the interlocking CC remains the most legible signature in luxury.",
         "story_hant": "魚子醬皮革歷年保持紋理；雙 C 標誌仍是奢侈品界最易辨識的簽名。",
         "story_hans": "鱼子酱皮革历年保持纹理；双 C 标志仍是奢侈品界最易辨识的签名。",
         "tags": ["leather goods","handbags","collector"]},
        {"name": "Première Chain Watch", "line": "Première",
         "story_en": "A 1987 silhouette that treats the chain as a bracelet first, a timepiece second.",
         "story_hant": "1987 年輪廓，將鏈帶視為手鍊、時計為次。",
         "story_hans": "1987 年轮廓，将链带视为手链、时计为次。",
         "tags": ["fine watches","jewellery","collector"]},
    ],
    "Dior": [
        {"name": "Lady Dior Medium", "line": "Lady Dior",
         "story_en": "The cannage stitching, adapted from Napoleon III chairs, gives the bag a geometry that reads as architecture.",
         "story_hant": "藤格紋車線源自拿破崙三世椅，令手袋的幾何感讀來如建築。",
         "story_hans": "藤格纹车线源自拿破仑三世椅，令手袋的几何感读来如建筑。",
         "tags": ["leather goods","handbags","craftsmanship"]},
        {"name": "J'adore Eau de Parfum", "line": "J'adore",
         "story_en": "A floral bouquet built around ylang-ylang and jasmine — the house's most recognisable olfactory signature.",
         "story_hant": "以依蘭與茉莉為核心的花香——品牌最具辨識度的嗅覺簽名。",
         "story_hans": "以依兰与茉莉为核心的花香——品牌最具辨识度的嗅觉签名。",
         "tags": ["fragrance","gifting"]},
    ],
    "Gucci": [
        {"name": "Horsebit 1955 Mini", "line": "Horsebit 1955",
         "story_en": "The horsebit hardware, first used in 1953, remains the most literal translation of the house's equestrian origins.",
         "story_hant": "馬銜扣五金首用於 1953 年，至今仍是品牌馬術淵源最直接的翻譯。",
         "story_hans": "马衔扣五金首用于 1953 年，至今仍是品牌马术渊源最直接的翻译。",
         "tags": ["leather goods","handbags","craftsmanship"]},
    ],
    "La Mer": [
        {"name": "Crème de la Mer 100ml", "line": "Crème de la Mer",
         "story_en": "The original cream, formulated around the fermented Miracle Broth — the house's first and most enduring gesture.",
         "story_hant": "經典乳霜以發酵 Miracle Broth 為核心配方——品牌最初、也最持久的姿態。",
         "story_hans": "经典乳霜以发酵 Miracle Broth 为核心配方——品牌最初、也最持久的姿态。",
         "tags": ["skincare","craftsmanship","gifting"]},
        {"name": "The Concentrate 50ml", "line": "The Concentrate",
         "story_en": "A barrier serum built for recovery — for skin that has been through something, not for skin that is simply young.",
         "story_hant": "為修復而設的屏障精華——為經歷過風霜的肌膚，而非僅為年輕肌膚。",
         "story_hans": "为修复而设的屏障精华——为经历过风霜的肌肤，而非仅为年轻肌肤。",
         "tags": ["skincare","craftsmanship"]},
    ],
    "Charlotte Tilbury": [
        {"name": "Pillow Talk Lipstick", "line": "Pillow Talk",
         "story_en": "The shade was designed for the hour before sleep — a nude that reads as a mood, not a colour.",
         "story_hant": "此色調為睡前一小時而設——一種讀來如情緒、而非顏色的裸色。",
         "story_hans": "此色调为睡前一小时而设——一种读来如情绪、而非颜色的裸色。",
         "tags": ["makeup","gifting"]},
    ],
    "NARS": [
        {"name": "Orgasm Blush", "line": "Orgasm",
         "story_en": "A peachy-pink with gold shimmer that has held its cult status for three decades without a single reformulation.",
         "story_hant": "帶金緻光澤的蜜桃粉，三十年來未經一次改配方，地位始終如一。",
         "story_hans": "带金致光泽的蜜桃粉，三十年来未经一次改配方，地位始终如一。",
         "tags": ["makeup","collector","gifting"]},
    ],
    "Diptyque": [
        {"name": "Baies Candle 190g", "line": "Baies",
         "story_en": "A blackcurrant and Bulgarian rose accord — the house's quietest introduction to its olfactory world.",
         "story_hant": "黑加侖子與保加利亞玫瑰的和聲——品牌最安靜的嗅覺世界入口。",
         "story_hans": "黑加仑子与保加利亚玫瑰的和声——品牌最安静的嗅觉世界入口。",
         "tags": ["fragrance","gifting","home"]},
    ],
    "Estée Lauder": [
        {"name": "Advanced Night Repair 50ml", "line": "ANR",
         "story_en": "The original repair serum, now in its seventh formulation — a formula that taught the category what 'night repair' could mean.",
         "story_hant": "初代修復精華，如今已進化至第七代配方——教會整個品類「夜間修復」可以意味甚麼。",
         "story_hans": "初代修复精华，如今已进化至第七代配方——教会整个品类「夜间修复」可以意味什么。",
         "tags": ["skincare","craftsmanship","gifting"]},
    ],
}

def get_catalog(brand):
    if brand in CATALOG_BY_BRAND:
        return CATALOG_BY_BRAND[brand]
    return [{
        "name": f"{brand} Signature Piece",
        "line": "Signature",
        "story_en": f"A signature {brand} piece selected for the client's profile — quiet, considered, and built to last.",
        "story_hant": f"為客戶檔案精選的 {brand} 簽名之作——安靜、深思、歷久彌新。",
        "story_hans": f"为客户档案精选的 {brand} 签名之作——安静、深思、历久弥新。",
        "tags": ["signature","collector"],
    }]

def story_for(product, lang):
    key = "story_en" if lang == "en" else ("story_hant" if lang == "zh_hant" else "story_hans")
    return product.get(key, product.get("story_en", ""))

def retrieve(segment, brand):
    products = get_catalog(brand)
    keys = [k.lower() for k in SEGMENTS[segment]["interests"] + SEGMENTS[segment]["affinity"]]
    scored = []
    for p in products:
        haystack = " ".join(p.get("tags", []) + [p.get("line", ""), p.get("name", "")]).lower()
        score = sum(1 for k in keys if k in haystack)
        scored.append((score, p))
    scored.sort(key=lambda x: -x[0])
    return [p for _, p in scored[:3]]

# ============ MESSAGE GENERATION ============
def template_message(brand, subject, detail_key, lang, product):
    detail = CLIENT_DETAILS[detail_key][lang]
    subj = next(s for s in CRM_SUBJECTS if s["en"] == subject)
    subject_text = subj["en"] if lang == "en" else (subj["zh_hant"] if lang == "zh_hant" else subj["zh_hans"])
    story = story_for(product, lang)

    if lang == "en":
        return (
            "Dear client,\n\n"
            f"I hope this note finds you well. Knowing that {detail}, "
            f"I thought immediately of the {product['name']} from {brand}'s {product['line']} line.\n\n"
            f"{story}\n\n"
            f"In the spirit of {subject_text.lower()}, I would be glad to prepare a quiet, private preview "
            f"at your convenience — mornings tend to be the calmest.\n\n"
            "No pressure at all; simply reply and I will arrange whatever suits you best.\n\n"
            "If you would prefer not to receive these notes, just let me know."
        )
    if lang == "zh_hant":
        return (
            "您好：\n\n"
            f"願您一切安好。知道{detail}，我第一時間想起 {brand} {product['line']} 系列的 {product['name']}。\n\n"
            f"{story}\n\n"
            f"適逢「{subject_text}」，如您方便，我樂意為您安排一場安靜的私人預覽——上午時段向來最為從容。\n\n"
            "毫無壓力，只需回覆告知，我會為您安排最合適的方式。\n\n"
            "如您不欲接收此類訊息，請告知。"
        )
    return (
        "您好：\n\n"
        f"愿您一切安好。知道{detail}，我第一时间想起 {brand} {product['line']} 系列的 {product['name']}。\n\n"
        f"{story}\n\n"
        f"适逢「{subject_text}」，如您方便，我乐意为您安排一场安静的私人预览——上午时段向来最为从容。\n\n"
        "毫无压力，只需回复告知，我会为您安排最合适的方式。\n\n"
        "如您不愿接收此类信息，请告知。"
    )

def llm_message(brand, subject, detail_key, lang, product, client, model):
    detail = CLIENT_DETAILS[detail_key][lang]
    lang_name = {"en": "English", "zh_hant": "Traditional Chinese", "zh_hans": "Simplified Chinese"}[lang]
    story = story_for(product, lang)
    prompt = f"""You are a senior luxury clienteling advisor writing ONE WeCom message to ONE real client.
Write it as if to a friend — never a mass blast.

WHAT I ACTUALLY KNOW ABOUT THIS CLIENT: {detail}

BRAND: {brand}
OUTREACH SUBJECT: {subject}
PRODUCT: {product['name']} from the {product['line']} line
Storytelling: {story}

REQUIREMENTS:
1. Open by referencing the specific detail I know about her — do NOT open generically.
2. Tie the product directly to that detail.
3. End with an easy, low-pressure next step (private preview, quiet morning appointment, sharing a lookbook). No urgency, no hard sell.
4. No price, discount, promotion, or availability language.
5. No invented specifications.
6. 90–1000 characters.
7. Close with a soft opt-out line.
8. Tone: restrained, warm, peer-to-peer — a private note, not a campaign.
9. Write in {lang_name}.

Return only the message body."""
    resp = client.chat.completions.create(
        model=model, temperature=0.5,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content.strip()

def guardrails(text):
    issues = []
    if re.search(r"[$€¥£]\s?\d|\b\d{2,3},\d{3}\b", text):
        issues.append("Price or currency token detected")
    if re.search(r"(discount|sale|% off|折扣|優惠|优惠|促銷|促销|立即|限时|限量抢)", text, re.I):
        issues.append("Discount or urgency language detected")
    if not (60 <= len(text) <= 1200):
        issues.append(f"Length {len(text)} outside [60, 1200]")
    if not re.search(r"(prefer not|let me know|請告知|请告知|不欲接收|不愿接收)", text, re.I):
        issues.append("Opt-out line missing")
    return issues

# ============ EDITORIAL HEADER ============
st.markdown("""
<div class="editorial-header">
    <div class="editorial-kicker">VIC Clienteling · Private Notes</div>
    <div class="editorial-title">The Quiet Note</div>
    <div class="editorial-subtitle">A private outreach studio for luxury client advisors</div>
</div>
""", unsafe_allow_html=True)

# ============ SIDEBAR ============
with st.sidebar:
    st.markdown('<div style="font-family:Cormorant Garamond,serif; font-size:1.4rem; margin-bottom:1.5rem;">Configuration</div>', unsafe_allow_html=True)

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-bottom:0.4rem;">Brand Category</div>', unsafe_allow_html=True)
    category = st.selectbox("Category", ["Fashion", "Beauty"], label_visibility="collapsed")

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-top:1rem; margin-bottom:0.4rem;">Search Brand</div>', unsafe_allow_html=True)
    brand_search = st.text_input("Search brand", placeholder="Type to filter…", label_visibility="collapsed")

    options = BRAND_LISTS[category]
    if brand_search:
        filtered = [b for b in options if brand_search.lower() in b.lower()]
        options = filtered if filtered else options

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-top:1rem; margin-bottom:0.4rem;">Brand</div>', unsafe_allow_html=True)
    brand = st.selectbox("Brand", options, label_visibility="collapsed")

    st.markdown('<hr style="border:none; border-top:1px solid rgba(31,27,22,0.12); margin:1.2rem 0;">', unsafe_allow_html=True)

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-bottom:0.4rem;">VIC Segment</div>', unsafe_allow_html=True)
    seg = st.selectbox("Segment", list(SEGMENTS.keys()), label_visibility="collapsed")

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-top:1rem; margin-bottom:0.4rem;">CRM Outreach Subject</div>', unsafe_allow_html=True)
    subject = st.selectbox("Subject", [s["en"] for s in CRM_SUBJECTS], label_visibility="collapsed")

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-top:1rem; margin-bottom:0.4rem;">What I Know About This Client</div>', unsafe_allow_html=True)
    detail_key = st.selectbox("Client detail", list(CLIENT_DETAILS.keys()), label_visibility="collapsed")

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-top:1rem; margin-bottom:0.4rem;">Language</div>', unsafe_allow_html=True)
    lang_label = st.radio("Language", list(LANGS.keys()), horizontal=True, label_visibility="collapsed")
    lang = LANGS[lang_label]

    st.markdown('<hr style="border:none; border-top:1px solid rgba(31,27,22,0.12); margin:1.2rem 0;">', unsafe_allow_html=True)

    st.markdown('<div style="font-family:Inter,sans-serif; font-size:0.6rem; letter-spacing:0.28em; text-transform:uppercase; color:#8B6F47; margin-bottom:0.4rem;">Generation Mode</div>', unsafe_allow_html=True)
    provider = st.selectbox("Provider", ["Template (no key)", "DeepSeek", "OpenAI"], label_visibility="collapsed")
    api_key = ""
    model = ""
    if provider != "Template (no key)":
        api_key = st.text_input("API key", type="password")
        model = "deepseek-chat" if provider == "DeepSeek" else "gpt-4o-mini"

# ============ MAIN ============
col_info, col_gen = st.columns([1, 1.4], gap="large")

with col_info:
    st.markdown(f"""
    <div class="lux-card">
        <div class="lux-card-label">Client Profile</div>
        <div class="lux-card-title">{seg}</div>
        <div class="lux-card-body">{SEGMENTS[seg]['profile']}</div>
    </div>
    <div class="lux-card">
        <div class="lux-card-label">What I Know</div>
        <div class="lux-card-title">A detail, not a data point</div>
        <div class="lux-card-body">{CLIENT_DETAILS[detail_key][lang].capitalize()}.</div>
    </div>
    <div class="lux-card">
        <div class="lux-card-label">Outreach Subject</div>
        <div class="lux-card-title">{subject}</div>
        <div class="lux-card-body">Brand: {brand} · Category: {category}</div>
    </div>
    """, unsafe_allow_html=True)

    generate = st.button("Compose Private Note", use_container_width=True)

with col_gen:
    if generate:
        products = retrieve(seg, brand)
        top = products[0]
        top_story = story_for(top, lang)

        st.markdown(f"""
        <div class="lux-card">
            <div class="lux-card-label">Selected Piece</div>
            <div class="lux-card-title">{top['name']}</div>
            <div class="lux-card-body">{top_story}</div>
            <div class="product-meta">
                <span>{brand}</span>
                <span>·</span>
                <span>{top['line']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        client = None
        if provider != "Template (no key)" and api_key:
            from openai import OpenAI
            base = "https://api.deepseek.com" if provider == "DeepSeek" else None
            client = OpenAI(api_key=api_key, base_url=base)

        with st.spinner("Composing…"):
            msg = llm_message(brand, subject, detail_key, lang, top, client, model) \
                  if client else template_message(brand, subject, detail_key, lang, top)

        st.markdown('<div class="lux-card-label" style="margin-top:1.8rem;">The Private Note</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="message-output">{html.escape(msg)}</div>', unsafe_allow_html=True)

        st.markdown('<div class="lux-card-label" style="margin-top:1.4rem;">Compliance Check</div>', unsafe_allow_html=True)
        issues = guardrails(msg)
        if issues:
            for i in issues:
                st.markdown(f'<div class="compliance-fail">{html.escape(i)}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="compliance-pass">All guardrails pass · ready to send</div>', unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="empty-state">
            <div class="empty-state-title">Begin a private note</div>
            <div class="empty-state-sub">Select a client and a piece · press Compose</div>
        </div>
        """, unsafe_allow_html=True)
