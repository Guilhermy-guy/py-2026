import plotly.express as px
from functions.data import download_data

df = download_data('BTC-USD')

px.line(
    df,
    x = 'Date'
    y = 'Close'
)