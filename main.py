from src.tools.tools import web_search, scrape_url

# output = web_search("Latest news on AI research")
# print(output)

# result = scrape_url("https://news.mit.edu/topic/artificial-intelligence2")
# print(result)

r = web_search.invoke("Latest news on AI research")
print(r)