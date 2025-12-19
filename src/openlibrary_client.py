import requests
from src.settings import OPENLIBRARY_URL, REQUEST_TIMEOUT


def search_book(title):
    url = f"{OPENLIBRARY_URL}/search.json"
    params = {"title": title}
    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        return {"error": "connection_failed"}

def get_work(work_key):
    url = f"{OPENLIBRARY_URL}{work_key}.json"
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()

def get_author(author_key):
    url = f"{OPENLIBRARY_URL}{author_key}.json"
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()
