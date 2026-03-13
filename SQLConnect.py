from sqlalchemy import create_engine
import sqlalchemy
import pandas as pd
import SQLQuery as sq


#Have to have pyodbc installed as it's used  in the connection string,
# but don't have to actually import it.
#import pyodbc

def sql_connect(sqlquery):
    host = 'cloud-db01.database.windows.net'
    databasename = 'cloud-db01'
    user = 'fsreadonly'
    password = str("Hi88^$$3wwe")

    ##use URL.create to generate the connection string, including mssql+pyodbc
    connection_string = sqlalchemy.engine.URL.create("mssql+pyodbc", database=databasename, host=host,
                                            username=user, password=password, query={'driver': 'SQL Server'})
    engine = create_engine(connection_string)

 #   sqlquery = ("select  c.CompanyName, count(si.Name) as NumInstances "
 #               "from sqlinstances si join customers c on si.CustomerId = c.id "
 #               "where si.IsActive = 1 group by c.CompanyName")

    #Use the pandas read_sql_query to return the dataset as a dataframe
    return pd.read_sql_query(sqlquery, engine)

sqlquery = ("select  c.CompanyName, count(si.Name) as NumInstances "
                "from sqlinstances si join customers c on si.CustomerId = c.id "
                "where si.IsActive = 1 group by c.CompanyName")

sqlquery = ("exec usp_ssrs_missedAssessments")

def get_sql_data():
    df = sql_connect(sqlquery)
    return df