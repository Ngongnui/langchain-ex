from config import load_google_llm
from langchain_core.prompts import ChatPromptTemplate
from langchain.schema import SystemMessage, HumanMessage, AIMessage
import os
import requests

# class NewsLoader:
#     def __init__(self, api_key=None):
#         self.api_key = api_key or os.getenv("NEWS_API_KEY")
#         self.base_url = "https://newsdata.io/api/1/news"


#     def get_news(self,topic,language="en"):
#         params ={
#             "apikey":self.api_key,
#             "q":topic,
#             "language":language
                    
#         }
        


#     def fetch_news(self, topic, language="en"):
#         params = {
#             "apikey": self.api_key,
#             "q": topic,
#             "language": language
#         }
#         response=requests.get(self.base_url,params=params)
#         if response .status_code==200:
#             data=response.json()
#             news_article=data.get("results",[])
#             return news_article
#         else:
#             print(f"error:{response.status_code}")
#             return[]



#     def get_summary(self, topic):
#         articles = self.fetch_news(topic)
#         if not articles:
#             return "No news articles found."
#         summary = "\n".join(article.get("title", "") for article in articles)
#         return summary

# #    Load model for news context
# llm = load_google_llm()
# topic = input("What news are you interested in? ")
# loader = NewsLoader()
# news_info = loader.get_summary(topic)



# if news_info == "No news articles found.":
#     print(news_info)
# else:    
#     #    System instructions for the chat model
#     system_instruction = (
#     "You are a helpful football analyst. If the provided news context "
#     "does not have the answer, use your own general football knowledge."
# # )
# #     system_instruction = (
# #         "You are a helpful news analyst who answers ONLY news-related questions "
# #         "based on the following context:\n{context}\n\n"
# #         "Provide concise, factual summaries, avoid speculation, and keep replies "
# #         "under 100 tokens."
#     )

   


#     #    Create a chat template with placeholders
    
#     chat_template = ChatPromptTemplate.from_messages([
#     ("system", system_instruction),   # <-- comma here
#     ("human", "{user_query}")
# ])


#     # Conversation history starts with system + context
   

# # while True:
# #     user_text = input("user: ").strip()
# #     if user_text.lower() in {"quit", "exit"}:
# #         break
# #     messages = chat_template.format_messages(
# #         context=news_info,
# #         user_query=user_text
# #     )
# #     response = llm.invoke(messages)
# #     print("📰:", response)

# while True:
#     user_input = input("user: ").strip()
#     if user_input.lower() in {"quit", "exit"}:
#         break
    
#     messages = []  # create an empty list to store messages

#     messages.append(HumanMessage(content=user_input))
#     response = llm.invoke(messages)
#     messages.append(AIMessage(content=response))
#     print("📰:", response)




from config import load_google_llm
from langchain.schema import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
import os, requests

class NewsLoader:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("NEWS_API_KEY")
        self.base_url = "https://newsdata.io/api/1/news"

    def fetch_news(self, topic, language="en"):
        params = {"apikey": self.api_key, "q": topic, "language": language}
        r = requests.get(self.base_url, params=params)
        if r.status_code == 200:
            return r.json().get("results", [])
        return []

    def get_summary(self, topic):
        articles = self.fetch_news(topic)
        if not articles:
            return "No news articles found."
        return "\n".join(a.get("title", "") for a in articles)

# --- setup
llm = load_google_llm()
topic = input("What news are you interested in? ")
loader = NewsLoader()
news_info = loader.get_summary(topic)
callbacks=[StreamingStdOutCallbackHandler()],  
streaming=True

if news_info == "No news articles found.":
    print(news_info)
    exit()

system_instruction = (
    "You are a helpful football analyst. "
    "You can also use your own general football knowledge when needed."
)

# ✅ keep conversation history here
chat_history = [
    SystemMessage(content=system_instruction),
    SystemMessage(content=f"News context:\n{news_info}")
]

while True:
    user_input = input("user: ").strip()
    if user_input.lower() in {"quit", "exit"}:
        break

    # add new human message
    chat_history.append(HumanMessage(content=user_input))

    # send **all** messages so far
    response = llm.invoke(chat_history)

    # record the model’s reply so it’s remembered next turn
    chat_history.append(AIMessage(content=response))
    print("📰:", response)


