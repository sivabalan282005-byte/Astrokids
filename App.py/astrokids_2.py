from dash import Dash, html, dcc, Output, Input
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import dash_table


# ---------------- APP ----------------
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# ---------------- DATA ----------------
df_geo = pd.read_excel(r"C:\Users\rajas\OneDrive\Desktop\App.py\Geo.xls")
df_tech = pd.read_excel(r"C:\Users\rajas\OneDrive\Desktop\App.py\Tech.xls")
df_traf = pd.read_excel(r"C:\Users\rajas\OneDrive\Desktop\App.py\Traffic2.xlsx")
df_tech_overview = pd.read_excel(r"C:\Users\rajas\OneDrive\Desktop\App.py\Tech_overview.xlsb")
df_dev =pd.read_excel(r"C:\Users\rajas\OneDrive\Desktop\App.py\Device2.xlsx")



# Clean column names
df_geo.columns = df_geo.columns.str.strip()
df_tech.columns = df_tech.columns.str.strip()
df_traf.columns = df_traf.columns.str.strip()
df_tech_overview.columns = df_tech_overview.columns.str.strip()





# ---------------- CARD STYLE ----------------
card_style = {
    "padding": "20px",
    "width": "350px",
    "borderRadius": "10px",
    "backgroundColor": "#f5f5f5",
    "boxShadow": "2px 2px 10px #ddd",
    "textAlign": "center",
    "fontSize": "16px",
    "fontWeight": "bold",
    "margin": "20px auto"
}

# ---------------- LAYOUT ----------------
app.layout = html.Div([

    # Title
    html.H1("GA4 REPORT DASHBOARD",dbc.themes.BOOTSTRAP, style={"textAlign": "center", "marginTop": "20px"}),

    # Dropdown (FIXED)
    dcc.Dropdown(
        id="Country",
        options=[{"label": c, "value": c} for c in df_geo["Country"].unique()],
        value="India",          # ✅ SINGLE value
        clearable=False,
        style={"width": "250px", "margin": "20px auto"}
    ),

    dcc.Dropdown(
        id="Device category",
        options= [{"label": c,"value":c}for c in df_dev["Device category"].unique()],
        value= "Mobile",
        clearable=False,
        style= {"width":"250px", "margin": "20px auto"}
    ),

    # Card
    dbc.Card(
        dbc.CardBody([
            html.H5(["Active Users: ", html.Span(id="active-users")]),
            html.H5(["New Users: ", html.Span(id="new-users")]),
            html.H5(["Engaged Sessions: ", html.Span(id="engaged-sessions")]),
        ]),
        style=card_style
    ),

    # Chart
    dcc.Graph(
        id="Bar-chart",
        style={"width": "70%", "margin": "auto"}
    ),

    dcc.Graph(
        id="Pie-chart",
        style={"width": "70%", "margin": "auto"}
    ),

    # Table
    dash_table.DataTable(

        id= "Bar-chart2",
        columns= [{"name": "Session source", "id": "Session source"},
        {"name": 'c', "id": 'c'}],

        style_cell={'textAlign': 'center', 'padding': '10px'},
        style_header={'backgroundColor': '#f5f5f5', 'fontWeight': 'bold'},
        style_table={'width': '50%', 'margin': '20px auto'}


    ),

    dash_table.DataTable(

        id="Bar-chart3",
        columns=[{
            "name": "Operating system", "id": "Operating system"},
            {"name":"Active users", "id": "Active users"}

        ],
        style_cell={'textAlign': 'center', 'padding': '10px'},
        style_header={'backgroundColor': '#f5f5f5', 'fontWeight': 'bold'},
        style_table={'width': '50%', 'margin': '20px auto'}
    )

])

# ---------------- CALLBACK ----------------
@app.callback(
    [Output("active-users", "children"),
    Output("new-users", "children"),
    Output("engaged-sessions", "children"),
    Output("Bar-chart", "figure"),
    Output("Bar-chart2", "data"),
    Output("Bar-chart3","data")],
    Input("Country", "value")
)
def update_dashboard(country):

    filtered = df_geo[df_geo["Country"] == country]

    active_users = filtered["Active users"].sum()
    new_users = filtered["New users"].sum()
    engaged_sessions = filtered["Engaged sessions"].sum()

    fig = px.bar(
        df_tech,
        x="Device category",
        y="Active users",
        title=f"Device wise Active Users - {country}"
    )

    table_data = df_traf[["Session source", 'c']].to_dict("records")

    table_data2 = df_tech_overview[["Operating system", "Active users"]].to_dict("records")


    
    return active_users, new_users, engaged_sessions, fig, table_data, table_data2


@app.callback(
    Output("Pie-chart","figure"),
    Input("Device category","value")
)

def update_dev(device):
    filtered_df_device = df_dev[df_dev["Device category"]== device]

    fig4 = px.pie(filtered_df_device,
                  names="Device category",
                  values="Active users"
                  
                  )
    
    return fig4


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True, port=8759)
