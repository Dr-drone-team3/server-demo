## 계층과 파일

```
요청 → routers → services → dao → db → Oracle
```


|---|---|---|---|
| routers | `app/routers/member_router.py` | 주소·HTTP 방식 정하기, 받아서 service에 넘기고 `ApiResponse`로 돌려주기 | 업무 판단, SQL |
| services | `app/services/member_service.py` | 업무 규칙, 트랜잭션, DTO ↔ VO 변환, 업무 예외 던지기 | SQL, HTTP 상태 코드 |
| dao | `app/dao/member_dao.py` | SQL 실행 (바인드 변수) | 판단, commit·rollback |
| db | `app/db/database.py` | 연결 풀, `transaction()` (commit·rollback) | 업무 로직 |
| dto | `app/dto/member_dto.py`, `common_dto.py` | 화면과 주고받는 모양 (Pydantic) | |
| models | `app/models/member.py` | 테이블 한 행 모양 (`MemberVO`) | |
| utils | `security.py` `token_store.py` `deps.py` `exceptions.py` | 비밀번호 해시, 토큰 보관, 로그인 확인, 업무 예외 | |

`app/main.py`는 서버 시작점이에요. 연결 풀 열기·닫기, 예외 처리기, 라우터 등록

## API

| 방식 | 주소 | 기능 | 로그인 필요 |
|---|---|---|---|
| POST | `/api/members` | 회원가입 (201) | ✕ |
| POST | `/api/members/login` | 로그인 (토큰 받기) | ✕ |
| POST | `/api/members/logout` | 로그아웃 | ○ |
| GET | `/api/members/me` | 내 정보 조회 | ○ |
| PUT | `/api/members/me` | 내 정보 수정 (이름·계급·소속) | ○ |
| PUT | `/api/members/me/password` | 비밀번호 변경 | ○ |

응답은 모양 `{ success, data, message }`

## 추천 구현 순서

1. `utils/exceptions.py`, `dto/common_dto.py` (`ApiResponse.ok`)
2. `db/database.py`
3. `dao/member_dao.py`
4. `utils/security.py`, `utils/token_store.py`, `utils/deps.py`
5. `services/member_service.py`
6. `routers/member_router.py`
7. `main.py` (lifespan, 예외 처리기)

## 준비 (PowerShell, 이 폴더에서)

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # .env를 열어 DB_PASSWORD에 각자 scott 비밀번호 적기 (깃에 올리지 않기)
```

테이블은 SQL Developer에서 scott으로 `sql/create_member.sql`을 실행
(`python -m scripts.init_db`는 `db/database.py`를 다 만든 뒤에 사용 가능

## 다 만들었는지 확인하기

`tests/test_member.py`

```powershell
uvicorn app.main:app --reload   # http://127.0.0.1:8000/docs 에서 눌러 보기
pytest -v                       # 군번 "99-" 테스트 회원만 만들었다 지움
```

지금 상태에서도 서버는 켜지고 `/docs`에서 API 목록은 보이지만, 누르면 아직 오류
