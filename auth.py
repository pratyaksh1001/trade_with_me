import json

from fastapi import APIRouter,Request
from main import cache,connection
auth=APIRouter()
cursor=connection.cursor()

@auth.post("")
async def auth_user(req:Request):
    token=await req.body()
    token=token.decode()
    print(type(token))
    print(token)
    token=(json.loads(token))
    token=token["token"]
    if token is None:
        return {"auth":False}
    else:
        cached_username=cache.hget(token,"username")
        print(cached_username)
        if cached_username is None:
            return {"auth":False}
        else:
            return {"auth":True,"username":cached_username}