import json

with open("pages.json", encoding="utf-8") as file:
    pages = json.load(file)

with open("index.json", encoding="utf-8") as file:
    index = json.load(file)

pages_by_url = {}

for page in pages:
    pages_by_url[page["url"]] = page


def search_pages(query_words):
    results = None

    for query in query_words:
        if query in index:
            word_pages = set(index[query])

            if results is None:
                results = word_pages
            else:
                results = results.intersection(word_pages)
        else:
            results = set()
            break

    if not results:
        return []

    matched_pages = []

    for url in results:
        matched_pages.append(pages_by_url[url])

    return matched_pages

if __name__ == "__main__":
    query_words = input("Search: ").lower().split()

    results = search_pages(query_words)

    if not results:
        print("Not found")
    else:
        for number, page in enumerate(results, start=1):
            print(number, page["title"])
            print(page["url"])
