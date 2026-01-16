from transformers import pipeline
from huggingface_hub import login

token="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"
login(token=token)

summarizer=pipeline("text2text-generation",model="Sachin21112004/distilbart-news-summarizer")
sentiment=pipeline("text-classification")

def summarize(text):
    summary=summarizer(text)
    return summary[0]["generated_text"]

def analyzer(text):
    res=sentiment(text)
    print(res)
    return res


