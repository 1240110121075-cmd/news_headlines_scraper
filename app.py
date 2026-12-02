
import streamlit as st
import pandas as pd
from scraper import scrape_news

st.set_page_config(
    page_title="News Intelligence",
    page_icon="📰",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: white;
}
h1, h2, h3, p, label {
    color: #ffffff !important;
}
.news-card {
    background: #17233b;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
    border: 1px solid #293957;
}
.stat-card {
    background: #17233b;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("📰 NEWS INTELLIGENCE")
st.caption("Real-Time News Headlines Web Scraper")

if "news" not in st.session_state:
    st.session_state.news = pd.DataFrame()

if st.button("🔄 Fetch Latest News"):
    with st.spinner("Collecting news headlines..."):
        st.session_state.news = scrape_news()

news = st.session_state.news

if not news.empty:

    st.markdown("## 📊 Dashboard Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f'<div class="stat-card"><h2>{len(news)}</h2><p>Total Headlines</p></div>',
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            '<div class="stat-card"><h2>BBC</h2><p>News Source</p></div>',
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            '<div class="stat-card"><h2>Live</h2><p>Scraper Status</p></div>',
            unsafe_allow_html=True
        )

    st.markdown("## 🔍 Search Headlines")

    search = st.text_input(
        "Enter keyword to search news"
    )

    filtered = news.copy()

    if search:
        filtered = filtered[
            filtered["Headline"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.markdown("## 🗞️ Latest Headlines")

    st.write(f"Showing {len(filtered)} headlines")

    for _, row in filtered.iterrows():

        st.markdown(
            f"""
            <div class="news-card">
                <h3>{row['Headline']}</h3>
                <p>📰 {row['Source']}</p>
                <p>📅 {row['Published Date']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.link_button(
            "Read Full Article ↗",
            row["Link"]
        )

    csv = filtered.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Download News CSV",
        data=csv,
        file_name="news_headlines.csv",
        mime="text/csv"
    )

else:
    st.info(
        "Click Fetch Latest News to collect the latest headlines."
    )
