import pandas as pd
import numpy as np
import dash 
import dash.html as html
import dash.dcc as dcc
import plotly.express as px
from dash.dependencies import Input, Output

filename='Historical_Wildfires.csv'
df= pd.read_csv('filename')
app=dash.Dash(__name__)
# Clear the layout and do not display exception till callback gets executed
app.config.suppress_callback_exceptions = True

df['Month'] = pd.to_datetime(df['Date']).dt.month_name() #used for the names of the months
df['Year'] = pd.to_datetime(df['Date']).dt.year
regions_abrv = df['Region'].unique()
regions_name = ['New South Wales', 'Northern Territory', 'Queensland', 'South Australia', 'Tasmania', 'Victoria', 'Western Australia']
years = df['Year'].unique()

app.layout=html.Div([
  html.H1('Australia Wildfire Dashboard', style={'text-align': 'center', 'color':'#503D36', 'font-size': 26}),
  #Radio items to select the region
  html.Div([
    html.H2('Select a Region'),
    dcc.RadioItems([{'label':v1,'value':v2} for v1, v2 in zip(regions_name, regions_abrv)], id='input-region', inline=True, value='NSW')
  ]),
  #Dropdown to select year
  html.Div([
    html.H2('Select a year'),
    dcc.Dropdown(years, value=years[0], id='input-year', style={'width': '20%'})
  ]),
  #Division for graphs
  html.Div([
    html.Div([], id='plot1'),
    html.Div([], id='plot2')
  ], style={'display': 'flex'})
])

@app.callback(
  [
    Output('plot1', 'children'),
    Output('plot2', 'children')
  ],
  [
    Input('input-region', 'value'),
    Input('input-year', 'value')
  ]
)

def display(region, year):
  data = df[(df['Region']==region) & (df['Year']==year)]
  data_filtered = data.groupby('Month').agg(Estimated_fire_area=('Estimated_fire_area','mean'), Avg_count=('Count', 'mean')).reset_index()
  fig1 = px.pie(data_filtered, values='Estimated_fire_area', names='Month', title=f'Monthly Average Estimated fire area in {region} on year {year}')
  fig2 = px.bar(data_filtered, x='Month', y='Avg_count', title=f'Monthly Average Count of Pixels for Presumed Vegetation in {region} year {year}')
  return [dcc.Graph(figure=fig1), dcc.Graph(figure=fig2)]

if __name__ == '__main__':
  app.run(debug=True)