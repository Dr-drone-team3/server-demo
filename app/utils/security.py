"""
utils: 비밀번호 해시·확인 (표준 라이브러리 hashlib, hmac, secrets 사용)
저장 형식 예: "pbkdf2_sha256$반복횟수$salt$해시"
"""

ALGORITHM = "pbkdf2_sha256"


def hash_password(plain_password: str) -> str:
    """
    평문 비밀번호 → 저장용 해시 문자열
    TODO: 무작위 salt + hashlib.pbkdf2_hmac (반복 횟수는 config.PASSWORD_HASH_ITERATIONS)
    """
    raise NotImplementedError


def verify_password(plain_password: str, stored_hash: str) -> bool:
    """
    입력한 비밀번호가 저장된 해시와 맞는지 확인
    TODO: stored_hash에서 salt·반복 횟수를 꺼내 같은 방법으로 해시한 뒤 hmac.compare_digest로 비교
    """
    raise NotImplementedError
