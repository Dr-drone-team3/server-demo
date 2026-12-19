"""
서버 시작점
실행: uvicorn app.main:app --reload  →  http://127.0.0.1:8000/docs (Swagger)

이 파일이 할 일
0. 서버가 켜질 때 연결 풀 만들기, 꺼질 때 닫기 (lifespan)
1. FastAPI 객체 만들기
2. 예외 처리기: 어디서 오류가 나도 응답을 { success: false, data: null, message } 모양으로 맞추기
3. 라우터 등록
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import RedirectResponse

from app.routers import member_router
from app.utils.exceptions import AppException


@asynccontextmanager
async def lifespan(app: FastAPI):
    # TODO: yield 위에서 init_pool() 호출 (서버 켜질 때)
    yield
    # TODO: yield 아래에서 close_pool() 호출 (서버 꺼질 때)


app = FastAPI(
    title="drone-demo",
    description="계층 구조 연습용 회원 기능 (Oracle scott 계정의 DRONE_MEMBER 테이블)",
    version="0.2.0",
    lifespan=lifespan,
)


@app.exception_handler(AppException)
def handle_app_exception(request: Request, exc: AppException):
    """TODO: JSONResponse(status_code=exc.status_code, content={success: False, data: None, message: exc.message})"""
    raise NotImplementedError


@app.exception_handler(RequestValidationError)
def handle_validation_error(request: Request, exc: RequestValidationError):
    """
    TODO: 422 + "입력값을 확인: 필드이름들"
    ※ 사용자가 입력한 값(비밀번호 등)은 응답에 다시 담지 않기
    """
    raise NotImplementedError


app.include_router(member_router.router)


@app.get("/", include_in_schema=False)
def root():
    """http://127.0.0.1:8000 으로 들어오면 /docs로 보내기"""
    return RedirectResponse(url="/docs")
