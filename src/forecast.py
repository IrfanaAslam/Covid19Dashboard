# Prophet forecasting module
from prophet import Prophet

def forecast_country(df_country, periods=30, y_col='new_cases'):
    df = df_country[['date', y_col]].rename(columns={'date':'ds', y_col:'y'})
    model = Prophet(daily_seasonality=True)
    model.fit(df)
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)
    return forecast

def multi_country_forecast(df_all, countries, periods=30, y_col='new_cases'):
    res = {}
    for c in countries:
        dfc = df_all[df_all['country']==c].sort_values('date')
        if dfc.empty or dfc[y_col].sum() == 0:
            continue
        res[c] = forecast_country(dfc[['date', y_col]], periods=periods)
    return res
