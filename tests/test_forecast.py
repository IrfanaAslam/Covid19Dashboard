# Unit tests for forecast module
from src.forecast import forecast_country
import pandas as pd

def test_forecast_output():
    df = pd.DataFrame({
        'date': pd.date_range(start='2020-01-01', periods=10),
        'new_cases': [10,20,30,20,10,15,25,35,30,20]
    })
    result = forecast_country(df, periods=5)
    assert not result.empty
    assert 'yhat' in result.columns
