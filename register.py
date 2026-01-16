import datetime

from fastapi import APIRouter
from fastapi import Request
import bcrypt
import pymysql
import jwt

from main import connection, cache

register = APIRouter()
cursor=connection.cursor()

def hashfunc(password):
    salt=bcrypt.gensalt()
    pass_hash=bcrypt.hashpw(password.encode("utf-8"),salt)
    return pass_hash


@register.post("/")
async def register_func(request: Request):
    data=await request.json()
    password=data["password"]
    pass_hashed=hashfunc(password)
    user=data["username"]
    email=data["email"]
    try:
        cursor.execute("insert into user values(%s,%s,%s)",(user,email,pass_hashed))
    except:
        return {"error":"user exists"}
    payload={"username":user,"email":email,"created_at":str(datetime.datetime.now())}
    connection.commit()
    token = jwt.encode(payload, "Pratyaksh", algorithm="HS256")
    print(token)
    cache.hset(token,mapping={"username":user,"email":email,"password":pass_hashed,"token":token,"created_at":str(datetime.datetime.now())})
    print(cache.hget(email,"token"))