import requests
from mcp.server.fastmcp import FastMCP

BASE_URL = "https://openlibrary.org"

mcp = FastMCP("OpenLibrary Assistant")

@mcp.tool()
def search_books(query: str) -> list:
    """Recherche des livres sur OpenLibrary et retourne les 10 premiers résultats"""
    response = requests.get(
        f"{BASE_URL}/search.json",
        params={"q": query},
        timeout=10
    )
    if response.status_code != 200:
        return {"error": f"API Error {response.status_code}"}
    data = response.json()
    books = data.get("docs", [])[:10]
    return [
        {
            "title": b.get("title"),
            "author": b.get("author_name", ["Unknown"])[0],
            "year": b.get("first_publish_year"),
            "work_id": b.get("key")
        }
        for b in books
    ]

@mcp.tool()
def get_book_details(work_id: str) -> dict:
    """Récupère les détails d'un livre à partir de son work_id"""
    if not work_id.startswith("/works/"):
        work_id = f"/works/{work_id}"
    response = requests.get(f"{BASE_URL}{work_id}.json", timeout=10)
    if response.status_code == 404:
        return {"error": "Book not found"}
    if response.status_code != 200:
        return {"error": f"API Error {response.status_code}"}
    return response.json()
