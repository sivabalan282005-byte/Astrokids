from dash import Dash, html, dcc, Output, Input
import dash_bootstrap_components as dbc
import plotly.express as px
from ga4 import df_request_1,df_request_2
from dash import dash_table
import pandas as pd

app = Dash(__name__, external_stylesheets=[dbc.themes.CERULEAN])


card_style = {
    "padding": "20px",
    "borderRadius": "10px",
    "backgroundColor": "#E9E519",
    "boxShadow": "2px 2px 10px #ddd",
    "border": "2px solid #007BFF",
    "textAlign": "center",
    "fontSize": "16px",
    "fontWeight": "bold",
    "margin": "10px auto",
    "width": "auto"
}

app.layout = dbc.Container([

    # Title
    html.H1("GA4 REPORT DASHBOARD", style={"textAlign": "center", "marginTop": "20px"}),

    # Filters row
    dbc.Row([
        dbc.Col(
            dcc.Dropdown(
                id="country",
                options=[{"label": c, "value": c} for c in sorted(df_request_1["Country"].unique())],
                value='India',
                clearable=False,
                style={"width": "100%","border": "1px solid black"},
            ), 
            width=2,
        ),
        dbc.Col(
            dcc.DatePickerRange(
                id='date-range',
                start_date=df_request_1["Date"].min(),
                end_date=df_request_1["Date"].max(),
                display_format='YYYY-MM-DD',
                style={"width": "100%", "offset" : 2,"border": "1px solid black"},
            ),
            width=2,
        )
    ], justify="around", className="mb-4"),

    # Metrics cards row
    dbc.Row([
        dbc.Col(dbc.Card(dbc.CardBody(html.H5(["Active Users: ", html.Span(id="active-users")])) , style=card_style), width=2),
        dbc.Col(dbc.Card(dbc.CardBody(html.H5(["Total Users: ", html.Span(id="total-users")])) , style=card_style), width=2),
        dbc.Col(dbc.Card(dbc.CardBody(html.H5(["Engagement Rate: ", html.Span(id="engagement")])) , style=card_style), width=2),
        dbc.Col(dbc.Card(dbc.CardBody(html.H5(["Sessions per user: ", html.Span(id="sessions-per")])) , style=card_style), width=2),
        dbc.Col(dbc.Card(dbc.CardBody(html.H5(["Bounce Rate: ", html.Span(id="Bnc")])) , style=card_style), width=2),
    ], className="mb-3", justify="around"),

    # Charts - 2 per row, each width 4/12
    dbc.Row([
        dbc.Col(dcc.Graph(id='traffic-chart'), width=6,style={"padding": "20px","border" : "2px solid #9C27B0","backgroundColor" : "#D400FF03"} ),
        dbc.Col(dcc.Graph(id='sessions-users'), width=6),
    ],justify = "arouond"),
    
    dbc.Row([
        dbc.Col(dcc.Graph(id='browsers-used'), width=6,style={"padding" : "10px"}),
        dbc.Col(dcc.Graph(id='device-users'), width=6,style={"padding" : "10px"}),
    ],justify= "around", className="mb-3"),

    dbc.Row([
        dbc.Col(dcc.Graph(id='sessions-src'),width = 12),
        
    ]),

    # Tables - wide (width 10), scrollable
    dbc.Row(
    [
        dbc.Col(
            dash_table.DataTable(
                id='Mobile-mod',
                columns=[
                    {"name": "Mobile Device Model", "id": "Mobile Device Model"},
                    {"name": "Sessions", "id": "Sessions"},
                ],
                page_action = 'none',

                style_table ={
                    'height' : '250px',
                    'overflowY' : 'auto',
                    'width' : '500px',

                },

                style_cell = {
                    'textAlign' : 'center',
                    'padding' : '5px',
                    'fontSize' : '12px',
                    'whiteSpace' : 'normal',
                },

                style_header = {
                    'fontWeight' : 'bold',
                    'fontSize' : '13px',
                    'padding' : '6px',
                },
                
            ),  
        ),

        dbc.Col(
            dash_table.DataTable(
                id='Lang',
                columns=[
                    {"name": "Language", "id": "Language"},
                    {"name": "Active Users", "id": "Active Users"}
                ],
                data=[],
                style_cell={'textAlign': 'center', 'padding': '10px'},
                style_header={'fontWeight': 'bold'},
                page_action='none'
            ),
            width=5
        ),
    ],
    justify="around",
    className="mb-3"
),

dbc.Row(
    [
        dbc.Col(
            dash_table.DataTable(
                id= "mycity",
                columns = [
                    {"name": "City","id" : "City"},
                    {"name" : "Active Users","id" : "Active Users"},
                ],
                

                style_table ={
                    'height' : '250px',
                    'overflowY' : 'auto',
                    'width' : '500px',

                },

                style_cell = {
                    'textAlign' : 'center',
                    'padding' : '5px',
                    'fontSize' : '12px',
                    'whiteSpace' : 'normal',
                },

                style_header = {
                    'fontWeight' : 'bold',
                    'fontSize' : '13px',
                    'padding' : '6px',
                },


            ),
        ),
    ],
),




dbc.Row([
    dbc.Col(dcc.Graph(id="my-pie"),width=6)
]),



    
])


@app.callback(
    [Output('traffic-chart', 'figure'),
    Output('sessions-users','figure'),
    Output('browsers-used',"figure"),
    Output('device-users',"figure"),
    Output('sessions-src',"figure"),
    Output('my-pie','figure'),
    Output('Mobile-mod',"data"),
    Output('Lang',"data"),
    Output("mycity","data"),
    Output("active-users", "children"),
    Output("total-users", "children"),
    Output("engagement", "children"),
    Output("sessions-per","children"),
    Output("Bnc","children")],
    [Input('country', 'value'),
    Input('date-range', 'start_date'),
    Input('date-range', 'end_date')]
)



def update_chart(country, start_date, end_date):
    filtered_df = df_request_1[
        (df_request_1["Country"] == country) &
        (df_request_1["Date"] >= start_date) &
        (df_request_1["Date"] <= end_date)       
    ]

    # --- Metrics ---
    active_users = int(filtered_df["Active Users"].sum())
    total_users = int(filtered_df["Total Users"].sum())
    eng_rate = round(filtered_df["Engagement Rate"].mean(), 2)
    sess_rate = round(filtered_df["Sessions per user"].mean(), 2)
    bnc_rate = round(filtered_df["Bounce Rate"].mean(), 2)
    
    # --- Figures ---
    fig = px.bar(filtered_df, x="Date", y="Active Users", title=f"AstroKids Website Traffic - {country}")

    fig2 = px.bar(
        filtered_df.groupby("Operating System")["Sessions"].sum().reset_index(),
        x="Operating System",
        y="Sessions",
        title="Sessions by Operating System"
    )

    fig3 = px.bar(
        filtered_df.groupby("Browser")["Sessions"].sum().reset_index(),
        x="Browser",
        y="Sessions",
        title="Sessions by Browser"
    )

    fig4 = px.pie(
        filtered_df.groupby("Device Category")["Total Users"].sum().reset_index(),
        names="Device Category",
        values="Total Users",
        title="Users by Device Category"
    )
    fig4.update_traces(textinfo="percent+label")

    fig5 = px.line(
        filtered_df.groupby("Date")["Sessions"].sum().reset_index(),
        x="Date",
        y="Sessions",
        title="Session Insights/Medium"
    )

    fig5.update_layout(
        height=300,
        margin = dict(l=30,r=30,t=40,b=30),
        xaxis_title = "Date",
        yaxis_title = "Sessions"

    )

    fig6 = px.pie(
        filtered_df.groupby("First user primary channel group")["Active Users"].sum().reset_index(),
        names="First user primary channel group",
        values="Active Users",
        title= "Channel per users"
    )

    fig6.update_traces(textinfo="percent+label")
    



    # --- Tables ---
    table_data = (
        filtered_df.groupby("Mobile Device Model")["Sessions"]
        .sum()
        .reset_index()
        .to_dict("records")
    )

    table_data2 = (
        filtered_df.groupby("Language")["Active Users"]
        .sum()
        .reset_index()
        .to_dict("records")
        )
    
    filtered_city_df = df_request_2[
    (df_request_2["Country"] == country) &
    (df_request_2["Date"] >= start_date) &
    (df_request_2["Date"] <= end_date)
]

    if filtered_city_df.empty:
        table_data3 = []

    else:
        table_data3 = (
            filtered_city_df.groupby("City")["Active Users"]
            .sum()
            .reset_index()
            .to_dict("records")


        )


    return fig, fig2, fig3, fig4,fig5,fig6, table_data, table_data2,table_data3, active_users, total_users, eng_rate, sess_rate, bnc_rate



if __name__ == "__main__":
    app.run(debug=True, port=8769)
