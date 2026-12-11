# app.py — VIC Clienteling & GenAI Prompt Engine
# Runs on Streamlit Community Cloud. Template mode = no API key needed.
import re
import streamlit as st

st.set_page_config(page_title="VIC Clienteling Copilot", page_icon="◆", layout="wide")
st.title("◆ VIC Clienteling Copilot")
st.caption("WeCom outreach + cross-sell recommendations · EN / 繁中 / 简中 · with compliance guardrails")

# ---------- Mock data ----------
SEGMENTS = {
    "High-Frequency Leather Goods Buyer": {
        "profile": "Buys leather goods every 6–8 weeks · avg spend $8K · loves new arrivals",
        "affinity": ["leather goods", "new arrivals"],
        "interests": ["handbags", "accessories", "craftsmanship"],
    },
    "Dormant VIP": {
        "profile": "LTV > $200K · no purchase in 6+ months · previously top-tier",
        "affinity": ["haute horlogerie", "high jewellery"],
        "interests": ["investment", "collector", "exclusive access"],
    },
    "Emerging High-Spender": {
        "profile": "2–3 purchases in 12 months · avg $15K · growing wallet share",
        "affinity": ["fine watches", "jewellery"],
        "interests": ["milestone", "gifting", "travel"],
    },
    "Anniversary / Milestone Buyer": {
        "profile": "Purchases tied to milestones · responds to storytelling",
        "affinity": ["high jewellery", "dress watches"],
        "interests": ["anniversary", "gifting"],
    },
}

CAMPAIGNS = ["Lunar New Year 2026", "SS26 Launch", "AW26 Launch", "Private Preview", "Anniversary Collection"]
LANGS = {"English": "en", "繁體中文": "zh_hant", "简体中文": "zh_hans"}

CATALOG = [
    {
        "name": "Aerofoil Chronograph 42", "collection": "Aerofoil",
        "tags": ["sport", "motorsport", "collector", "fine watches"],
        "story": {
            "en": "The Aerofoil Chronograph draws its case architecture from wind-tunnel testing, with a skeletonised bridge echoing 1960s endurance racers.",
            "zh_hant": "Aerofoil 計時腕錶的錶殼結構源自風洞測試，鏤空橋板呼應 1960 年代耐力賽車。",
            "zh_hans": "Aerofoil 计时腕表的表壳结构源自风洞测试，镂空桥板呼应 1960 年代耐力赛车。",
        },
    },
    {
        "name": "Nocturne Ultra-Thin 39", "collection": "Nocturne",
        "tags": ["evening", "formal", "collector", "dress watches"],
        "story": {
            "en": "The Nocturne Ultra-Thin is a study in restraint: 39 mm at 6.8 mm, with a lacquered dial fired in three passes.",
            "zh_hant": "Nocturne 超薄腕錶是一場關於克制的練習：39 毫米、僅 6.8 毫米厚，漆面錶盤經三道燒製。",
            "zh_hans": "Nocturne 超薄腕表是一场关于克制的练习：39 毫米、仅 6.8 毫米厚，漆面表盘经三道烧制。",
        },
    },
    {
        "name": "Meridian GMT Worldtimer", "collection": "Meridian",
        "tags": ["travel", "business", "frequent flyer", "fine watches"],
        "story": {
            "en": "The Meridian GMT tracks a second time zone through a single crown position, with a city ring listing 24 destinations.",
            "zh_hant": "Meridian GMT 以單一錶冠追蹤第二時區，城市環列出 24 個目的地。",
            "zh_hans": "Meridian GMT 以单一表冠追踪第二时区，城市环列出 24 个目的地。",
        },
    },
    {
        "name": "Éclat Serti 33", "collection": "Éclat",
        "tags": ["gifting", "anniversary", "high jewellery", "evening"],
        "story": {
            "en": "The Éclat Serti sets its stones along the bezel curve rather than the case line, so the light travels with the wrist.",
            "zh_hant": "Éclat Serti 的寶石沿錶圈弧線、而非錶殼線條鑲嵌，讓光隨手腕流動。",
            "zh_hans": "Éclat Serti 的宝石沿表圈弧线、而非表壳线条镶嵌，让光随手腕流动。",
        },
    },
    {
        "name": "Abyss Diver 300", "collection": "Abyss",
        "tags": ["sport", "water", "daily", "first luxury watch"],
        "story": {
            "en": "The Abyss Diver is the maison's entry into serious tool watches, with a ceramic unidirectional bezel.",
            "zh_hant": "Abyss Diver 是品牌進軍專業工具腕錶之作，配陶瓷單向旋轉錶圈。",
            "zh_hans": "Abyss Diver 是品牌进军专业工具腕表之作，配陶瓷单向旋转表圈。",
        },
    },
]

# ---------- Retrieval ----------
def retrieve(segment: str, campaign: str):
    keys = [k.lower() for k in SEGMENTS[segment]["interests"] + SEGMENTS[segment]["affinity"]]
    scored = []
    for p in CATALOG:
        haystack = " ".join(p["tags"] + [p["collection"], p["name"]]).lower()
        score = sum(1 for k in keys if k in haystack)
        scored.append((score, p))
    scored.sort(key=lambda x: -x[0])
    return [p for _, p in scored[:3]]

# ---------- Template generation (no API key) ----------
def template_message(segment, campaign, lang, product):
    salutation = {"en": "Dear client,", "zh_hant": "您好：", "zh_hans": "您好："}[lang]
    body = {
        "en": f"With {campaign} approaching, I wanted to share the {product['name']} from the {product['collection']} collection.",
        "zh_hant": f"適逢 {campaign}，我想與您分享 {product['collection']} 系列的 {product['name']}。",
        "zh_hans": f"适逢 {campaign}，我想与您分享 {product['collection']} 系列的 {product['name']}。",
    }[lang]
    cta = {
        "en": "I can arrange a private viewing at your convenience.",
        "zh_hant": "如您方便，我可為您安排私人鑑賞時段。",
        "zh_hans": "如您方便，我可为您安排私人鉴赏时段。",
    }[lang]
    optout = {
        "en": "If you would prefer not to receive these notes, just let me know.",
        "zh_hant": "如您不欲接收此類訊息，請告知。",
        "zh_hans": "如您不愿接收此类信息，请告知。",
    }[lang]
    return f"{salutation}\n\n{body}\n\n{cta}\n\n{optout}"

# ---------- LLM generation ----------
def llm_message(segment, campaign, lang, product, client, model):
    prompt = f"""You are a senior luxury clienteling manager writing a WeCom message.

CLIENT SEGMENT: {segment}
- {SEGMENTS[segment]['profile']}
- Affinity: {', '.join(SEGMENTS[segment]['affinity'])}
- Interests: {', '.join(SEGMENTS[segment]['interests'])}

CAMPAIGN: {campaign}
PRODUCT: {product['name']} ({product['collection']})
Storytelling: {product['story'][lang]}

HARD RULES:
1. No price, discount, promotion, or availability language.
2. No invented specifications.
3. 60–1200 characters.
4. End with a soft opt-out line.
5. Tone: restrained, peer-to-peer, not salesy.
6. Write in {lang}.

Return only the message body."""
    resp = client.chat.completions.create(
        model=model, temperature=0.4,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content.strip()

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

# ---------- UI ----------
with st.sidebar:
    st.header("Configuration")
    seg = st.selectbox("VIC segment", list(SEGMENTS.keys()))
    camp = st.selectbox("Campaign", CAMPAIGNS)
    lang_label = st.radio("Language", list(LANGS.keys()), horizontal=True)
    lang = LANGS[lang_label]
    st.divider()
    st.subheader("API (optional)")
    provider = st.selectbox("Provider", ["Template (no key)", "DeepSeek", "OpenAI"])
    api_key = ""
    model = ""
    if provider != "Template (no key)":
        api_key = st.text_input("API key", type="password")
        model = "deepseek-chat" if provider == "DeepSeek" else "gpt-4o-mini"
    st.caption("Template mode runs with no key. Retrieval and guardrails are identical.")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Segment profile")
    st.markdown(f"**{seg}**")
    st.caption(SEGMENTS[seg]["profile"])
    st.write("Affinity:", ", ".join(SEGMENTS[seg]["affinity"]))
    st.write("Interests:", ", ".join(SEGMENTS[seg]["interests"]))
    generate = st.button("Generate", type="primary", use_container_width=True)

with col2:
    if generate:
        products = retrieve(seg, camp)
        top = products[0]
        st.subheader("Retrieved product")
        st.markdown(f"**{top['name']}** · {top['collection']}")
        st.caption(top["story"][lang])

        client = None
        if provider != "Template (no key)" and api_key:
            from openai import OpenAI
            base = "https://api.deepseek.com" if provider == "DeepSeek" else None
            client = OpenAI(api_key=api_key, base_url=base)

        with st.spinner("Generating…"):
            msg = llm_message(seg, camp, lang, top, client, model) if client else template_message(seg, camp, lang, top)

        st.subheader("WeCom message")
        st.text_area("Copy-ready", msg, height=280)

        st.subheader("Compliance check")
        issues = guardrails(msg)
        if issues:
            for i in issues:
                st.error(i)
        else:
            st.success("All guardrails pass")
    else:
        st.info("Select a segment and press Generate.")
