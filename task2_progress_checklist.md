# Task 2 — Search Engine 프로젝트 진행 체크리스트

> 사용 방법: VS Code에서 이 파일을 열고 완료한 항목의 `[ ]`를 `[x]`로 바꾸고 Ctrl+S로 저장하세요.

## 필수 구성요소

- Crawler (검색 앱과 독립적으로 실행)
- Index
- Query Parser & Search Algorithm
- User Frontend (Flask)

## 전체 진행 사항

### Phase 1 — Git 및 기본 파일 준비
*Week 1 · 환경 설정 이후*

- [ ] .gitignore와 requirements.txt 확인
- [ ] GitHub 저장소 생성 및 팀원 접근 권한 설정
- [ ] README.md 기본 구조 작성
- [ ] crawler.py 생성

### Phase 2 — Web Crawler 구현
*Week 1 · 첫 번째 핵심 기능*

- [ ] 시작 URL 하나 선정
- [ ] requests로 HTML 페이지 가져오기
- [ ] BeautifulSoup로 링크와 텍스트 추출
- [ ] 상대 URL을 절대 URL로 변환
- [ ] 시작 서버의 링크만 허용하고 HTML 응답만 처리
- [ ] 방문한 URL 관리 및 새 URL 탐색
- [ ] 여러 페이지가 실제로 수집되는지 테스트

### Phase 3 — 간단한 Index와 Search
*Week 1 · 메모리 기반 검색*

- [ ] 단어 → URL 목록을 갖는 Python dictionary 생성
- [ ] HTML 텍스트를 단어 단위로 처리
- [ ] search(words) 함수 작성
- [ ] 모든 검색어가 포함된 페이지만 반환하도록 테스트

### Phase 4 — Whoosh 기반 검색 엔진
*Week 2*

- [ ] Whoosh 설치 및 requirements.txt 갱신
- [ ] Whoosh Index 생성 및 디스크에 저장
- [ ] 수집된 웹페이지를 Whoosh에 등록
- [ ] 사용자 검색어를 파싱하고 결과 반환
- [ ] Crawler와 검색 프로그램을 별도로 실행하도록 연결

### Phase 5 — Flask 웹페이지
*Week 2*

- [ ] Flask 설치 및 requirements.txt 갱신
- [ ] GET / 에 검색 폼 구현
- [ ] GET /search?q=... 에 검색 결과 구현
- [ ] 검색 결과 URL을 클릭 가능한 링크로 표시
- [ ] 브라우저에서 전체 검색 과정 테스트

### Phase 6 — 기능 개선 및 추가 점수
*Week 3*

- [ ] Index에 페이지 제목 등 추가 정보 저장
- [ ] 검색 결과에 제목과 teaser text 표시
- [ ] 검색 엔진 추가 기능 1개 구현
- [ ] UI 디자인 또는 사용성 개선 1개 구현
- [ ] 필요하다면 제공된 Demo Server에 배포 (선택 사항)

### Phase 7 — 문서화 및 최종 제출
*마무리*

- [ ] 코드에 설명 주석 작성
- [ ] README에 설치·크롤링·검색·실행 순서 명시
- [ ] 팀원별 기여 내용 정리
- [ ] 최종 코드 실행 및 GitHub 상태 확인
- [ ] GitHub URL 또는 ZIP 파일 제출

## 제출 전 확인

- 과제 요구사항 구현: 7점
- 코드 주석 및 README: 1점
- 검색 엔진 추가 기능 + UI 개선: 2점
- 선택 사항: 제공된 데모 서버 배포

## 참고 프로젝트 구조

```text
search-engine/
├── .gitignore
├── requirements.txt
├── README.md
├── crawler.py
├── indexer.py
├── search.py
├── app.py
├── templates/
│   ├── index.html
│   └── results.html
└── static/
    └── style.css
```
