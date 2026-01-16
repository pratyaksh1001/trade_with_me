import datetime
import json

import bcrypt
import jwt
from fastapi import Request
from fastapi.responses import JSONResponse

from fastapi import APIRouter

from main import cache,connection
from register import hashfunc

cursor=connection.cursor()
login = APIRouter()


@login.post("")
async def login_fn(request:Request):
    data=await request.json()

    email=data['email']
    print(email)
    password=data['password']
    try:
        cursor.execute(f"select username,email,password from user where email='{email}'")
        user=cursor.fetchone()
        print(user)
    except:
        print("error")
    if user:
        print(bytes(password,"utf-8"),bytes(user[-1],"utf-8"))
        if bcrypt.checkpw(bytes(password,"utf-8"),bytes(user[-1],"utf-8")):
            token=jwt.encode(payload={"username":user[0],"email":user[1]},key="Pratyaksh",algorithm="HS256")
            cache.hset(token,mapping={"username":user[0],"email":user[1],"created_at":str(datetime.datetime.now())},value="Pratyaksh")
            return {"res":True,"username":user[0],"email":user[1],"token":token}
    return {"res":False}