from pathlib import Path
from whoosh import index
from whoosh.qparser import MultifieldParser, AndGroup


BASE_DIR = Path(__file__).resolve().parent
INDEX_DIR = BASE_DIR / "whoosh_index"


def search_pages(query):
    if not index.exists_in(str(INDEX_DIR)):  # whether the whoosh index exists
        return []

    ix = index.open_dir(str(INDEX_DIR))

    with ix.searcher() as searcher:
    # Search in both title and content fields
    # Give title matches a higher relevance weight

        parser = MultifieldParser(
            ["title", "content"],
            schema=ix.schema,
            fieldboosts={
            "title": 2.0,
            "content": 1.0
            },
            group=AndGroup
        )

        parsed_query = parser.parse(query)
        results = searcher.search(parsed_query)
        # Parse the user's query and execute the search

        return [
        {
        "url": result["url"],
        "title": result["title"],
        "content": result["content"],
        "score": result.score
        }
        for result in results
]
if __name__ == "__main__":
    query = input("Search: ")
    results = search_pages(query)

    if not results:
        print("Not found")
    else:
        for number, page in enumerate(results, start=1):
            print(number, page["title"])
            print(page["url"])
            print("Score:", page["score"])  
