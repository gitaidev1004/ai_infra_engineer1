# 시스템 구성도
```mermaid
flowchart TD
    U[이용자 브라우저]   W[ai-web-01<br/>Nginx 1.24]
    A[ai-app-01<br/>FastAPI + Uvicorn]   O[운영 도구<br/>opsctl.py]
    D[(ai-db-01<br/>PostgreSQL 16)]
    U -- "80 / 443" --> W
    W -- "8000" --> A
    A -- "5432" --> D
    A -. "app.log" .-> O
```
## 범례
- 사각형: 서버 또는 프로그램 / 원통: 데이터베이스
- 실선: 서비스 요청 흐름 / 점선: 로그·수집 자료의 흐름
