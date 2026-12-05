# Australia Wildfire Dashboard
# Student: MC 641495 Li Hongda

from pathlib import Path

import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / 'Historical_Wildfires.csv')
df['Month'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True).dt.month_name()
df['Year'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True).dt.year

app = dash.Dash(__name__)
app.config.suppress_callback_exceptions = True

app.layout = html.Div(children=[
    html.H1(
        'Australia Wildfire Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 26},
    ),
    html.Div([
        html.Div([
            html.H2('Select Region:', style={'margin-right': '2em'}),
            dcc.RadioItems(
                [
                    {'label': 'New South Wales', 'value': 'NSW'},
                    {'label': 'Northern Territory', 'value': 'NT'},
                    {'label': 'Queensland', 'value': 'QL'},
                    {'label': 'South Australia', 'value': 'SA'},
                    {'label': 'Tasmania', 'value': 'TA'},
                    {'label': 'Victoria', 'value': 'VI'},
                    {'label': 'Western Australia', 'value': 'WA'},
                ],
                value='NSW',
                id='region',
                inline=True,
            ),
        ]),
        html.Div([
            html.H2('Select Year:', style={'margin-right': '2em'}),
            dcc.Dropdown(sorted(df['Year'].unique()), value=2005, id='year'),
        ]),
        html.Div([
            html.Div([], id='plot1'),
            html.Div([], id='plot2'),
        ], style={'display': 'flex'}),
    ]),
])


@app.callback(
    [
        Output(component_id='plot1', component_property='children'),
        Output(component_id='plot2', component_property='children'),
    ],
    [
        Input(component_id='region', component_property='value'),
        Input(component_id='year', component_property='value'),
    ],
)
def reg_year_display(input_region, input_year):
    if input_region is None or input_year is None:
        return dash.no_update, dash.no_update
    region_data = df[df['Region'] == input_region]
    y_r_data = region_data[region_data['Year'] == input_year]
    est_data = y_r_data.groupby('Month')['Estimated_fire_area'].mean().reset_index()
    fig1 = px.pie(
        est_data,
        values='Estimated_fire_area',
        names='Month',
        title=f'{input_region}: Monthly Average Estimated Fire Area in year {input_year}',
    )
    veg_data = y_r_data.groupby('Month')['Count'].mean().reset_index()
    fig2 = px.bar(
        veg_data,
        x='Month',
        y='Count',
        title=f'{input_region}: Average Count of Pixels for Presumed Vegetation Fires in year {input_year}',
    )
    return [dcc.Graph(figure=fig1), dcc.Graph(figure=fig2)]


if __name__ == '__main__':
    app.run(debug=False)

