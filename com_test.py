from config import load_google_llm
llm=load_google_llm()
print(f"google llm{llm}")
responce=llm.invoke("give a short story of not more than 10 line about magnecia")
print(f"the responce is:{responce}")
for part in llm.stream("the story of magnecia with a rellation to magnet"): 
    print(part, end="",flush=True)
