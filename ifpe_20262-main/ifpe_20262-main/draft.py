import plotly.graph_objects as go
from functions.data import download_data

df = download_data('AMD')

df['MA7'] = df['Close'].rolling(7).mean()
df['MA72'] = df['Close'].rolling(7).mean()

fig = go.Figure()