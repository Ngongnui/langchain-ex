

import os
import requests
from config import load_google_llm
from langchain.schema import SystemMessage, HumanMessage, AIMessage
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler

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


def main():
    # --- setup
    llm = load_google_llm()
    

    topic = input("What news are you interested in? ")
    loader = NewsLoader()
    news_info = loader.get_summary(topic)

    if news_info == "No news articles found.":
        print(news_info) 
        return

    system_instruction = (
        "You are a helpful football analyst. "
        "Use the provided news context and your general football knowledge. "
        "For each user query, also include:\n"
        "- summary: a concise 2-sentence factual summary of the news.\n"
        "- sentiment: one of 'positive', 'negative', or 'neutral'.\n"
        "- key_topics: 3–5 key topics or keywords.\n"
        "- credibility: a 1–2 sentence assessment of the article's credibility."
        "- the response should be well presented and not more that 100 token and 6 lines"
    )

    chat_history = [
        SystemMessage(content=system_instruction),
        SystemMessage(content=f"News context:\n{news_info}")
    ]


    while True:
        user_input = input("user: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            break

        chat_history.append(HumanMessage(content=user_input))

        print("📰:", end=" ", flush=True)
        response = llm.invoke(chat_history)
        chat_history.append(AIMessage(content=response))
        print(response)  # prints after streaming completes


if __name__ == "__main__":
    main()
