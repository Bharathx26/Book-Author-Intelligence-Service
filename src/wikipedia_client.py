import requests
from urllib.parse import quote
from src.settings import REQUEST_TIMEOUT
HEADERS = {
    'User-Agent': 'Book&Author Intelligence Service/1.0 (bkumar@fifthbridgetech.com)'} 
  #header file is required as per the wikipedia API documentation
def get_author_summary(author_name):
    if not author_name:
        return None
    
    formatted = (   #wikipedia API cannot figure out data with spaces or periods, we change the format for wikipedia API
        author_name
        .replace(". ", "._")   
        .replace(".", "._")    
        .replace("  ", " ")   
        .replace(" ", "_"))
    formatted = quote(formatted)
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{formatted}" #takes in the formatted name to fetch data from wikipedia API
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT, headers=HEADERS)
        if response.status_code != 200:
            print(f"DEBUG: Wikipedia API failed with status code {response.status_code} for author: {author_name}")
            return None

        data = response.json()
        summary = data.get("extract")

        return summary if summary else None

    except requests.exceptions.RequestException as e:
        print(f"DEBUG: Network error during Wikipedia request: {e}")
        return None
