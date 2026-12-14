"""
SpaceX Launch Records Dashboard (Plotly Dash)
IBM Data Science Capstone - interactive visual analytics

Run locally:   python spacex_dash_app.py     ->  http://127.0.0.1:8050
Run in Colab:  see notebooks/07_plotly_dash_dashboard.ipynb
"""
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

DATA_URL = ("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
            "IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv")

spacex_df = pd.read_csv(DATA_URL)
min_payload = spacex_df["Payload Mass (kg)"].min()
max_payload = spacex_df["Payload Mass (kg)"].max()
SITES = sorted(spacex_df["Launch Site"].unique())

SUCCESS_COLOR = "#2e9e4f"
FAIL_COLOR = "#d6342c"


# ---------------------------------------------------------------- figure builders
def build_pie(site):
    """Pie chart: total successes per site (ALL) or success vs. failure for one site."""
    if site == "ALL":
        by_site = spacex_df.groupby("Launch Site", as_index=False)["class"].sum()
        fig = px.pie(by_site, values="class", names="Launch Site",
                     title="Total successful launches by site")
    else:
        one = spacex_df[spacex_df["Launch Site"] == site]
        counts = one["class"].value_counts().rename_axis("class").reset_index(name="count")
        counts["Outcome"] = counts["class"].map({1: "Success", 0: "Failure"})
        fig = px.pie(counts, values="count", names="Outcome", color="Outcome",
                     color_discrete_map={"Success": SUCCESS_COLOR, "Failure": FAIL_COLOR},
                     title=f"Success vs. failure for site {site}")
    return fig


def _filter(site, payload_range):
    low, high = payload_range
    df = spacex_df[spacex_df["Payload Mass (kg)"].between(low, high)]
    if site != "ALL":
        df = df[df["Launch Site"] == site]
    return df


def build_scatter(site, payload_range):
    """Scatter: payload mass vs. launch outcome, colored by booster version category."""
    df = _filter(site, payload_range)
    title = "Payload vs. outcome for all sites" if site == "ALL" else f"Payload vs. outcome for site {site}"
    return px.scatter(df, x="Payload Mass (kg)", y="class", color="Booster Version Category",
                      title=title, labels={"class": "Launch outcome (1 = success)"})


def build_booster_bar(site, payload_range):
    """Extra insight: success rate per booster version category for the current selection."""
    df = _filter(site, payload_range)
    rate = (df.groupby("Booster Version Category", as_index=False)["class"]
              .agg(SuccessRate="mean", Launches="count"))
    fig = px.bar(rate, x="Booster Version Category", y="SuccessRate", text="Launches",
                 title="Success rate by booster version (labels = number of launches)")
    fig.update_yaxes(range=[0, 1.05])
    return fig


# ---------------------------------------------------------------- layout
app = Dash(__name__)

app.layout = html.Div(style={"fontFamily": "Arial, sans-serif", "padding": "10px 24px"}, children=[
    html.H1("SpaceX Launch Records Dashboard",
            style={"textAlign": "center", "color": "#1f3b73", "fontSize": 36}),

    dcc.Dropdown(
        id="site-dropdown",
        options=[{"label": "All Sites", "value": "ALL"}] + [{"label": s, "value": s} for s in SITES],
        value="ALL", placeholder="Select a launch site here", searchable=True, clearable=False,
    ),
    html.Br(),

    html.Div(dcc.Graph(id="success-pie-chart")),
    html.Br(),

    html.P("Payload range (kg):"),
    dcc.RangeSlider(
        id="payload-slider", min=0, max=10000, step=1000,
        marks={i: f"{i}" for i in range(0, 10001, 2500)},
        value=[min_payload, max_payload],
    ),
    html.Br(),

    html.Div(dcc.Graph(id="success-payload-scatter-chart")),
    html.Div(dcc.Graph(id="booster-success-bar-chart")),
])


# ---------------------------------------------------------------- callbacks
@app.callback(Output("success-pie-chart", "figure"),
              Input("site-dropdown", "value"))
def update_pie(site):
    return build_pie(site)


@app.callback(Output("success-payload-scatter-chart", "figure"),
              Output("booster-success-bar-chart", "figure"),
              Input("site-dropdown", "value"),
              Input("payload-slider", "value"))
def update_scatter_and_bar(site, payload_range):
    return build_scatter(site, payload_range), build_booster_bar(site, payload_range)


if __name__ == "__main__":
    app.run(debug=False)
