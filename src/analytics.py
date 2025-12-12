# KPI calculations, charts, summaries
import plotly.express as px

def compute_kpis(df):
    kpis = {
        'total_cases': int(df['cases'].sum()),
        'total_deaths': int(df['deaths'].sum()),
        'total_recovered': int(df['recovered'].sum()),
        'active_cases': int(df['cases'].sum() - df['deaths'].sum() - df['recovered'].sum())
    }
    return kpis

def plot_timeseries(df, y='cases', title='Cases over Time'):
    fig = px.line(df, x='date', y=y, title=title)
    return fig
