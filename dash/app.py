import dash
from dash import Dash, html, dcc, Input, Output, State
import plotly.graph_objs as go
import pandas as pd

# Carga y limpieza de datos
df = pd.read_csv("data/VMB_weather.csv")
df["DATE"] = pd.to_datetime(df["DATE"])
num_cols = df.select_dtypes(include="number").columns
df[num_cols] = df[num_cols].interpolate(method="linear", limit_direction="both")

temp_cols = ["TAVG", "TMAX", "TMIN"]
temp_opts = [{"label": c, "value": c} for c in temp_cols]

# DataFrames por ciudad
vlc_df = df.loc[df["STATION"] == "Valencia"]
mad_df = df.loc[df["STATION"] == "Madrid"]
bcn_df = df.loc[df["STATION"] == "Barcelona"]

# Precipitacion media y acumulada anual
vlc_avg_df = vlc_df.groupby(vlc_df["DATE"].dt.year)[["PRCP"]].mean()
vlc_acc_df = vlc_df.groupby(vlc_df["DATE"].dt.year)[["PRCP"]].sum()
mad_avg_df = mad_df.groupby(mad_df["DATE"].dt.year)[["PRCP"]].mean()
mad_acc_df = mad_df.groupby(mad_df["DATE"].dt.year)[["PRCP"]].sum()
bcn_avg_df = bcn_df.groupby(bcn_df["DATE"].dt.year)[["PRCP"]].mean()
bcn_acc_df = bcn_df.groupby(bcn_df["DATE"].dt.year)[["PRCP"]].sum()

# Precipitacion mensual acumulada (resample)
vlc_df2 = vlc_df.copy()
vlc_df2.index = vlc_df2["DATE"]
vlc_df_acc_by_month = vlc_df2.resample("M")[["PRCP"]].sum()

mad_df2 = mad_df.copy()
mad_df2.index = mad_df2["DATE"]
mad_df_acc_by_month = mad_df2.resample("M")[["PRCP"]].sum()

bcn_df2 = bcn_df.copy()
bcn_df2.index = bcn_df2["DATE"]
bcn_df_acc_by_month = bcn_df2.resample("M")[["PRCP"]].sum()

# Rangos anuales
vlc_years = sorted(vlc_df["DATE"].dt.year.unique())
mad_years = sorted(mad_df["DATE"].dt.year.unique())
bcn_years = sorted(bcn_df["DATE"].dt.year.unique())
vlc_year_marks = {str(y): str(y) for y in vlc_years if y % 5 == 0}
mad_year_marks = {str(y): str(y) for y in mad_years if y % 5 == 0}
bcn_year_marks = {str(y): str(y) for y in bcn_years if y % 5 == 0}

app = Dash(__name__)

app.layout = html.Div(children=[
    dcc.Tabs([
        # --------- Pestaña Valencia ---------
        dcc.Tab(label="Valencia", children=[
            html.Div(
                html.H1("Datos climaticos historicos de Valencia")
            ),
            html.Div("Temperaturas minima, maxima y media medidas en Valencia del 1980 al 2019."),

            dcc.Dropdown(
                id="vlc-temp-dropdown",
                options=temp_opts,
                value=[],
                multi=True,
                placeholder="Selecciona series de temperatura..."
            ),

            dcc.Graph(id="vlc-temp-graph"),

            dcc.RangeSlider(
                id="vlc-date-range-slider",
                min=vlc_years[0],
                max=vlc_years[-1],
                step=None,
                value=[vlc_years[0], vlc_years[-1]],
                marks=vlc_year_marks
            ),
            html.Br(),

            html.Div("Precipitacion anual"),

            dcc.Input(id="vlc-input-year", placeholder="Introduce un año...", type="number", value=""),
            html.Button(id="vlc-submit-year", type="button", children="OK"),

            html.Div(id="vlc-avg-prcp-out"),
            html.Div(id="vlc-acc-prcp-out"),
            dcc.Graph(id="vlc-monthly-prcp"),
        ]),

        # --------- Pestaña Madrid ---------
        dcc.Tab(label="Madrid", children=[
            html.Div(
                html.H1("Datos climaticos historicos de Madrid")
            ),
            html.Div("Temperaturas minima, maxima y media medidas en Madrid del 1980 al 2019."),

            dcc.Dropdown(
                id="mad-temp-dropdown",
                options=temp_opts,
                value=[],
                multi=True,
                placeholder="Selecciona series de temperatura..."
            ),

            dcc.Graph(id="mad-temp-graph"),

            dcc.RangeSlider(
                id="mad-date-range-slider",
                min=mad_years[0],
                max=mad_years[-1],
                step=None,
                value=[mad_years[0], mad_years[-1]],
                marks=mad_year_marks
            ),
            html.Br(),

            html.Div("Precipitacion anual"),

            dcc.Input(id="mad-input-year", placeholder="Introduce un año...", type="number", value=""),
            html.Button(id="mad-submit-year", type="button", children="OK"),

            html.Div(id="mad-avg-prcp-out"),
            html.Div(id="mad-acc-prcp-out"),
            dcc.Graph(id="mad-monthly-prcp"),
        ]),

        # --------- Pestaña Barcelona ---------
        dcc.Tab(label="Barcelona", children=[
            html.Div(
                html.H1("Datos climaticos historicos de Barcelona")
            ),
            html.Div("Temperaturas minima, maxima y media medidas en Barcelona del 1980 al 2019."),

            dcc.Dropdown(
                id="bcn-temp-dropdown",
                options=temp_opts,
                value=[],
                multi=True,
                placeholder="Selecciona series de temperatura..."
            ),

            dcc.Graph(id="bcn-temp-graph"),

            dcc.RangeSlider(
                id="bcn-date-range-slider",
                min=bcn_years[0],
                max=bcn_years[-1],
                step=None,
                value=[bcn_years[0], bcn_years[-1]],
                marks=bcn_year_marks
            ),
            html.Br(),

            html.Div("Precipitacion anual"),

            dcc.Input(id="bcn-input-year", placeholder="Introduce un año...", type="number", value=""),
            html.Button(id="bcn-submit-year", type="button", children="OK"),

            html.Div(id="bcn-avg-prcp-out"),
            html.Div(id="bcn-acc-prcp-out"),
            dcc.Graph(id="bcn-monthly-prcp"),
        ]),
    ])
])

# --------------------- Callbacks Valencia ---------------------

@app.callback(
    Output("vlc-temp-graph", "figure"),
    Input("vlc-temp-dropdown", "value"),
    Input("vlc-date-range-slider", "value"),
)
def update_temp_vlc(dropdown_value, year_range):
    start_date = pd.to_datetime(f"{year_range[0]}-01-01")
    end_date = pd.to_datetime(f"{year_range[1]}-12-31")
    date_range = (vlc_df["DATE"] >= start_date) & (vlc_df["DATE"] <= end_date)
    traces = [
        go.Scatter(x=vlc_df.loc[date_range, "DATE"], y=vlc_df.loc[date_range, c], name=c)
        for c in dropdown_value
    ]
    layout = go.Layout(
        xaxis={"title": "Fecha"}, yaxis={"title": "Temperatura (C)"}, hovermode="closest"
    )
    return go.Figure(data=traces, layout=layout)


@app.callback(
    Output("vlc-avg-prcp-out", "children"),
    Output("vlc-acc-prcp-out", "children"),
    Output("vlc-monthly-prcp", "figure"),
    Input("vlc-submit-year", "n_clicks"),
    State("vlc-input-year", "value"),
)
def update_prcp_vlc(n_clicks, year):
    if n_clicks is not None and year is not None and 1980 <= year <= 2019:
        avg_prcp = vlc_avg_df.loc[year, "PRCP"]
        acc_prcp = vlc_acc_df.loc[year, "PRCP"]

        monthly_data = vlc_df_acc_by_month.loc[str(year), "PRCP"].copy()
        monthly_data.index = monthly_data.index.month_name()

        fig = go.Figure(
            data=go.Bar(x=monthly_data.index, y=monthly_data.values),
            layout=go.Layout(
                title=f"Precipitacion mensual acumulada - Valencia {year}",
                xaxis={"title": "Mes"},
                yaxis={"title": "Precipitacion (litros/m2)"},
            ),
        )
        return (
            f"Precipitacion media diaria: {avg_prcp:.2f} litros/m2",
            f"Precipitacion acumulada: {acc_prcp:.2f} litros/m2",
            fig,
        )
    return "Precipitacion media diaria: - litros/m2", "Precipitacion acumulada: - litros/m2", {}


# --------------------- Callbacks Madrid ---------------------

@app.callback(
    Output("mad-temp-graph", "figure"),
    Input("mad-temp-dropdown", "value"),
    Input("mad-date-range-slider", "value"),
)
def update_temp_mad(dropdown_value, year_range):
    start_date = pd.to_datetime(f"{year_range[0]}-01-01")
    end_date = pd.to_datetime(f"{year_range[1]}-12-31")
    date_range = (mad_df["DATE"] >= start_date) & (mad_df["DATE"] <= end_date)
    traces = [
        go.Scatter(x=mad_df.loc[date_range, "DATE"], y=mad_df.loc[date_range, c], name=c)
        for c in dropdown_value
    ]
    layout = go.Layout(
        xaxis={"title": "Fecha"}, yaxis={"title": "Temperatura (C)"}, hovermode="closest"
    )
    return go.Figure(data=traces, layout=layout)


@app.callback(
    Output("mad-avg-prcp-out", "children"),
    Output("mad-acc-prcp-out", "children"),
    Output("mad-monthly-prcp", "figure"),
    Input("mad-submit-year", "n_clicks"),
    State("mad-input-year", "value"),
)
def update_prcp_mad(n_clicks, year):
    if n_clicks is not None and year is not None and 1980 <= year <= 2019:
        avg_prcp = mad_avg_df.loc[year, "PRCP"]
        acc_prcp = mad_acc_df.loc[year, "PRCP"]

        monthly_data = mad_df_acc_by_month.loc[str(year), "PRCP"].copy()
        monthly_data.index = monthly_data.index.month_name()

        fig = go.Figure(
            data=go.Bar(x=monthly_data.index, y=monthly_data.values),
            layout=go.Layout(
                title=f"Precipitacion mensual acumulada - Madrid {year}",
                xaxis={"title": "Mes"},
                yaxis={"title": "Precipitacion (litros/m2)"},
            ),
        )
        return (
            f"Precipitacion media diaria: {avg_prcp:.2f} litros/m2",
            f"Precipitacion acumulada: {acc_prcp:.2f} litros/m2",
            fig,
        )
    return "Precipitacion media diaria: - litros/m2", "Precipitacion acumulada: - litros/m2", {}


# --------------------- Callbacks Barcelona ---------------------

@app.callback(
    Output("bcn-temp-graph", "figure"),
    Input("bcn-temp-dropdown", "value"),
    Input("bcn-date-range-slider", "value"),
)
def update_temp_bcn(dropdown_value, year_range):
    start_date = pd.to_datetime(f"{year_range[0]}-01-01")
    end_date = pd.to_datetime(f"{year_range[1]}-12-31")
    date_range = (bcn_df["DATE"] >= start_date) & (bcn_df["DATE"] <= end_date)
    traces = [
        go.Scatter(x=bcn_df.loc[date_range, "DATE"], y=bcn_df.loc[date_range, c], name=c)
        for c in dropdown_value
    ]
    layout = go.Layout(
        xaxis={"title": "Fecha"}, yaxis={"title": "Temperatura (C)"}, hovermode="closest"
    )
    return go.Figure(data=traces, layout=layout)


@app.callback(
    Output("bcn-avg-prcp-out", "children"),
    Output("bcn-acc-prcp-out", "children"),
    Output("bcn-monthly-prcp", "figure"),
    Input("bcn-submit-year", "n_clicks"),
    State("bcn-input-year", "value"),
)
def update_prcp_bcn(n_clicks, year):
    if n_clicks is not None and year is not None and 1980 <= year <= 2019:
        avg_prcp = bcn_avg_df.loc[year, "PRCP"]
        acc_prcp = bcn_acc_df.loc[year, "PRCP"]

        monthly_data = bcn_df_acc_by_month.loc[str(year), "PRCP"].copy()
        monthly_data.index = monthly_data.index.month_name()

        fig = go.Figure(
            data=go.Bar(x=monthly_data.index, y=monthly_data.values),
            layout=go.Layout(
                title=f"Precipitacion mensual acumulada - Barcelona {year}",
                xaxis={"title": "Mes"},
                yaxis={"title": "Precipitacion (litros/m2)"},
            ),
        )
        return (
            f"Precipitacion media diaria: {avg_prcp:.2f} litros/m2",
            f"Precipitacion acumulada: {acc_prcp:.2f} litros/m2",
            fig,
        )
    return "Precipitacion media diaria: - litros/m2", "Precipitacion acumulada: - litros/m2", {}


if __name__ == "__main__":
    app.run_server(debug=False)
