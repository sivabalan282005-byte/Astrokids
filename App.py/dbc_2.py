from dash import Dash,html,dcc,Output,Input
import dash_bootstrap_components as dbc
import pandas as pd 
import plotly.express as px
import dash 


df = px.data.gapminder()

app = Dash(__name__)

app.layout = html.Div([
    html.H2("Life Expectancy Report", style={"textAlign" : "center"}),


    dcc.Dropdown(
        id = "year_dropdown",
        options = [{"label" : y, "value": y} for y in sorted(df["year"].unique())],
        value = 2008
    ),

    dcc.Graph(id = "mychart")
])

@app.callback(
    Output("mychart","figure"),
    Input("year_dropdown","value")

)

def update_chart(year):
    filtered_df = df[df["year"]== year]

    fig = px.bar(
        filtered_df,
        x = "year",
        y = "pop",
        color= "continent",
        title= "Life and Death Chart"
    )

    return fig

if __name__ == '__main__':
    app.run(debug=True,port=8900)