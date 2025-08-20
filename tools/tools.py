from langchain_tavily import TavilySearch

def get_profile_url_tavily(name: str) -> str:
    """ Search for LinkedIn profile or Twitter Profile page"""
    search = TavilySearch()
    res = search.run(f"{name}")
    return res
