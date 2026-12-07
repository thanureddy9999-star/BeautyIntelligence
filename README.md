# BeautyIntelligence

### Decoding the skincare consumer.

### Live Interactive Dashboard

[Explore BeautyIntelligence →](https://beautyintelligence.streamlit.app/)

Explore Singapore skincare search trends, competitive positioning, consumer sentiment and data-driven marketing opportunities through an interactive analytics platform.

An independent consumer and market intelligence project exploring Singapore's skincare landscape through search behaviour, competitive positioning, retail intelligence and natural language processing.

## Business Objective

How can dermatological beauty brands identify emerging consumer interests, strengthen competitive positioning and translate research signals into measurable marketing opportunities?

## Project at a Glance

- 3,915 Google Trends index observations
- 15 search terms across 261 weeks
- 1,134 historical consumer reviews analysed
- 40 reviewed products across five brands
- 1,703 detected review-aspect pairs
- Five captured retail listings and four provisional records
- Seven interactive intelligence modules

## Intelligence Modules

| Module | Purpose |
|---|---|
| Executive Overview | Key findings and commercial hypotheses |
| Market Intelligence | Skincare concerns and ingredient trends |
| Competitive Intelligence | Brand search positioning and momentum |
| Retail Intelligence | Pricing, promotions and product positioning |
| Consumer Voice | NLP-driven sentiment and aspect analysis |
| Strategic Opportunities | Evidence-led marketing experiments |
| Methodology | Research design, validation and limitations |

## Key Research Findings

- Skin barrier search interest increased 181.1% annually, from a low baseline.
- Sensitive skin search interest increased 114.5% annually.
- CeraVe search interest increased 60.2% annually.
- Pigmentation search interest increased 56.5% in the latest 13 weeks compared with the equivalent prior-year period.
- Effectiveness, texture and skin compatibility were frequently detected themes in historical consumer reviews.

## Strategic Opportunities

1. Build Your Barrier - Educational marketing and routine discovery for CeraVe.
2. Beyond the Dark Spot - Concern-led versus ingredient-led messaging for La Roche-Posay.
3. Find Your Skincare Fit - Texture demonstrations and clearer product-selection guidance.

Each opportunity is framed as a testable hypothesis with proposed audiences, channels, experiment designs and performance indicators.

## Technology Stack

- Python
- Pandas
- Google Trends
- Transformer-based sentiment classification
- Keyword and clause-based aspect analysis
- Plotly
- Streamlit

## Data Sources

- Google Trends: Singapore search-interest data
- Watsons Singapore: Selected retail product listings
- McAuley Lab Amazon Reviews 2023: Historical consumer review research

## Research Limitations

Search interest does not represent sales, market share or purchase intent. Google Trends groups are independently normalized.

Historical Amazon reviews have unspecified geography and unequal, non-random samples. They are not representative of current Singapore consumers.

Sentiment model agreement with rating-derived labels was 80.69%, below the majority-class baseline of 84.13%. Model outputs and aspect estimates should therefore be interpreted as exploratory signals.

Four retail records remain provisional. Proposed marketing experiments require local validation before commercial implementation.

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    streamlit run app.py

## About the Project

This project combines computer science, consumer analytics and marketing strategy to demonstrate how technical research can inform commercial decision-making.

Independent portfolio research. Not affiliated with, commissioned by or endorsed by L'Oreal or the brands analysed.

## Public Release Note

Detailed retailer records are excluded from this public
release. The Retail Intelligence section presents the
research methodology and coverage instead.
