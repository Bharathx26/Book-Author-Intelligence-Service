from src.book_orchestrator import get_book_intelligence
if __name__ == "__main__":
    title = input("Enter title of the book:")
    response = get_book_intelligence(title)
    print(response)