# IKW Search Engine

A simple search engine for the University of Osnabrück's Institute of Cognitive Science (IKW) website. The project includes a web crawler, a search index built with Whoosh and a web interface developed with Flask.


## Installation

1. Clone the repository:

```bash
git clone https://github.com/yejin-m/search-engine.git
cd search-engine
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

On macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the following steps in order.

### 1. Crawl the website

```bash
python crawler.py
```

The crawler collects web pages and saves their URLs, titles, and content in `pages.json`.

### 2. Build the search index

```bash
python indexer.py
```

This creates the Whoosh index from the crawled pages.

### 3. Start the web application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

Enter a search query to find relevant pages.

### Note:
- The crawler is currently limited to 20 pages (`max_pages = 20`) for testing purposes. This limit can be increased in `crawler.py` if more pages need to be crawled.

