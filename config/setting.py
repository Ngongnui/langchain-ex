def enviromental_variable():
    import os
    from dotenv import load_dotenv, find_dotenv
    load_dotenv(find_dotenv())
    GOOGLE_API_KEY=os.getenv("GOOGLE_API-KEY")
    OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
    GROQ_API_KEY=os.getenv("GROQ_API_KEY")
    NEWS_API_KEY=os.getenv("NEWS_API_KEY")
    print("my API keys are loading........")
    print(GOOGLE_API_KEY,OPENAI_API_KEY,GROQ_API_KEY)

    # load google llm
def load_google_llm():
    from langchain_google_genai import GoogleGenerativeAI
 # loading our key 
    enviromental_variable()
    google_llm=GoogleGenerativeAI(model="gemini-2.5-flash",temperature=0.9,)
    return google_llm

def load_google_chat_model():
   from langchain_google_genai import GoogleGenerativeAI
 #    loading key
   enviromental_variable()
   google_chat_model=GoogleGenerativeAI(model="gemini-2.5-flash",temperature=0.9)
   return google_chat_model

def load_groq_chat_model():
    from langchain_groq.chat_models import ChatGroq
    enviromental_variable()
    groq_chat_model = ChatGroq(model="llama-2-70b-chat", temperature=0.9)
    return groq_chat_model

def newscontext(topic):
    import requests
    import os
    
    url="https://newsdata.io/api/1/news"
    response=requests.get(url)
    data=response.json()
    articles=data.get("results", [])
    if not articles:
        return "No news articles found."
    news_summary=""
    for article in articles[:2]:  # Limiting to first 2 articles
        title=article.get("title", "No title")
        description=article.get("description", "No description")
        news_summary+=f"Title: {title}\nDescription: {description}\n\n"
    return news_summary

