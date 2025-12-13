import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px
from prophet import Prophet
from news_sentiment import fetch_rss_news

# ------------------ Sidebar Optional Login ------------------
st.sidebar.subheader("Login (Optional)")
username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")
st.sidebar.button("Login")

# ------------------ Hero Section ------------------
st.markdown("""
# 🌍 COVID-19 Global Analytics Dashboard
**Real-time analytics, AI forecasting, and news sentiment analysis**

**Tech Stack:** Python · Streamlit · Plotly · Prophet · Pandas · NLP · Docker
""")

# ------------------ Generate Sample COVID-19 Data ------------------
dates = pd.date_range(end=datetime.today(), periods=100)
countries = ["USA", "India", "Brazil"]

# COVID cases
data_list = []
for country in countries:
    cases = np.cumsum(np.random.randint(50, 500, size=len(dates)))
    deaths = np.cumsum(np.random.randint(1, 20, size=len(dates)))
    recovered = np.cumsum(np.random.randint(20, 400, size=len(dates)))
    active = cases - deaths - recovered
    for i in range(len(dates)):
        data_list.append({
            "date": dates[i],
            "country": country,
            "cases": cases[i],
            "deaths": deaths[i],
            "recovered": recovered[i],
            "active": active[i]
        })
df = pd.DataFrame(data_list)

# Vaccination data
vacc_data = []
for country in countries:
    vaccinated = np.cumsum(np.random.randint(100, 1000, size=len(dates)))
    for i in range(len(dates)):
        vacc_data.append({
            "date": dates[i],
            "country": country,
            "vaccinated": vaccinated[i]
        })
df_vacc = pd.DataFrame(vacc_data)

# ------------------ KPI Cards ------------------
kpis = {
    "total_cases": df["cases"].sum(),
    "total_deaths": df["deaths"].sum(),
    "total_recovered": df["recovered"].sum(),
    "active_cases": df["active"].sum()
}

col1, col2, col3, col4 = st.columns(4)
def kpi_card(label, value):
    st.markdown(f"""
    <div style="
        background:#1A1D23;
        padding:20px;
        border-radius:15px;
        text-align:center;
        animation: fadeIn 1s;">
        <h4>{label}</h4>
        <h2 style='color:#4F8BF9'>{value:,}</h2>
    </div>
    """, unsafe_allow_html=True)

kpi_card("Total Cases", kpis["total_cases"])
kpi_card("Deaths", kpis["total_deaths"])
kpi_card("Recovered", kpis["total_recovered"])
kpi_card("Active", kpis["active_cases"])

# ------------------ Forecasting Section ------------------
st.subheader("🔮 Forecasting")
forecast_days = st.slider("Forecast Days", 7, 90, 30)
weekly_season = st.checkbox("Enable Weekly Seasonality", True)
country = st.selectbox("Select Country", df["country"].unique())

df_country = df[df["country"] == country][["date", "cases"]].rename(columns={"date":"ds", "cases":"y"})
model = Prophet(daily_seasonality=True, weekly_seasonality=weekly_season)
model.fit(df_country)
future = model.make_future_dataframe(periods=forecast_days)
forecast = model.predict(future)
st.line_chart(forecast.set_index("ds")[["yhat", "yhat_lower", "yhat_upper"]])

# ------------------ Comparative Country Chart ------------------
st.subheader("🌍 Country Comparison")
selected = st.multiselect("Compare Countries", df["country"].unique(), default=df["country"].unique()[:3])
fig = px.line(df[df["country"].isin(selected)], x="date", y="cases", color="country")
st.plotly_chart(fig, use_container_width=True)

# ------------------ Vaccination Section ------------------
st.subheader("💉 Vaccination Analytics")
fig_vac = px.line(df_vacc[df_vacc["country"].isin(selected)], x="date", y="vaccinated", color="country")
st.plotly_chart(fig_vac, use_container_width=True)

# ------------------ News Sentiment ------------------
st.header("📰 COVID-19 News Sentiment (Free Unlimited RSS)")
with st.spinner("Fetching latest COVID-19 news…"):
    df_news = fetch_rss_news()

if len(df_news) > 0:
    pos = (df_news.sentiment_label=="Positive").sum()
    neg = (df_news.sentiment_label=="Negative").sum()
    neu = (df_news.sentiment_label=="Neutral").sum()
    st.metric("🟢 Positive", pos)
    st.metric("🔴 Negative", neg)
    st.metric("⚪ Neutral", neu)

    st.subheader("Latest News")
    for _, row in df_news.iterrows():
        st.markdown(f"### [{row['title']}]({row['url']})")
        st.markdown(f"**Sentiment:** {row['sentiment_label']} ({row['sentiment_score']:.2f})")
        st.markdown(f"**Source:** {row['source']}")
        st.markdown(f"{row['description']}")
        st.markdown("---")
else:
    st.warning("No news available right now.")

# ------------------ Download CSV ------------------
st.subheader("📥 Download COVID Data")
csv = df.to_csv(index=False)
st.download_button("Download CSV", csv, "covid_report.csv", "text/csv")
