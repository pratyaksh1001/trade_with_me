import json
import pprint

import requests
from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse,RedirectResponse

from main import cache
from graph import *
import times_of_india
import llm

market=APIRouter()

#api_key="3K7GK9UJ8IQ9QT22"
api_key="YEX4MTVKANS10YHP"
#api_key="O6BWB7HCVI1G1FR6"
stock_url="https://www.alphavantage.co/query"
stock_url_api=f"https://www.alphavantage.co/query?apikey={api_key}"




@market.post("/search")
async def search(request: Request):
    q=await request.json()
    q=q["query"]
    data=cache.lrange(f"search_{q}",0,-1)
    if data!=[]:
        print("\n cache hit \n")
        pprint.pprint(data)
        print(type(data))
        temp=[]
        for i in data:
            pprint.pprint(i)
            temp.append(json.loads(i))
        return {"result":temp}

    else:
        print("\n cache miss \n")
        data=requests.get(f"{stock_url_api}&function=SYMBOL_SEARCH&keywords={q}").json()
        data=data["bestMatches"]
        res=[]
        for item in data:
            t={}
            for key, value in item.items():
                key=str(key).split(" ")[1]
                t[key]=value
            res.append(t)
        pprint.pprint(res)
        [cache.rpush(f"search_{q}", json.dumps(t)) for t in res]
        cache.expire(f"search_{q}", 36000)
        return {"result":res}


@market.post("/stock")
async def stock(request: Request):
    q=await request.json()
    symbol=q["symbol"]
    series=q["series"]
    print(q)
    cache.hset(f"curr_stock", mapping=q)


@market.get("/graph")
def graph(request: Request):
    symbol=request.query_params.get("symbol")
    series=request.query_params.get("series")
    print(symbol,series)
    res:pd.DataFrame=make_df(symbol,series)
    res=res.to_dict(orient="records")
    print(res)
    return res


@market.get("/news")
async def news(request: Request):
    topic=cache.hget("curr_stock","name").decode("utf-8")
    print(topic)
    res=times_of_india.scrape_news(topic)
    print(res)
    res=[llm.send_to_llm(i) for i in res[:5]]
    for i in res:
        print(i)
    return {"result":res}
