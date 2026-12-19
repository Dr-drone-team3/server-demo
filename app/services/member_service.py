"""
② services 계층: 회원 업무 규칙
- 업무 규칙 판단, 트랜잭션 열기(with transaction() as conn), DTO ↔ VO 변환
- HTTP 상태 코드는 모름. 실패하면 utils/exceptions.py의 업무 예외를 던짐
"""

from app.dto.member_dto import (
    LoginRequest,
    LoginResponse,
    MemberCreateRequest,
    MemberResponse,
    MemberUpdateRequest,
    PasswordChangeRequest,
)
from app.models.member import MemberVO

# 군번이 없을 때와 비밀번호가 틀렸을 때 똑같이 보여 줄 문장
LOGIN_FAIL_MESSAGE = "군번 또는 비밀번호가 틀렸습니다."


def to_response(vo: MemberVO) -> MemberResponse:
    """MemberVO → MemberResponse 변환 (password_hash는 빼기)"""
    raise NotImplementedError


def signup(req: MemberCreateRequest) -> MemberResponse:
    """
    회원가입
    TODO:
      - 같은 군번이 있으면 ConflictError(409)
      - 비밀번호는 hash_password로 해시해서 저장 (평문 저장 금지)
      - role="USER", status="ACTIVE"로 저장 후, 저장된 값을 다시 읽어 돌려주기
    """
    raise NotImplementedError


def login(req: LoginRequest) -> LoginResponse:
    """
    로그인. 성공하면 토큰 + 회원 정보를 돌려줌
    TODO:
      - 없는 군번 → UnauthorizedError(LOGIN_FAIL_MESSAGE)
      - 잠긴 계정(LOCKED) → ForbiddenError (비밀번호가 맞아도)
      - 비밀번호 틀림 → fail_count + 1, LOGIN_FAIL_LIMIT에 닿으면 LOCKED
          · 401 메시지에 "남은 기회 N번", 잠기면 403
          · ★ 틀린 횟수는 commit 된 뒤에 예외를 던져야 함 (트랜잭션 안에서 던지면 rollback 돼서 저장 안 됨)
      - 성공 → fail_count 0, 마지막 로그인 시각 기록, token_store.create_token으로 토큰 발급
    """
    raise NotImplementedError


def logout(token: str) -> None:
    """로그아웃: token_store에서 이 토큰 지우기 (DB 작업 없음)"""
    raise NotImplementedError


def get_member(member_id: int) -> MemberResponse:
    """회원 한 명 조회. 없으면 NotFoundError(404)"""
    raise NotImplementedError


def update_my_info(member_id: int, req: MemberUpdateRequest) -> MemberResponse:
    """
    내 이름·계급·소속 수정 후 바뀐 정보를 돌려줌
    member_id는 화면이 보낸 값이 아니라 토큰에서 꺼낸 값 (router가 넘겨줌)
    바뀐 행이 0이면 NotFoundError
    """
    raise NotImplementedError


def change_password(member_id: int, req: PasswordChangeRequest) -> None:
    """
    비밀번호 변경
    TODO:
      - 지금 비밀번호가 틀리면 BadRequestError(400)
      - 새 비밀번호가 지금 것과 같으면 BadRequestError(400)
      - 저장(commit)이 끝난 뒤 token_store.delete_tokens_of_member로 이 회원의 토큰 모두 지우기
    """
    raise NotImplementedError
