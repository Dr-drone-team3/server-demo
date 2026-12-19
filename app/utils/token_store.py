"""
utils: 로그인 토큰 보관소 (서버 메모리 dict. 서버를 껐다 켜면 사라짐)
"""

from dataclasses import dataclass
from datetime import datetime
from threading import Lock


@dataclass
class TokenInfo:
    member_id: int        # 토큰 주인 (회원 번호)
    expires_at: datetime  # 만료 시각


# key = 토큰 문자열, value = TokenInfo
_tokens: dict[str, TokenInfo] = {}
_lock = Lock()  # 여러 요청이 동시에 _tokens를 고치지 못하게


def create_token(member_id: int) -> str:
    """
    새 토큰을 만들어 보관하고 토큰 문자열을 돌려줌 (로그인 성공 시)
    TODO: secrets.token_urlsafe, 만료 시각 = 지금 + config.TOKEN_EXPIRE_MINUTES
    """
    raise NotImplementedError


def get_member_id(token: str) -> int | None:
    """토큰으로 회원 번호 찾기. 없거나 만료됐으면 None (만료된 토큰은 지우기)"""
    raise NotImplementedError


def delete_token(token: str) -> None:
    """토큰 하나 지우기 (로그아웃)"""
    raise NotImplementedError


def delete_tokens_of_member(member_id: int) -> None:
    """이 회원의 토큰 모두 지우기 (비밀번호 변경 후)"""
    raise NotImplementedError


def clear_all_tokens() -> None:
    """모든 토큰 지우기 (테스트용)"""
    raise NotImplementedError
