agenda = [start_url]
visited = set()

while agenda:
    url = agenda.pop()

    if url in visited:
        continue

    visited.add(url)

    # 1. 웹페이지 가져오기
    # 2. HTML인지 확인
    # 3. 본문 텍스트 추출
    # 4. Index에 내용 추가
    # 5. 같은 서버의 새로운 링크를 agenda에 추가


index = {
    "artificial": ["URL1", "URL2"],
    "intelligence": ["URL1", "URL2"],
    "web": ["URL2"],
    "programming": ["URL3"]
}