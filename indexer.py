import json
import shutil
from pathlib import Path
from whoosh import index
from whoosh.fields import Schema, ID, TEXT


BASE_DIR = Path(__file__).resolve().parent
PAGES_FILE = BASE_DIR / "pages.json"
INDEX_DIR = BASE_DIR / "whoosh_index"


def build_index():
    with PAGES_FILE.open("r", encoding="utf-8") as file:
        pages = json.load(file)
    #the structure of the Whoosh index:
    schema = Schema(
        url=ID(stored=True, unique=True),
        title=TEXT(stored=True),
        content=TEXT(stored=True)
    )
    # to remove the old index to create a fresh one
    if INDEX_DIR.exists():
        shutil.rmtree(INDEX_DIR)

    INDEX_DIR.mkdir()

    # create a new whoosh index using the defined schema
    ix = index.create_in(str(INDEX_DIR), schema)
    writer = ix.writer()
    for page in pages:
        writer.add_document(
            url=page["url"],
            title=page["title"],
            content=page["content"]
        )

    writer.commit()

    print(f"Indexed {len(pages)} pages successfully.")


if __name__ == "__main__":
    build_index()
