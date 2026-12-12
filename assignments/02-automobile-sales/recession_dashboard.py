import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

from make_figures import load_data

data = load_data()
data['Date'] = pd.to_datetime(data['Date'])
data['Month_Number'] = data['Date'].dt.month
years = sorted(data['Year'].unique())
app = Dash(__name__)
app.layout = html.Div([
    html.H1('Automobile Sales and Recession Dashboard', style={'textAlign': 'center'}),
    html.Div([
        dcc.Dropdown(id='report-type', options=[{'label': 'Recession Report Statistics', 'value': 'recession'},
                                                {'label': 'Yearly Report Statistics', 'value': 'yearly'}], value='recession', clearable=False),
        dcc.Dropdown(id='year', options=[{'label': str(y), 'value': int(y)} for y in years], value=int(years[-1]), clearable=False),
    ], style={'maxWidth': '700px', 'margin': 'auto'}),
    html.Div([dcc.Graph(id=f'graph-{n}') for n in range(1, 5)],
             style={'display': 'grid', 'gridTemplateColumns': 'repeat(auto-fit, minmax(min(100%, 440px), 1fr))'}),
])

@app.callback([Output(f'graph-{n}', 'figure') for n in range(1, 5)],
              Input('report-type', 'value'), Input('year', 'value'))
def update(report_type, year):
    if report_type == 'recession':
        d = data[data['Recession'] == 1]
        yearly = d.groupby('Year', as_index=False)['Automobile_Sales'].mean()
        type_sales = d.groupby('Vehicle_Type', as_index=False)['Automobile_Sales'].mean()
        spend = d.groupby('Vehicle_Type', as_index=False)['Advertising_Expenditure'].sum()
        unemployment = d.groupby('unemployment_rate', as_index=False)['Automobile_Sales'].mean()
        return (px.line(yearly, x='Year', y='Automobile_Sales', title='Average recession sales by year'),
                px.bar(type_sales, x='Vehicle_Type', y='Automobile_Sales', title='Recession sales by vehicle type'),
                px.pie(spend, names='Vehicle_Type', values='Advertising_Expenditure', title='Recession advertising share'),
                px.line(unemployment, x='unemployment_rate', y='Automobile_Sales', title='Sales and unemployment'))
    d = data[data['Year'] == int(year)]
    monthly = d.groupby('Month_Number', as_index=False)['Automobile_Sales'].mean()
    type_sales = d.groupby('Vehicle_Type', as_index=False)['Automobile_Sales'].sum()
    spend = d.groupby('Vehicle_Type', as_index=False)['Advertising_Expenditure'].sum()
    monthly_price = d.groupby('Month_Number', as_index=False)['Price'].mean()
    return (px.line(monthly, x='Month_Number', y='Automobile_Sales', title=f'Monthly sales, {year}'),
            px.bar(type_sales, x='Vehicle_Type', y='Automobile_Sales', title='Annual sales by vehicle type'),
            px.pie(spend, names='Vehicle_Type', values='Advertising_Expenditure', title='Annual advertising share'),
            px.line(monthly_price, x='Month_Number', y='Price', title='Average vehicle price by month'))

if __name__ == '__main__':
    app.run(debug=False)
