# Module 05 Final Project - Part 02 Creating Dashboard with Plotly and Dash
# Student: MC 641495 Li Hongda

from pathlib import Path

import dash
from dash import dcc, html, no_update
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parent
data = pd.read_csv(BASE_DIR / 'automobile-sales.csv')

app = dash.Dash(__name__)
app.title = 'Automobile Statistics Dashboard'

year_list = sorted(data['Year'].dropna().astype(int).unique().tolist())

app.layout = html.Div([
    html.H1(
        'Automobile Sales Statistics Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 30},
    ),
    html.Div([
        html.Label('Select Statistics:'),
        dcc.Dropdown(
            id='select-statistics',
            options=[
                {'label': 'Yearly Statistics', 'value': 'Yearly Statistics'},
                {'label': 'Recession Period Statistics', 'value': 'Recession Period Statistics'},
            ],
            value='Yearly Statistics',
            placeholder='Select a report type',
        ),
    ]),
    html.Div(dcc.Dropdown(
        id='select-year',
        options=[{'label': year, 'value': year} for year in year_list],
        value=year_list[0],
    )),
    html.Div([
        html.Div(id='output-container', className='chart-item', style={'display': 'block'}),
    ]),
])


@app.callback(
    Output(component_id='select-year', component_property='disabled'),
    Input(component_id='select-statistics', component_property='value'),
)
def update_input_container(selected_statistics):
    return selected_statistics != 'Yearly Statistics'


@app.callback(
    Output(component_id='output-container', component_property='children'),
    [
        Input(component_id='select-statistics', component_property='value'),
        Input(component_id='select-year', component_property='value'),
    ],
)
def update_output_container(selected_statistics, input_year):
    if selected_statistics == 'Recession Period Statistics':
        recession_data = data[data['Recession'] == 1]

        yearly_rec = recession_data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        R_chart1 = dcc.Graph(figure=px.line(
            yearly_rec,
            x='Year',
            y='Automobile_Sales',
            title='Average Automobile Sales Fluctuation over Recession Period',
        ))

        average_sales = (
            recession_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()
        )
        R_chart2 = dcc.Graph(figure=px.bar(
            average_sales,
            x='Vehicle_Type',
            y='Automobile_Sales',
            title='Average Number of Vehicles Sold by Vehicle Type during Recessions',
        ))

        exp_rec = (
            recession_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        )
        R_chart3 = dcc.Graph(figure=px.pie(
            exp_rec,
            values='Advertising_Expenditure',
            names='Vehicle_Type',
            title='Total Expenditure Share by Vehicle Type during Recessions',
        ))

        unemp_data = (
            recession_data.groupby(['unemployment_rate', 'Vehicle_Type'])['Automobile_Sales']
            .mean().reset_index()
        )
        R_chart4 = dcc.Graph(figure=px.bar(
            unemp_data,
            x='unemployment_rate',
            y='Automobile_Sales',
            color='Vehicle_Type',
            labels={
                'unemployment_rate': 'Unemployment Rate',
                'Automobile_Sales': 'Average Automobile Sales',
            },
            title='Effect of Unemployment Rate on Vehicle Type and Sales',
        ))

        return [
            html.Div(className='chart-item', children=[R_chart1, R_chart2],
                     style={'display': 'flex'}),
            html.Div(className='chart-item', children=[R_chart3, R_chart4],
                     style={'display': 'flex'}),
        ]

    if selected_statistics == 'Yearly Statistics' and input_year is not None:
        yearly_data = data[data['Year'] == int(input_year)]

        yas = data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        Y_chart1 = dcc.Graph(figure=px.line(
            yas,
            x='Year',
            y='Automobile_Sales',
            title='Yearly Automobile Sales for the Whole Period',
        ))

        mas = data.groupby('Month')['Automobile_Sales'].sum().reset_index()
        Y_chart2 = dcc.Graph(figure=px.line(
            mas,
            x='Month',
            y='Automobile_Sales',
            title='Total Monthly Automobile Sales',
        ))

        avr_vdata = (
            yearly_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()
        )
        Y_chart3 = dcc.Graph(figure=px.bar(
            avr_vdata,
            x='Vehicle_Type',
            y='Automobile_Sales',
            title=f'Average Vehicles Sold by Vehicle Type in the year {input_year}',
        ))

        exp_data = (
            yearly_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        )
        Y_chart4 = dcc.Graph(figure=px.pie(
            exp_data,
            values='Advertising_Expenditure',
            names='Vehicle_Type',
            title='Total Advertisement Expenditure for Each Vehicle',
        ))

        return [
            html.Div(className='chart-item', children=[Y_chart1, Y_chart2],
                     style={'display': 'flex'}),
            html.Div(className='chart-item', children=[Y_chart3, Y_chart4],
                     style={'display': 'flex'}),
        ]

    return no_update


if __name__ == '__main__':
    app.run(debug=False)
