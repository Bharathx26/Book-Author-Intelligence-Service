from src.openlibrary_client import search_book, get_work, get_author
from src.wikipedia_client import get_author_summary

def get_book_intelligence(title):
    search_data = search_book(title)
    
    if search_data == {"error": "connection_failed"}:
        return "Please check your connection and try again"
    
    docs = search_data.get("docs")
    
    if not docs:
        return "This book does not exist, please type correct name of the book."
    
    results = []
    
    for doc in docs[:5]:
        try:
            work_key = doc.get("key")
            work_data = get_work(work_key)

            authors = work_data.get("authors", [])
            author_key = authors[0]["author"]["key"] if authors else None
            author_data = get_author(author_key) or {}
            author_name = author_data.get("name")
            author_summary = get_author_summary(author_name)

            first_published = work_data.get(
                "first_publish_date", doc.get("first_publish_year"))
            edition_count = doc.get("edition_count", "N/A")
            language_count = len(doc.get("language", []))

            result = {
                "Book Title": work_data.get("title"),
                "Author": author_name,
                "First Published": first_published,
                "Subjects": work_data.get("subjects", [])[:5],
                "Additional Metadata": {
                    "Number of Editions": f"{edition_count}+",
                    "Languages Available": f"{language_count}+"}}
            if author_summary:
                result["Author Summary"] = author_summary
            
            results.append(result)
        
        except Exception:
            continue

    return results
