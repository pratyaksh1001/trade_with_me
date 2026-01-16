from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from starlette.responses import FileResponse

## cache
import redis
cache = redis.Redis(host="localhost", port=6379, db=0)


### database connection
import pymysql
connection=pymysql.connect(host="localhost",user="root",password="7898",db="pratyaksh",charset="utf8")
cursor=connection.cursor()

app = FastAPI()
origins = ["http://localhost:3000","http://127.0.0.1:3000","http://10.141.227.157:3000","*"]

app.mount("/static", StaticFiles(directory="static"), name="static")
templates= Jinja2Templates(directory="templates")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

### routes import
from register import register
from login import login
from images import image
from auth import auth
from market import market
app.include_router(register,prefix="/register")
app.include_router(login,prefix="/login")
app.include_router(image,prefix="/images")
app.include_router(auth,prefix="/auth")
app.include_router(market,prefix="/bse")

@app.get("/")
async def hero(request: Request):
    return {"Hello": "World"}
