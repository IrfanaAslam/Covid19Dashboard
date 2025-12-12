# Unit tests for vaccination module
from src.vaccinations import forecast_vaccination
import pandas as pd

def test_vaccination_forecast():
    df = pd.DataFrame({
        'date': pd.date_range('2020-01-01', periods=10),
        'people_vaccinated': range(10)
    })
    result = forecast_vaccination(df)
    assert not result.empty
