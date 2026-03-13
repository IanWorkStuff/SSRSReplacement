from dash import Dash, html, dcc
import dash_mantine_components as dmc
import pandas as pd
import HTMLTable as mytable
import SQLConnect as mysql

app = Dash()

datatable = mysql.get_sql_data()

print(datatable)

app.layout = dmc.MantineProvider(html.Div([
    #html.H1(children='SQL Health Check'),
    #generate_intro_table(df_IntroTable),
    html.H2(children='Report Summary'),
    mytable.generate_any_table(datatable),
    html.A("Link to my document", href="/assets/SQL Daily Checks - SQL Authentication.htm", target='_blank')

    ],
    style={'margin-left': '1vw', 'margin-right': '1vw'}))



if __name__ == '__main__':
    app.run(debug=True)