# Main Streamlit app file (UI + Tabs + Forecasting + Vaccination + News + Auth)
import streamlit as st
from news_sentiment import fetch_rss_news

st.header("📰 COVID-19 News Sentiment (Free Unlimited RSS)")

with st.spinner("Fetching latest COVID-19 news…"):
    df_news = fetch_rss_news()

if len(df_news) == 0:
    st.warning("No news available right now.")
else:
    st.subheader("Sentiment Summary")
    sentiment_counts = df_news["sentiment_label"].value_counts()

    st.bar_chart(sentiment_counts)

    st.subheader("Latest News")
    for _, row in df_news.iterrows():
        st.markdown(f"### [{row['title']}]({row['url']})")
        st.markdown(f"**Sentiment:** {row['sentiment_label']} ({row['sentiment_score']:.2f})")
        st.markdown(f"**Source:** {row['source']}")
        st.markdown(f"{row['description']}")
        st.markdown("---")
