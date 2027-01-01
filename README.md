# study-fastapi

FastAPI를 기초부터 실무 수준까지 체계적으로 학습하고 실습하는 저장소입니다.

## 커리큘럼

- [ ] **Section 1. FastAPI 시작하기 & 기본기** (`01-basics/`)
  - FastAPI & ASGI(`uvicorn`) 동작 원리, 첫 API 작성, 자동 문서(`/docs`)
  - Path Parameter, Query Parameter, HTTP 메서드와 상태코드
- [ ] **Section 2. Pydantic v2로 요청/응답 모델링** (`02-pydantic/`)
  - `BaseModel`, 타입 힌트 기반 자동 검증, `Field` 제약 조건
  - Request / Response 스키마 분리, `response_model`
- [ ] **Section 3. 실무 프로젝트 구조 & 설정/예외 처리** (`03-project-structure/`)
  - `APIRouter`로 기능별 파일 분리
  - App Factory(`create_app`), `lifespan`, `pydantic-settings`
  - 커스텀 예외와 전역 예외 핸들러
- [ ] **Section 4. 의존성 주입(`Depends`) & 계층 분리** (`04-di-and-architecture/`)
  - `Depends` 원리와 `Annotated` 패턴, `yield` 의존성
  - Router → Service → Repository 구조
- [ ] **Section 5. 비동기(`async/await`) & 외부 API 연동** (`05-async-and-httpx/`)
  - `async def` vs `def` 차이, 이벤트 루프 블로킹 주의점
  - `httpx.AsyncClient`로 비동기 외부 API 호출
- [ ] **Section 6. 데이터베이스 연동 (SQLAlchemy 2.0 Async + Alembic)** (`06-database/`)
  - 모델 정의, 비동기 세션과 트랜잭션 관리, CRUD
  - Alembic 마이그레이션
- [ ] **Section 7. 인증/인가(JWT), 미들웨어 & 백그라운드 작업** (`07-auth-and-middleware/`)
  - 비밀번호 해싱, JWT 발급/검증, `Depends` 기반 로그인 체크
  - CORS, 미들웨어, `BackgroundTasks`
- [ ] **Section 8. 테스트(`pytest`) & Docker 배포** (`08-testing-and-docker/`)
  - `pytest` + `httpx.AsyncClient` 통합 테스트, `dependency_overrides`
  - 로깅, `uvicorn` 멀티 워커, Dockerfile

## 개발 환경 세팅

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## 코드 검사 & 테스트

```bash
ruff check .
pytest
```
