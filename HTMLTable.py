from dash import Dash, html, dcc
import dash_mantine_components as dmc
import SQLConnect as mysql

def generate_summary_table(dataframe, max_rows=10):
    return html.Table([
        html.Thead(
            html.Tr([html.Th(dataframe.columns[0]),
            html.Th(dataframe.columns[1]),
            html.Th(dataframe.columns[2]),
            html.Th(dataframe.columns[3])])
        ),
        html.Tbody([
            html.Tr([
                    html.Td(dataframe.iloc[i]['CompanyName'], style={'padding-left': '5px', 'padding-right': '5px' }),
                    html.Td(dataframe.iloc[i]['SQLInstance'],style={'padding-left': '5px', 'padding-right': '5px'  }),
                    html.Td(dataframe.iloc[i]['DayOfMonth'],style={'padding-left': '5px', 'padding-right': '5px'  }),
                    html.Td(dataframe.iloc[i]['CREATEDDATE'],style={'padding-left': '5px', 'padding-right': '5px'  })
                    ]) for i in range(min(len(dataframe), max_rows))
        ])

    ],
    className = 'summary')


def generate_any_table(dataframe, max_rows=10):
    shortdf = dataframe.iloc[: , :-2]
    return html.Table(
            [
            html.Thead(
                html.Tr([html.Th(col) for col in shortdf.columns ])

            ),
            html.Tbody([
              html.Tr([
                    html.Td(shortdf.iloc[i][col], style={'padding-left': '5px', 'padding-right': '5px' })
                   for col in shortdf.columns ]
                    )  for i in range(min(len(shortdf), max_rows))

            ])
         ],
        className = 'summary')

datatable = mysql.get_sql_data()
generate_any_table(datatable)