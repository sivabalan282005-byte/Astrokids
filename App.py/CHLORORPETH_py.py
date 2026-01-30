from dash import Dash,html,dcc,Output,Input
import dash_bootstrap_components as dbc
import pandas as pd 
import plotly.express as px 


data = pd.read_csv("social_capital.csv")
print(data.head())

app = Dash(__name__,external_stylesheets=dbc.themes.LUX)
mytitle = dcc.Markdown(children={})
mygraph = dcc.Graph(figure={})
dropdown = dcc.Dropdown(id="dropdown",
                        options=data.columns[2:],
                        value="Cesarean Delivery Rate",
                        clearable=False)

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([mytitle],width=6)
    ],justify="center"
    ),
    dbc.Row([
        dbc.Col([mygraph],width=12)
    ]),
    dbc.Row([
        dbc.Col([dropdown],width=6)
    ],justify="center")

],fluid="True")

@app.callback(
    Output(mygraph,"figure"),
    Output(mytitle,"children"),
    Input(dropdown,"value")
)

def update_graph(column_name):
    print(column_name)
    print(type(column_name))
    
    fig = px.choropleth(data_frame=data,locations="STATE",
                        locationmode="USA-states",
                        scope="USA",
                        animation_frame="YEAR")
    
    return fig, f"#"+ column_name

if __name__ == '__main__':
    app.run(debug=True,port=8056)





