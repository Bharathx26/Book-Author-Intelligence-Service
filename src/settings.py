import os
from dotenv import load_dotenv
load_dotenv()

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", 5))

OPENLIBRARY_URL = os.getenv(
    "OPENLIBRARY_URL", "https://openlibrary.org"  
)

WIKIPEDIA_URL = os.getenv(
    "WIKIPEDIA_URL", "https://en.wikipedia.org/api/rest_v1" 
)
