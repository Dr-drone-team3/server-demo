"""
dto: 회원 기능(회원가입·로그인·로그아웃·정보 수정)에서 화면과 주고받는 데이터 모양
- Request DTO: 화면 → 서버로 들어오는 값
- Response DTO: 서버 → 화면으로 나가는 값 (password_hash는 절대 넣지 않기)
TODO: 각 필드에 Field(...)로 검사 조건(필수, 글자 수, 패턴)과 설명·예시 붙이기
"""

from datetime import datetime

from pydantic import BaseModel

# 군번 형식: 숫자 2자리 - 숫자 5~8자리 (예: 22-12345678)
SERVICE_NO_PATTERN = r"^\d{2}-\d{5,8}$"


# ----------------------------------------------------------------- Request
class MemberCreateRequest(BaseModel):
    """회원가입 요청"""

    service_no: str   # 필수, SERVICE_NO_PATTERN
    password: str     # 8~64자
    name: str         # 1~20자
    rank: str         # 1~10자
    unit: str         # 1~50자


class MemberUpdateRequest(BaseModel):
    """내 정보 수정 요청 (군번·비밀번호는 여기서 바꾸지 않음)"""

    name: str         # 1~20자
    rank: str         # 1~10자
    unit: str         # 1~50자


class PasswordChangeRequest(BaseModel):
    """비밀번호 변경 요청"""

    current_password: str   # 지금 비밀번호
    new_password: str       # 새 비밀번호 8~64자


class LoginRequest(BaseModel):
    """로그인 요청"""

    service_no: str   # 필수, SERVICE_NO_PATTERN
    password: str     # 1자 이상


# ----------------------------------------------------------------- Response
class MemberResponse(BaseModel):
    """회원 정보 응답 (password_hash, fail_count 없음)"""

    member_id: int
    service_no: str
    name: str
    rank: str
    unit: str
    role: str
    status: str
    last_login_at: datetime | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class LoginResponse(BaseModel):
    """로그인 성공 응답. 화면은 access_token을 Authorization: Bearer <토큰> 헤더로 보냄"""

    access_token: str
    token_type: str = "bearer"
    member: MemberResponse
