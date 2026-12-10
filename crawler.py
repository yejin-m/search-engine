import json
import time
import re  #regular expression
from pathlib import Path
from urllib.parse import urlparse, urljoin, urldefrag

import requests
from bs4 import BeautifulSoup
    # 1. 웹페이지 가져오기
    # 2. HTML인지 확인
    # 3. 본문 텍스트 추출
    # 4. Index에 내용 추가
    # 5. 같은 서버의 새로운 링크를 agenda에 추가

#configuration
#start server and visit limit
start_url = "https://www.uni-osnabrueck.de/fb8/en/ikw"
allowed_server = urlparse(start_url).netloc.lower() #keep only the server part of the url, not to crawl other servers
allowed_path = urlparse(start_url).path.rstrip("/")

#final crawling, max_pages = none
max_pages = 20  #in test, get maximum 20 pages
request_delay = 1.0 #seconds between page requests
output_dir = Path(__file__).resolve().parent  #save json file in the same directory as crawler.py

#chech whether the url belongs to the same server
def same_server(url):
     """Only follow HTTP/HTTPS links to the starting URL's server."""
     parsed = urlparse(url)
     return (
          parsed.scheme in ("http", "https")  #check if the url protocol is http or https
          and parsed.netloc.lower() == allowed_server  #check if the url server is the same as the starting url server
          and (
              parsed.path.rstrip("/") == allowed_path
              or parsed.path.startswith(allowed_path + "/")
              
          )
     )

#extract words from the text
def extract_words(text):
    """split the text into words, convert to lowercase for the dictionary index"""
    return re.findall(r"\b\w+\b", text.lower())

#main crawling function

pages = []
index = {}

def crawl():
#initialize the url stack
    agenda = [start_url] #List to store future URLs
    queued = {start_url} #A set that records all URLs added to the crawl queue so far
    visited = set() #Records of URLs actually attempted to visit

    #initialize the collected data and index
    pages = [] #List to store collected webpage information
    index = {} #Stores each word as a key and the list of URLs containing that word as its value

    #create a requests session
    session = requests.Session()

    session.headers.update({
         "user-agent": "StudentSearchEngine/1.0 (course project)"
    })
    #identify the program requesting the server

    #crawl the web pages
    while agenda and (max_pages is None or len(pages) < max_pages):
        url = agenda.pop() #get the last url from the agenda list
        if url in visited or not same_server(url): #avoid duplicate vitits
            continue
        visited.add(url)
        try: #retrieve the web page
            response = session.get(
                url,
                timeout=15,
                allow_redirects=False #do not follow redirects to other servers
            )
        except requests.RequestException as error: #execute if the request fails
            print(f"Request failed: {url} ({error})")
            time.sleep(request_delay)
            continue  #continue to the next url
        time.sleep(request_delay) #wait for a second before the next request

        #handle redirects
        if response.is_redirect: # Check if the server sent a response to move to a different URL
            location = response.headers.get("Location")
            if location:
                target, _ = urldefrag(urljoin(url, location)) #Convert to an absolute URL and remove the fragment
                if same_server(target) and target not in queued: #If the URL is on the same server and not yet queued, add to the visit list
                    agenda.append(target)
                    queued.add(target)
            continue  #Do not process the redirect response as an HTML document
        if response.status_code != 200: #if the response is not 200 OK, print the status code and url
            print(f"Skipped HTTP {response.status_code}: {url}")
            continue

        #process the HTML response only
        content_type = response.headers.get(
            "Content-Type", ""
        ).lower() #get the response content type in lowercase

        if "text/html" not in content_type: #if the response is not HTML, skip non-HTML pages
            print(f"Skipped non-HTML: {url}")
            continue

        #parse HTML with BeautifulSoup
        soup = BeautifulSoup(response.content, "html.parser") #convert HTML into a BeautifulSoup object
        title_tag = soup.find("title") #find the first title element
        heading = soup.find("h1") #find the first h1 element

        if title_tag and title_tag.get_text(strip=True): #if the title exists and is not empty, use the title element as the page title
            title = title_tag.get_text(" ", strip=True)
        elif heading and heading.get_text(strip=True): #if no title exists but h1 contains text, use h1 as the page title
            title = heading.get_text(" ", strip=True)
        else:
            title = url  #if neither title nor h1 is available, use the url as the title

        #remove unnecessary content
        for element in soup(["script", "style", "noscript"]): #find script, style, and noscript elements, remove the elements and their contents
            element.decompose()
        content = soup.get_text(" ", strip=True) #extract text without HTML tags

        #save documents and update Index
        pages.append({
            "url": url,
            "title": title,
            "content": content
        })  #store the page url, title, and content
        for word in sorted(set(extract_words(content))): #extract, duplicate and sort words from the content
            index.setdefault(word, []).append(url)  #add the page url to each word's index entry
        print(f"Crawled {len(pages)}: {title} ({url})")  #print information about the crawled page

        #find new links
        for link in soup.select("a[href]"):  #find all links with an href attribute
            target, _ = urldefrag(urljoin(url, link["href"])) #resolve relative urls and remove fragments
            if same_server(target) and target not in queued:  #if on the same server and not yet queued, add the new url to the stack and record it to prevent duplication
                agenda.append(target)
                queued.add(target)

    #save JSON files, create the each path for pages.json and index.json
    pages_path = output_dir / "pages.json"
    index_path = output_dir / "index.json"

    #save collected pages
    with pages_path.open("w", encoding="utf-8") as file: #open the file in write mode
        json.dump(pages, file, ensure_ascii=False, indent=2) #save collected pages as JSON, preserve unicode characters, add indentatiion

    #save dictionary Index
    with index_path.open("w", encoding="utf-8") as file: #open the index file in write mode
        json.dump(
            index,
            file,
            ensure_ascii=False,
            indent=2,
            sort_keys=True  #sort dictionary keys
        ) #save the index in json format

    #print final results
    print(f"Finished: {len(pages)} pages and {len(index)} unique words") #print page count and unique word count
    print(f"Saved to {pages_path} and {index_path}") #print the json file path

if __name__ == "__main__":
    crawl() #run only when the file is executed directly, start crawling