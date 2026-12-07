import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="BeautyIntelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

GREEN = "#397E70"
DARK = "#183C34"
CREAM = "#F8F6F1"

st.markdown("""
<style>
.block-container {
    padding-top: 1.7rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}
h1, h2, h3 {
    font-family: Georgia, serif !important;
    font-weight: 500 !important;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #DFE5DD;
    padding: 16px;
    border-radius: 12px;
}
section[data-testid="stSidebar"] {
    border-right: 1px solid #DCE4DB;
}
</style>
""", unsafe_allow_html=True)

px.defaults.color_discrete_sequence = [GREEN, "#C98272", "#A5B5A4", "#C5A36A", "#657C91"]
px.defaults.template = "plotly_white"

def show_chart(fig, **kwargs):
    fig.update_layout(paper_bgcolor=CREAM, plot_bgcolor=CREAM,
                      font=dict(color=DARK), hoverlabel=dict(bgcolor="white"))
    st.plotly_chart(fig, **kwargs)

@st.cache_data
def load_data(filename):
    return pd.read_csv(DATA / filename)

review_counts = load_data("sentiment_counts.csv")
reviews = review_counts.loc[review_counts.index.repeat(review_counts["count"])].drop(columns="count").reset_index(drop=True)
aspect_counts = load_data("aspect_counts.csv")
aspects = aspect_counts.loc[aspect_counts.index.repeat(aspect_counts["count"])].drop(columns="count").reset_index(drop=True)


with st.sidebar:
    st.markdown("## BEAUTY / INTELLIGENCE")
    st.caption("INDEPENDENT RESEARCH · 2026")
    st.divider()

    page = st.radio(
        "RESEARCH MODULES",
        [
            "Executive Overview",
            "Market Intelligence",
            "Competitive Intelligence",
            "Retail Intelligence",
            "Consumer Voice",
            "Strategic Opportunities",
            "Methodology"
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.caption(
        "Independent portfolio research. "
        "Not affiliated with L'Oréal."
    )

if page == "Executive Overview":

    st.caption("01 / EXECUTIVE INTELLIGENCE")

    st.title("Decoding the skincare consumer.")

    st.markdown(
        "An integrated intelligence platform exploring "
        "Singapore skincare search trends, retail positioning "
        "and historical consumer experiences."
    )

    st.divider()

    a, b, c, d = st.columns(4)

    a.metric("Search observations", "3,915")
    b.metric("Reviews analysed", f"{len(reviews):,}")
    c.metric("Brands", reviews["brand"].nunique())
    d.metric("Captured retail listings", 5)
    d.caption(f"9 selected listings, including provisional records")

    st.write("")

    st.caption("KEY MARKET SIGNALS / SINGAPORE")
    with st.container(border=True):
        a, b, c = st.columns(3)
        a.metric("Skin barrier", "+181.1%")
        a.caption("Annual search-interest growth from a low baseline.")
        b.metric("CeraVe", "+60.2%")
        b.caption("Annual brand search-interest growth.")
        c.metric("Pigmentation", "+56.5%")
        c.caption("Latest 13 weeks versus the same period last year.")
        st.markdown("**Commercial hypothesis:** Test barrier education for CeraVe and concern-led pigmentation discovery for La Roche-Posay.")
    st.caption("Google Trends · Singapore · periods ending November 2026. Relative search interest, not sales.")
    st.divider()

    left, right = st.columns([1.2, 1])

    with left:
        st.subheader("What reviewers discuss")

        coverage = (
            aspects["aspect"]
            .value_counts()
            .rename_axis("Aspect")
            .reset_index(name="Reviews")
        )

        fig = px.bar(
            coverage,
            x="Reviews",
            y="Aspect",
            orientation="h",
            text="Reviews",
            color_discrete_sequence=[GREEN]
        )

        fig.update_traces(
            textposition="outside",
            cliponaxis=False
        )

        fig.update_layout(
            height=390,
            paper_bgcolor=CREAM,
            plot_bgcolor=CREAM,
            yaxis=dict(autorange="reversed"),
            xaxis_title=None,
            yaxis_title=None,
            margin=dict(l=0, r=45, t=10, b=10),
            font=dict(color=DARK)
        )

        show_chart(fig, width="stretch")

        st.caption(
            "Keyword-detected review-aspect pairs. "
            "A review may mention multiple aspects."
        )

    with right:
        st.subheader("How review text is classified")

        sentiment = (
            reviews["model_sentiment"]
            .value_counts()
            .rename_axis("Sentiment")
            .reset_index(name="Reviews")
        )

        fig = px.pie(
            sentiment,
            names="Sentiment",
            values="Reviews",
            hole=0.68,
            color="Sentiment",
            color_discrete_map={
                "Positive": GREEN,
                "Neutral": "#C5C9BF",
                "Negative": "#C98272"
            }
        )

        fig.update_layout(
            height=390,
            paper_bgcolor=CREAM,
            font=dict(color=DARK),
            legend=dict(orientation="h", y=-0.05),
            margin=dict(l=10, r=10, t=10, b=10)
        )

        show_chart(fig, width="stretch")

        st.caption(
            "Transformer-classified sentiment. "
            "Historical Amazon sample; geography unspecified."
        )

    st.info(
        "Research signals are exploratory. Search interest "
        "is not sales or market share. Historical Amazon "
        "reviews are not confirmed Singapore reviews. "
        "Four retail records remain provisional."
    )


elif page == "Market Intelligence":
    st.caption("02 / MARKET INTELLIGENCE · SINGAPORE")
    st.title("What consumers are searching for.")
    group = st.radio("Explore", ["Concerns", "Ingredients"], horizontal=True)
    key = group.lower()
    trends = load_data("skincare_" + key + ".csv")
    summary = load_data(key + "_summary.csv").rename(columns={"Unnamed: 0":"Term"})
    momentum = load_data(key + "_momentum.csv").rename(columns={"Unnamed: 0":"Term"})
    terms = st.multiselect("Search terms", list(trends.columns[1:]), default=list(trends.columns[1:]))
    if terms:
        show_chart(px.line(trends, x="date", y=terms, labels={"value":"Search interest index", "variable":"Term"}), width="stretch")
    st.subheader("Annual growth versus recent momentum")
    merged = summary.merge(momentum, on="Term")
    show_chart(px.scatter(merged, x="yoy_growth_pct", y="seasonal_yoy_pct", text="Term", hover_data=["zero_weeks_pct"], labels={"yoy_growth_pct":"52-week YoY growth (%)", "seasonal_yoy_pct":"13-week seasonal YoY (%)"}), width="stretch")
    st.dataframe(merged.round(2), hide_index=True, width="stretch")
    st.markdown("**Business implication:** Pigmentation and skin barrier merit further investigation because both show annual and seasonally matched recent growth. Ceramides have a very low search baseline; large percentage changes are unstable.")
    st.caption("Google Trends, Singapore, November 2021–November 2026. Relative indices, not search counts. Concerns and ingredients were normalized separately.")

elif page == "Competitive Intelligence":
    st.caption("03 / COMPETITIVE INTELLIGENCE · SINGAPORE")
    st.title("The competitive landscape.")
    b = load_data("brands_summary.csv").rename(columns={"Unnamed: 0":"Brand"})
    m = load_data("brands_momentum.csv").rename(columns={"Unnamed: 0":"Brand"})
    t = load_data("derma_brands.csv")
    selected = st.multiselect("Brands", list(t.columns[1:]), default=list(t.columns[1:]))
    if selected:
        show_chart(px.line(t,x="date",y=selected,labels={"value":"Search interest index","variable":"Brand"}),width="stretch")
    share = b.melt(id_vars="Brand",value_vars=["previous_search_share_pct","latest_search_share_pct"],var_name="Period",value_name="Share")
    share["Period"] = share["Period"].map({"previous_search_share_pct":"Previous 52 weeks","latest_search_share_pct":"Latest 52 weeks"})
    show_chart(px.bar(share,x="Brand",y="Share",color="Period",barmode="group",labels={"Share":"Selected-brand search share (%)"}),width="stretch")
    st.dataframe(b.merge(m,on="Brand").round(2),hide_index=True,width="stretch")
    st.markdown("**Business implication:** CeraVe gained search share while La Roche-Posay lost share within the five-brand comparison. Investigate differentiated acquisition strategies rather than assuming portfolio-wide growth.")
    st.caption("Search share is calculated only among these five terms. It is not market share or revenue share.")

elif page == "Retail Intelligence":
    st.caption("04 / RETAIL INTELLIGENCE")
    st.title("Pricing and product positioning.")
    st.info("Detailed retailer records are retained in the private research version.")
    st.subheader("Research methodology")
    st.markdown("""
    - Product and competitor benchmarking
    - Regular versus promotional pricing
    - Standardised price per 100 units
    - Consumer rating analysis
    - Evidence quality and validation
    """)
    st.subheader("Research coverage")
    st.metric("Selected product listings", 9)
    st.caption("Five captured listings and four provisional records.")
    st.warning("Unit-price comparisons require comparable units, formulations and promotion eligibility.")

elif page == "Consumer Voice":
    st.caption("05 / CONSUMER VOICE · HISTORICAL AMAZON SAMPLE")
    st.title("Beyond the star rating.")
    brands = st.multiselect("Brands",sorted(reviews.brand.unique()),default=sorted(reviews.brand.unique()))
    r = reviews[reviews.brand.isin(brands)]
    a = load_data("brand_aspect_summary.csv")
    a = a[a.brand.isin(brands)]
    st.metric("Reviews in selection",len(r))
    if not r.empty:
        counts = r.groupby(["brand","model_sentiment"]).size().rename("Reviews").reset_index()
        counts["Percent"] = counts.Reviews / counts.groupby("brand").Reviews.transform("sum") * 100
        show_chart(px.bar(counts,x="brand",y="Percent",color="model_sentiment",color_discrete_map={"Positive":GREEN,"Neutral":"#C5C9BF","Negative":"#C98272"},hover_data=["Reviews"]),width="stretch")
    st.subheader("Aspect-level friction")
    hide = st.checkbox("Hide low-sample aspect estimates",value=True)
    if hide: a = a[a.low_sample_flag.astype(str).str.lower().isin(["false", "0"])]
    if not a.empty:
        matrix = a.pivot(index="aspect",columns="brand",values="negative_pct")
        show_chart(px.imshow(matrix,text_auto=".1f",aspect="auto",color_continuous_scale="OrRd",zmin=0,zmax=100,labels={"color":"Negative (%)"}),width="stretch")
    st.dataframe(a[["brand","aspect","reviews_mentioning_aspect","mention_rate_pct","positive_pct","negative_pct","neutral_pct","mixed_pct","low_sample_flag"]],hide_index=True,width="stretch")
    st.caption("Historical Amazon reviews (2006–2023), geography unspecified. Unequal brand and product samples; keyword and clause-based sentiment estimates are exploratory, not representative Singapore consumer measurements.")

elif page == "Strategic Opportunities":
    st.caption("06 / STRATEGIC OPPORTUNITIES")
    st.title("From signals to experiments.")
    st.markdown("Three testable marketing hypotheses connecting research signals to acquisition and consumer experience.")
    opportunities = [
        ("01 / CERAVE", "Build your barrier.", "Skin barrier search interest rose 181.11% annually from a low baseline; sensitive skin rose 114.52%.", "Consumers researching dryness, sensitivity and barrier care.", "Educational short-form content and a routine-discovery landing page.", "Instagram Reels, TikTok, Google Search", "Educational creative versus product-led creative; randomize eligible audiences and hold spend and offer constant.", "Purchase conversion rate", "Qualified CTR, routine completion, acquisition cost", "Low search volume; validate demand before scaling."),
        ("02 / LA ROCHE-POSAY", "Beyond the dark spot.", "Pigmentation search interest rose 56.52% in the latest 13 weeks versus the same period last year.", "Consumers researching pigmentation and uneven skin tone.", "Concern-led education connecting skincare questions to relevant product information.", "Google Search, Instagram, retailer landing pages", "Concern-led versus ingredient-led messaging; use the same product, offer and audience.", "Landing-page purchase conversion", "CTR and acquisition cost", "Search growth does not establish purchase intent or product efficacy."),
        ("03 / CONSUMER EXPERIENCE", "Find your skincare fit.", "373 historical reviews mention texture and 321 mention skin compatibility.", "Shoppers uncertain about product feel and suitability.", "Texture demonstrations and clearer product-selection guidance.", "Retail product pages and short-form video", "Validate concerns with Singapore consumers first; then randomize enhanced versus existing product pages.", "Product-page purchase conversion", "Return reasons and post-purchase feedback", "Historical Amazon sample is not geographically representative; aspect attribution is imperfect.")
    ]
    for label, title, evidence, audience, concept, channels, test, primary, secondary, caveat in opportunities:
        with st.container(border=True):
            st.caption(label)
            st.header(title)
            st.markdown("**Research signal:** " + evidence)
            left, right = st.columns(2)
            with left:
                st.markdown("**Proposed audience**")
                st.write(audience)
                st.markdown("**Campaign concept**")
                st.write(concept)
                st.markdown("**Channels:** " + channels)
            with right:
                st.markdown("**Experiment design**")
                st.write(test)
                st.markdown("**Primary KPI:** " + primary)
                st.markdown("**Secondary KPIs:** " + secondary)
            st.caption("Validation requirement: " + caveat)
    st.subheader("Decision framework")
    st.markdown("Predefine the primary KPI, minimum meaningful lift, sample size and test duration using actual baseline performance. Scale only if the result supports the hypothesis and acquisition economics; otherwise refine or stop.")
    st.caption("Proposed campaigns, not official brand campaigns or proven commercial outcomes.")

elif page == "Methodology":
    st.caption("07 / RESEARCH METHODOLOGY")
    st.title("Evidence, methods and limitations.")
    st.subheader("Three independent evidence streams")
    st.markdown("**Search:** 15 terms in three separately normalized Google Trends groups, 261 weeks each (3,915 index observations). Annual and seasonally matched momentum comparisons.\n\n**Retail:** Nine selected Watsons listings; five captured, four provisional. Price normalization by pack unit; missing values retained.\n\n**Reviews:** McAuley Lab Amazon Reviews 2023 dataset. Bounded discovery and extraction, 1,380 collected, 1,134 retained across 40 products. Geography unspecified; non-random, capped and unequal samples.")
    st.subheader("Sentiment benchmark")
    cm = load_data("sentiment_confusion_matrix.csv").set_index("Unnamed: 0")
    total = cm.to_numpy().sum()
    agreement = cm.to_numpy().trace()/total*100
    baseline = cm.sum(axis=1).max()/total*100
    c,d = st.columns(2)
    c.metric("Rating-proxy agreement",f"{agreement:.2f}%")
    d.metric("Majority baseline",f"{baseline:.2f}%")
    show_chart(px.imshow(cm,text_auto=True,labels={"x":"Model prediction","y":"Rating proxy","color":"Reviews"}),width="stretch")
    st.markdown("CardiffNLP Twitter RoBERTa sentiment model; ratings serve as imperfect proxy labels (1–2 negative, 3 neutral, 4–5 positive). Macro F1: 0.5547. Agreement is below the majority baseline; neutral classification is weak. Scores are not calibrated probabilities of correctness.")
    st.warning("The sentiment model underperforms the majority baseline on rating-proxy agreement. Use its outputs for exploratory theme discovery, not definitive brand rankings.")
    st.subheader("Aspect extraction")
    st.markdown("Keyword-based aspect detection, clause sentiment classification and aggregation to unique review-aspect pairs. Multiple aspects in one clause can cause attribution errors. Low-sample estimates are flagged.")
    st.markdown("**Scope:** Independent portfolio research, not affiliated with L’Oréal. No sales, market-share or causal claims. Historical reviews are not evidence of current Singapore consumer sentiment.")
    st.markdown("[Amazon dataset](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023) · [Google Trends](https://trends.google.com/) · [Watsons Singapore](https://www.watsons.com.sg/)")
