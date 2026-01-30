from dash import Dash, html, dcc, Output, Input
import dash_bootstrap_components as dbc
import pandas as pd

# --------------------- LOAD DATA ---------------------
df = pd.read_excel(r"C:\Users\rajas\OneDrive\Desktop\App.py\Ga4.xlsb", engine="pyxlsb")

# Convert YYYYMMDD integer to datetime
df["Date"] = pd.to_datetime(df["Date"].astype(str), format="%Y%m%d", errors="coerce")
df = df.dropna(subset=["Date"])

# --------------------- DASH APP ---------------------
app = Dash(__name__, external_stylesheets=[dbc.themes.VAPOR])

card_style = {
    "padding": "20px",
    "width": "350px",
    "borderRadius": "10px",
    "backgroundColor": "#640e0e",
    "boxShadow": "2px 2px 10px #ddd",
    "textAlign": "center",
    "fontSize": "16px",
    "fontWeight": "bold",
    "margin": "20px auto"
}

app.layout = html.Div([
    html.H1("GA4 REPORT", style={"textAlign": "center"}),

    html.Div(
        dcc.DatePickerRange(
            id="date-range",
            min_date_allowed=df["Date"].min(),
            max_date_allowed=df["Date"].max(),
            start_date=df["Date"].min(),
            end_date=df["Date"].max(),
            display_format="YYYY-MM-DD"
        ),
        style={"textAlign": "center", "marginBottom": "20px"}
    ),

    dbc.Card(
        dbc.CardBody([
            html.H5(["Active users: ", html.Span(id="active-users")]),
            html.H5(["Sessions: ", html.Span(id="sessions")]),
            html.H5(["Sessions per user: ", html.Span(id="per-user")]),
            html.H5(["Engagement rate: ", html.Span(id="eng")]),
            html.H5(["Bounce rate: ", html.Span(id="bounce")]),
        ]),
        style=card_style,
    )
])

@app.callback(
    [
        Output("active-users", "children"),
        Output("sessions", "children"),
        Output("per-user", "children"),
        Output("eng", "children"),
        Output("bounce", "children"),
    ],
    [Input("date-range", "start_date"), Input("date-range", "end_date")]
)
def update_cards(start_date, end_date):
    if not start_date or not end_date:
        return ["N/A"]*5

    # Convert string inputs to datetime
    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)

    # Filter dataset
    filtered_df = df[(df["Date"] >= start) & (df["Date"] <= end)]

    if filtered_df.empty:
        return ["No data"]*5
    
    cards = [
    filtered_df["Active users"].sum(),  # sum of all rows in the filtered date range
    filtered_df["Sessions"].sum(),
    filtered_df["Engaged sessions per active user"].sum(),
    filtered_df["Engagement rate"].sum(),
    filtered_df["Bounce rate"].sum()
] 
  
 
    return cards
    

  
 




   


if __name__ == '__main__':
    app.run(debug=True,port=8750)
