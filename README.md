# study-fastapi

FastAPI를 기초부터 실무 수준까지 체계적으로 학습하고 실습하는 저장소입니다.

## 커리큘럼

### Section 1. FastAPI 시작하기 & 기본기 (`01-basics/` · `section/01-basics`)
- [ ] **1-1.** ASGI(`uvicorn`) 동작 원리, 첫 API 작성, 자동 문서(`/docs`, `/redoc`)
- [ ] **1-2.** Path / Query / Header 파라미터 & 타입 변환
- [ ] **1-3.** HTTP 메서드와 상태코드(`status`)
- [ ] **과제:** 인메모리 메모(Notes) 기본 API 구현

### Section 2. Pydantic v2 모델링 & 데이터 검증 (`02-pydantic/` · `section/02-pydantic`)
- [ ] **2-1.** `BaseModel`, `Field` 제약 조건, `422` 검증 에러 구조 이해
- [ ] **2-2.** Request / Response 스키마 분리, `response_model`
- [ ] **2-3.** `field_validator`, `model_validator`, `ConfigDict`
- [ ] **과제:** 도서(Books) CRUD API + 커스텀 검증 구현

### Section 3. 실무 프로젝트 구조, 설정 & 예외 처리 (`03-project-structure/` · `section/03-project-structure`)
- [ ] **3-1.** `APIRouter` 도메인별 분리 & API 버저닝(`/api/v1`)
- [ ] **3-2.** App Factory(`create_app`), `lifespan`, `pydantic-settings`
- [ ] **3-3.** 커스텀 도메인 예외 계층 + 전역 예외 핸들러
- [ ] **과제:** 태스크 관리 API 실무 뼈대 구축

### Section 4. 의존성 주입(`Depends`) & 계층 분리 (`04-di-and-architecture/` · `section/04-di-and-architecture`)
- [ ] **4-1.** `Depends()` 동작 원리, `Annotated` 패턴, 중첩 의존성
- [ ] **4-2.** `yield` 의존성 (리소스 생성 및 안전한 정리)
- [ ] **4-3.** Router → Service → Repository 3계층 아키텍처
- [ ] **과제:** 태스크 API를 3계층 구조 + DI로 리팩토링

### Section 5. 비동기(`async/await`) & 외부 API 연동 (`05-async-and-httpx/` · `section/05-async-and-httpx`)
- [ ] **5-1.** `async def` vs `def` 동작 원리 & 이벤트 루프 블로킹 함정
- [ ] **5-2.** `httpx.AsyncClient`와 `lifespan` 커넥션 풀 공유
- [ ] **5-3.** `asyncio.gather` 병렬 호출, 타임아웃 & 에러 핸들링
- [ ] **과제:** 외부 공개 API 병렬 조회 집계 엔드포인트 구현

### Section 6. 데이터베이스 연동 — SQLAlchemy 2.0 Async + Alembic (`06-database/` · `section/06-database`)
- [ ] **6-1.** `AsyncEngine`, `async_sessionmaker`, 2.0 `Mapped` 모델 정의
- [ ] **6-2.** 비동기 CRUD, 트랜잭션 경계, N+1 방지(`selectinload`), 페이지네이션
- [ ] **6-3.** Alembic 초기 세팅 & 스키마 마이그레이션
- [ ] **과제:** 인메모리 저장소를 PostgreSQL(Docker) + SQLAlchemy Async로 전환

### Section 7. 인증/인가(JWT), 미들웨어 & 백그라운드 작업 (`07-auth-and-middleware/` · `section/07-auth-and-middleware`)
- [ ] **7-1.** 비밀번호 해싱 + Access/Refresh JWT 발급·검증
- [ ] **7-2.** `Depends` 기반 현재 유저 주입 & 권한(RBAC) 체크
- [ ] **7-3.** CORS, Request ID 로깅 미들웨어, `BackgroundTasks`
- [ ] **과제:** 회원가입/로그인 + 본인 리소스만 수정 가능한 보호 API 구현

### Section 8. 테스트(`pytest`) & Docker 운영 배포 (`08-testing-and-docker/` · `section/08-testing-and-docker`)
- [ ] **8-1.** `pytest` + `httpx.AsyncClient` 통합 테스트 & `dependency_overrides`
- [ ] **8-2.** 테스트 DB 트랜잭션 롤백 픽스처, 구조화 로깅
- [ ] **8-3.** 멀티 스테이지 `Dockerfile`, `uvicorn` 워커 & Docker Compose
- [ ] **과제:** 통합 테스트 스위트 + Docker Compose 실행 환경 완성

## 학습 진행 방식

1. 섹션별 브랜치(`section/01-basics` 등)를 생성해 강의별 실습 코드를 작성합니다.
2. `ruff check .` 및 `pytest`로 코드 품질과 테스트를 확인한 뒤 커밋·푸시합니다.
3. 코드리뷰 피드백을 반영하고 `main` 브랜치에 머지한 뒤 체크리스트를 업데이트합니다.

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
