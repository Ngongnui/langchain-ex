from fastapi import FastAPI

app=FastAPI()
#  create decorator function
@app.get("hello")
async def hello():
    return "hello DeepSeeds"