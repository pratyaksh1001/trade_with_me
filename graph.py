import datetime
import json

from fastapi import APIRouter,Request
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import requests
import pprint
import plotly.express as px
import plotly.io as pio
import redis

cache=redis.Redis(host='localhost', port=6379, db=0)

api_key="O6BWB7HCVI1G1FR6"
stock_url="https://www.alphavantage.co/query"
stock_url_api=f"https://www.alphavantage.co/query?apikey={api_key}"

def make_df(symbol,series):

    x=""
    if series=="TIME_SERIES_WEEKLY":
        x="Weekly Time Series"
    elif series=="TIME_SERIES_MONTHLY":
        x="Monthly Time Series"
    elif series=="TIME_SERIES_DAILY":
        x="Time Series (Daily)"
    elif series=="TIME_SERIES_INTRADAY":
        x="Time Series (30min)"
    print()
    print(symbol, series,x,sep="\t")

    if x=="Time Series (5min)":
        data = requests.get(f"{stock_url_api}&function={series}&symbol={symbol}&interval=5min")
        data = data.json()
    else:
        data=requests.get(f"{stock_url_api}&function={series}&symbol={symbol}")
        data=data.json()
    print(data)
    data=data[x]
    dates=[]
    opens=[]
    highs=[]
    lows=[]
    volumes=[]
    closes=[]

    for i in data.keys():
        dates.append(i)
        opens.append(float(data[i]["1. open"]))
        highs.append(float(data[i]["2. high"]))
        lows.append(float(data[i]["3. low"]))
        closes.append(float(data[i]["4. close"]))
        volumes.append(float(data[i]["5. volume"]))
    dates=dates[::-1]
    opens=opens[::-1]
    highs=highs[::-1]
    lows=lows[::-1]
    closes=closes[::-1]
    volumes=volumes[::-1]
    payload={
        "dates": dates,
        "opens": opens,
        "highs": highs,
        "lows": lows,
        "closes": closes,
        "volumes": volumes
    }
    df=pd.DataFrame(data=payload)
    return df


def stock_fetch(symbol,series):
    df=make_df(symbol,series)
    graph=px.area(df,x="dates",y="opens",color_discrete_sequence=["green"],).update_layout(plot_bgcolor="black",paper_bgcolor='lightgrey')
    #graph.show()
    graph=pio.to_html(graph,full_html=False,include_plotlyjs="cdn")
    return graph


#stock_fetch("ADANIENT.BSE","TIME_SERIES_WEEKLY")