import json

import lmstudio as lms
from pydantic import BaseModel
from pprint import pprint

class News(BaseModel):
    title: str
    body: str
    summary: str

def send_to_llm(text):
    model = lms.llm("gemma-3-1b-it-qat")
    result = model.respond(f"{text}",response_format=News)
    result=json.loads(result.content)

    return result


'''from news_scraper import scrape_news

res=scrape_news("donald trump")
for i in res[:5]:
    x=json.loads(send_to_llm(i))
    pprint(x)'''