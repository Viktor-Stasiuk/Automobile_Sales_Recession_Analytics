#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import dash
import more_itertools
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.graph_objs as go
import plotly.express as px

# Load the data using pandas
data = pd.read_csv('https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv')

# Initialize the Dash app
app = dash.Dash(__name__)

# Set the title of the dashboard
#app.title = "Automobile Statistics Dashboard"

#---------------------------------------------------------------------------------
# Dropdown options are configured directly inside dcc.Dropdown components
# List of years 
year_list = [i for i in range(1980, 2024, 1)]
#---------------------------------------------------------------------------------------
# Create the layout of the app
app.layout = html.Div([
    # TASK 2.1: Add centered main title with custom color and font size
html.H1(
    "Automobile Sales Statistics Dashboard",
    style={
        'textAlign': 'center',
        'color': '#503D36',
        'font-size': 24
    }
),

#Include style for title
    # TASK 2.2: Report-type dropdown and Year dropdown inside separate divisions
html.Div([
    html.Label("Select Statistics:"),
    dcc.Dropdown(
        id='dropdown-statistics',
        options=[
            {'label': 'Yearly Statistics', 'value': 'Yearly Statistics'},
            {'label': 'Recession Period Statistics', 'value': 'Recession Period Statistics'}
        ],
        placeholder='Select a report type',
        value='Select Statistics',
        style={
            'width': '80%',
            'padding': '3px',
            'font-size': '20px',
            'text-align-last': 'center'
        }
    )
]),

html.Div([
    html.Label("Select Year:"),
    dcc.Dropdown(
        id='select-year',
        options=[{'label': i, 'value': i} for i in year_list],
        placeholder='Select-year',
        value='Select-year',
        style={
            'width': '80%',
            'padding': '3px',
            'font-size': '20px',
            'text-align-last': 'center'
        }
    )
]),

    # TASK 2.3: Output container division for rendering dynamic charts
html.Div([
    html.Div(
        id='output-container',
        className='chart-grid',
        style={'display': 'flex', 'flexDirection': 'column'}
    )
])
])

# TASK 2.4: Callback to enable or disable the year dropdown
@app.callback(
    Output(component_id='select-year', component_property='disabled'),
    Input(component_id='dropdown-statistics', component_property='value')
)
def update_input_container(selected_statistics):
    # Enable year selector only for Yearly Statistics
    if selected_statistics == 'Yearly Statistics':
        return False
    else:
        return True

# TASK 2.4: Callback signature to update output-container children
@app.callback(
    Output(component_id='output-container', component_property='children'),
    [
        Input(component_id='dropdown-statistics', component_property='value'),
        Input(component_id='select-year', component_property='value')
    ]
)
def update_output_container(selected_statistics, input_year):
    if selected_statistics == 'Recession Period Statistics':
        # Filter the data for recession periods
        recession_data = data[data['Recession'] == 1]

#TASK 2.5: Create and display graphs for Recession Report Statistics

# Plot 1: Automobile sales fluctuation over recession period (year-wise line chart)
        yearly_rec = recession_data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        R_chart1 = dcc.Graph(
            figure=px.line(
                yearly_rec,
                x='Year',
                y='Automobile_Sales',
                title="Average Automobile Sales Fluctuation over Recession Period"
            )
        )

        # Plot 2: Average number of vehicles sold by vehicle type during recession (bar chart)
        average_sales = recession_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()
        R_chart2 = dcc.Graph(
            figure=px.bar(
                average_sales,
                x='Vehicle_Type',
                y='Automobile_Sales',
                title="Average Vehicles Sold by Vehicle Type During Recession"
            )
        )

        # Plot 3: Pie chart for total advertising expenditure share by vehicle type during recessions
        exp_rec = recession_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        R_chart3 = dcc.Graph(
            figure=px.pie(
                exp_rec,
                values='Advertising_Expenditure',
                names='Vehicle_Type',
                title="Total Advertising Expenditure Share by Vehicle Type During Recessions"
            )
        )

        # Plot 4: Bar chart for the effect of unemployment rate on vehicle type and sales
        unemp_data = recession_data.groupby(
            ['unemployment_rate', 'Vehicle_Type']
        )['Automobile_Sales'].mean().reset_index()
        R_chart4 = dcc.Graph(
            figure=px.bar(
                unemp_data,
                x='unemployment_rate',
                y='Automobile_Sales',
                color='Vehicle_Type',
                labels={
                    'unemployment_rate': 'Unemployment Rate',
                    'Automobile_Sales': 'Average Automobile Sales'
                },
                title='Effect of Unemployment Rate on Vehicle Type and Sales'
            )
        )

        # Arrange all four recession charts in a 2x2 layout
        return [
    html.Div(
        className='chart-item',
        children=[
            html.Div(children=R_chart1, style={'width': '50%'}),
            html.Div(children=R_chart2, style={'width': '50%'})
        ],
        style={'display': 'flex', 'width': '100%'}
    ),
    html.Div(
        className='chart-item',
        children=[
            html.Div(children=R_chart3, style={'width': '50%'}),
            html.Div(children=R_chart4, style={'width': '50%'})
        ],
        style={'display': 'flex', 'width': '100%'}
    )
]

# TASK 2.6: Yearly Statistics report plots for the selected year
    elif (input_year and selected_statistics == 'Yearly Statistics'):
        # Filter dataset for the chosen year
        yearly_data = data[data['Year'] == input_year]

        # Plot 1: Yearly automobile sales across the whole period (line chart)
        yas = data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        Y_chart1 = dcc.Graph(
            figure=px.line(
                yas,
                x='Year',
                y='Automobile_Sales',
                title="Yearly Automobile Sales for the Whole Period"
            )
        )

        # Plot 2: Total monthly automobile sales for the selected year (line chart)
        mas = yearly_data.groupby('Month')['Automobile_Sales'].sum().reset_index()
        Y_chart2 = dcc.Graph(
            figure=px.line(
                mas,
                x='Month',
                y='Automobile_Sales',
                title='Total Monthly Automobile Sales'
            )
        )

        # Plot 3: Average vehicles sold by vehicle type during the selected year (bar chart)
        avr_vdata = yearly_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()
        Y_chart3 = dcc.Graph(
            figure=px.bar(
                avr_vdata,
                x='Vehicle_Type',
                y='Automobile_Sales',
                title='Average Vehicles Sold by Vehicle Type in the year {}'.format(input_year)
            )
        )

        # Plot 4: Total advertisement expenditure for each vehicle type in the selected year (pie chart)
        exp_data = yearly_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        Y_chart4 = dcc.Graph(
            figure=px.pie(
                exp_data,
                values='Advertising_Expenditure',
                names='Vehicle_Type',
                title='Total Advertisement Expenditure for Each Vehicle'
            )
        )

        # Arrange all four yearly charts in a 2x2 layout
        return [
    html.Div(
        className='chart-item',
        children=[
            html.Div(children=Y_chart1, style={'width': '50%'}),
            html.Div(children=Y_chart2, style={'width': '50%'})
        ],
        style={'display': 'flex', 'width': '100%'}
    ),
    html.Div(
        className='chart-item',
        children=[
            html.Div(children=Y_chart3, style={'width': '50%'}),
            html.Div(children=Y_chart4, style={'width': '50%'})
        ],
        style={'display': 'flex', 'width': '100%'}
    )
]

    else:
        return None
        
# Run the Dash app
if __name__ == '__main__':
    app.run(debug=True)

