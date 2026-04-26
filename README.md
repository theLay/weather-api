# Weather API

FastAPI + httpx로 만든 날씨 조회 API. Open Meteo (무료, 인증키 불필요)에서 현재 날씨를 가져옵니다.

## 실행

```bash
poetry install
poetry run uvicorn weather_api.main:app --reload
```

API 문서: http://localhost:8000/docs

## 엔드포인트

| Method | Path | 설명 |
|--------|------|------|
| GET | `/weather?city=seoul` | 도시 현재 날씨 조회 |
| GET | `/cities` | 지원 도시 목록 |

지원 도시: `seoul`, `busan`, `jeju`, `tokyo`, `newyork`

## 응답 예시

```json
{
  "city": "seoul",
  "time": "2026-04-26T15:30",
  "temperature_c": 21.6,
  "windspeed_kmh": 6.5,
  "weathercode": 0
}
```

## 주요 학습 포인트

- `async def` + `httpx.AsyncClient` 로 외부 API 비동기 호출
- FastAPI `Query()` 로 쿼리 파라미터 검증
- `HTTPException` 으로 404 에러 처리
- poetry로 패키지 관리 + `src/` 레이아웃
