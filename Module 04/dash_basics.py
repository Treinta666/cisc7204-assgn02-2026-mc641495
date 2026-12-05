# Dash Basics - HTML and Core Components
# Student: MC 641495 Li Hongda

from pathlib import Path

import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html

BASE_DIR = Path(__file__).resolve().parent
airline_data = pd.read_csv(
    BASE_DIR / 'airline_data.csv',
    encoding='ISO-8859-1',
    dtype={
        'Div1Airport': str,
        'Div1TailNum': str,
        'Div2Airport': str,
        'Div2TailNum': str,
    },
)

data = airline_data.sample(n=500, random_state=42)

fig = px.pie(
    data,
    values='Flights',
    names='DistanceGroup',
    title='Distance group proportion by flights',
)

app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1(
        'Airline On-time Performance Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 50},
    ),
    html.P(
        'Proportion of distance group (250 mile distance interval group) by flights.',
        style={'textAlign': 'center', 'color': '#F57241'},
    ),
    dcc.Graph(figure=fig),
])

if __name__ == '__main__':
    app.run(debug=False)
