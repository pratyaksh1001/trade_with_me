from fastapi import APIRouter,Request
from fastapi.responses import FileResponse

image=APIRouter()

@image.get("/hero_image")
async def hero_image(request: Request):
    return FileResponse("static/hero_image.png")

@image.get("/product_image")
async def product_image(request: Request):
    return FileResponse("static/trade_for_me.png")


@image.get("/dynamic")
async def corousel(request: Request):
    params=dict(request.query_params)
    img_name=params["img_name"]
    return FileResponse(f"static/{img_name}")