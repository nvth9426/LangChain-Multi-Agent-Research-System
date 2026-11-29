from src.tools.tools import web_search, scrape_url
from src.pipelines.pipeline import run_research_pipeline

# output = web_search("Latest news on AI research")
# print(output)

# result = scrape_url("https://news.mit.edu/topic/artificial-intelligence2")
# print(result)

topic = "The impact of AI on job market in 2026"
run_research_pipeline(topic)