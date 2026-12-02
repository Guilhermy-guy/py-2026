import plotly.express as px
from plotly.graph_objects import Figure
from functions.data import download_data

def plot_history(ticker:str) -> Figure:

  df = download_data('BTC-USD')

  fig = px.line(
      df,
      x = 'Date',
      y = 'Close'
  )

  return fig