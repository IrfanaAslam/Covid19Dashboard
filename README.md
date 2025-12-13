# 🌍 COVID-19 Global Analytics Dashboard

![COVID Dashboard Banner](https://covid19dashboard-jav6fm3bsbtbvbsuyu6s2h.streamlit.app/)

**Portfolio-ready COVID-19 Dashboard built with Python & Streamlit.**
Real-time analytics, AI-powered forecasting, and news sentiment analysis, all in a sleek, interactive interface.

---

## 🚀 Features

* **Dynamic KPIs**: Total Cases, Deaths, Recovered, Active Cases
* **Forecasting**: AI-driven Prophet model predicts COVID cases for selected countries
* **Comparative Country Charts**: Visualize multiple countries’ COVID trends
* **Vaccination Analytics**: Track vaccination progress over time
* **News Sentiment Analysis**: Free unlimited COVID news from RSS feeds with sentiment classification
* **CSV Download**: Export COVID data for offline analysis
* **Dark Mode & Animations**: Sleek UI with styled buttons and cards
* **Portfolio-ready Design**: Fully interactive and visually appealing

---

## 🎨 Screenshots

### Main Dashboard

![Dashboard Screenshot](https://covid19dashboard-jav6fm3bsbtbvbsuyu6s2h.streamlit.app/)

### Forecasting Section

![Forecasting Screenshot](https://covid19dashboard-jav6fm3bsbtbvbsuyu6s2h.streamlit.app/)

### News Sentiment

![News Sentiment Screenshot](https://covid19dashboard-jav6fm3bsbtbvbsuyu6s2h.streamlit.app/)

*(Replace placeholder images with your actual screenshots or GIFs.)*

---

## 🛠 Tech Stack

* **Frontend & Dashboard:** [Streamlit](https://streamlit.io/)
* **Data Handling:** [Pandas](https://pandas.pydata.org/)
* **Visualization:** [Plotly](https://plotly.com/python/)
* **Forecasting:** [Prophet](https://facebook.github.io/prophet/)
* **NLP Sentiment Analysis:** [VADER Sentiment](https://github.com/cjhutto/vaderSentiment)
* **RSS Parsing:** [Feedparser](https://pythonhosted.org/feedparser/)
* **Python Version:** 3.10+

---

## ⚡ Installation

1. Clone the repository:

```bash
git clone https://github.com/IrfanaAslam/Covid19Dashboard.git
cd Covid19Dashboard/src
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the dashboard:

```bash
streamlit run app_streamlit.py
```

---

## 🌐 Live Demo

* *(Optional: Add link if deployed on Streamlit Cloud or Heroku)*
  [View Live Dashboard](https://covid19dashboard-jav6fm3bsbtbvbsuyu6s2h.streamlit.app/)

---

## 📊 Sample Data

* Uses **generated sample COVID & vaccination data** so it runs immediately without CSV files.
* Includes multiple countries and 100 days of synthetic data for **portfolio demonstration purposes**.

---

## 📝 Usage

* Select a country to see its **forecast and KPI metrics**.
* Use the **multi-country selector** to compare trends.
* Scroll down to view **vaccination analytics** and **news sentiment**.
* Download COVID data using the **CSV download button**.

---

## 🎯 Future Improvements

* Integrate **real-time COVID APIs** for live data
* Add **interactive maps** for geographic insights
* Enhance **user authentication** and multi-user support
* Add **custom theme selector**

---

## 📂 Project Structure

```
Covid19Dashboard/
│
├─ src/
│  ├─ app_streamlit.py       # Main dashboard
│  ├─ news_sentiment.py      # RSS news + sentiment analysis
│  ├─ forecast.py            # Prophet forecasting functions
│  └─ vaccinations.py        # Vaccination forecasting functions
│
├─ requirements.txt
└─ .env.example
```

---

## 📈 Contributing

Contributions are welcome! If you want to **enhance the dashboard** or add new features:

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a pull request

---

## 👩‍💻 About Me

**Irfana Aslam** – Data Scientist & Python Developer.
Passionate about **data visualization, machine learning, and portfolio-ready projects**.

* [GitHub](https://github.com/IrfanaAslam)
* [LinkedIn](https://www.linkedin.com/in/irfana-aslam/)
* [Portfolio](https://covid19dashboard-jav6fm3bsbtbvbsuyu6s2h.streamlit.app/)

---

## 📄 License

This project is licensed under the **MIT License
