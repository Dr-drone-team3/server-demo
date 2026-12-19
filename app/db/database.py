"""
④ db 계층: Oracle 연결 풀과 트랜잭션
- 연결 풀을 만들고 닫습니다.
- transaction(): 연결을 빌려주고, 끝나면 commit / 오류면 rollback 합니다.
- 업무 로직은 넣지 않습니다.
"""

from collections.abc import Iterator
from contextlib import contextmanager

import oracledb

# 서버 전체가 같이 쓰는 연결 풀 (init_pool에서 만듦)
_pool: oracledb.ConnectionPool | None = None


def init_pool() -> None:
    """
    연결 풀 만들기 (서버가 켜질 때 main.py의 lifespan에서 한 번 호출)
    TODO:
      - config의 DB_USER / DB_PASSWORD / DB_DSN / DB_POOL_MIN / DB_POOL_MAX 사용
      - DB_PASSWORD가 비어 있으면 알기 쉬운 오류 내기
      - 이미 만들어져 있으면 다시 만들지 않기
    """
    raise NotImplementedError


def close_pool() -> None:
    """
    연결 풀 닫기 (서버가 꺼질 때 호출)
    TODO: 풀이 있으면 닫고 None으로 되돌리기
    """
    raise NotImplementedError


@contextmanager
def transaction() -> Iterator[oracledb.Connection]:
    """
    트랜잭션 하나 열기. services에서 with transaction() as conn: 으로 사용
    TODO:
      1) 풀에서 연결 빌리기 (풀이 없으면 init_pool)
      2) yield conn
      3) 문제없이 끝나면 commit
      4) 예외가 나면 rollback 하고 예외를 다시 던지기
      5) 마지막에 연결 반납
    """
    raise NotImplementedError
