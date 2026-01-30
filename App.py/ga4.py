from google.oauth2.service_account import Credentials
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest
import pandas as pd

PROPERTY_ID = "468205579"   # replace with your real ID

credentials = Credentials.from_service_account_file(
    r"C:\Users\rajas\OneDrive\Desktop\App.py\Astrokids-Dash.json"
)

client = BetaAnalyticsDataClient(credentials=credentials)

request_1 = RunReportRequest(
    property=f"properties/{PROPERTY_ID}",
    dimensions=[{"name": "date"},
                {"name": "Country"},
                {"name": "operatingSystem"},
                {"name": "browser"},
                {"name": "deviceCategory"},
                {"name": "mobileDeviceModel"},
                {"name": "language"},
                {"name": "sessionSource"},
                {"name": "firstUserPrimaryChannelGroup"}],
                
    metrics=[{"name": "activeUsers"},
             {"name": "totalUsers"},
             {"name": "engagementRate"},
             {"name": "sessions"},
             {"name": "sessionsPerUser"},
             {"name": "bounceRate"}],
    
    date_ranges=[{"start_date": "30daysAgo", "end_date": "today"}],
)

response_1 = client.run_report(request_1)

data_1 = []
for row in response_1.rows:
    data_1.append({
        "Date": row.dimension_values[0].value,
        "Country": row.dimension_values[1].value,
        "Operating System": row.dimension_values[2].value,
        "Browser" : row.dimension_values[3].value,
        "Device Category": row.dimension_values[4].value,
        "Mobile Device Model": row.dimension_values[5].value,
        "Language": row.dimension_values[6].value,
        "Session Source": row.dimension_values[7].value,
        "First user primary channel group" : row.dimension_values[8].value,
        "Active Users": int(row.metric_values[0].value),
        "Total Users": int(row.metric_values[1].value),
        "Engagement Rate": float(row.metric_values[2].value),
        "Sessions per user": float(row.metric_values[3].value),
        "Sessions" : float(row.metric_values[4].value),
        "Bounce Rate": float(row.metric_values[5].value)
    })

df_request_1 = pd.DataFrame(data_1)
df_request_1["Date"] = pd.to_datetime(df_request_1["Date"])

print (df_request_1.columns)


request_2 = RunReportRequest(
    property = f"properties/{PROPERTY_ID}",
    dimensions=[
        {"name": "date"},
        {"name": "country"},
        {"name": "city"}
    ],
    metrics = [
        {"name": "activeUsers"},
    ],

    date_ranges = [{"start_date": "30daysAgo", "end_date": "today"}]
)

response_2 = client.run_report(request_2)

data_2 =[]
for rows in response_2.rows:
    data_2.append({
        "Date": rows.dimension_values[0].value,
        "Country": rows.dimension_values[1].value,
        "City": rows.dimension_values[2].value,
        "Active Users" : int(rows.metric_values[0].value)
    })

df_request_2 = pd.DataFrame(data_2)
df_request_2["Date"] = pd.to_datetime(df_request_2["Date"])

print(df_request_2.columns)
    