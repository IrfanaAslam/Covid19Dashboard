# Vaccination data loader and forecast
import pandas as pd
from .forecast import forecast_country

def load_vaccination_data(path):
    df = pd.read_csv(path)
    df['date'] = pd.to_datetime(df['date'])
    return df

def get_country_vaccination(df, country):
    return df[df['location']==country].sort_values('date')

def forecast_vaccination(df_country, periods=30):
    df = df_country.rename(columns={'date':'ds','people_vaccinated':'y'})[['ds','y']]
    return forecast_country(df, periods=periods)
