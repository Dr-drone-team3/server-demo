"""
③ dao 계층: DRONE_MEMBER 테이블 SQL 실행
- SQL만 실행합니다. 판단(업무 규칙), commit·rollback은 하지 않습니다.
- 연결(conn)은 services가 transaction()으로 열어서 넘겨줍니다.
- 값은 꼭 바인드 변수(:member_id 등)로 넘기기 (문자열을 이어 붙이지 않기)
"""

import oracledb

from app.models.member import MemberVO


def _fetch_one_vo(cur: oracledb.Cursor) -> MemberVO | None:
    """
    (도우미) 조회 결과 한 행을 MemberVO로 바꾸기. 결과가 없으면 None
    TODO: cur.description의 컬럼 이름을 소문자로 바꿔 MemberVO(**dict) 만들기
    """
    raise NotImplementedError


def find_by_id(conn: oracledb.Connection, member_id: int) -> MemberVO | None:
    """회원 번호로 한 명 조회. 없으면 None"""
    raise NotImplementedError


def find_by_service_no(conn: oracledb.Connection, service_no: str) -> MemberVO | None:
    """군번으로 한 명 조회. 없으면 None (회원가입 중복 확인, 로그인에 사용)"""
    raise NotImplementedError


def insert(conn: oracledb.Connection, vo: MemberVO) -> int:
    """
    회원 한 명 저장. 새로 만들어진 MEMBER_ID를 돌려줌
    TODO: MEMBER_ID는 DRONE_MEMBER_SEQ.NEXTVAL, RETURNING MEMBER_ID INTO 로 받기
    """
    raise NotImplementedError


def update_info(conn: oracledb.Connection, member_id: int, name: str, rank: str, unit: str) -> int:
    """이름·계급·소속 수정 (UPDATED_AT도 갱신). 바뀐 행 수를 돌려줌 (0이면 없는 회원)"""
    raise NotImplementedError


def update_password(conn: oracledb.Connection, member_id: int, password_hash: str) -> int:
    """비밀번호 해시 수정 (UPDATED_AT도 갱신). 바뀐 행 수를 돌려줌"""
    raise NotImplementedError


def update_login_state(
    conn: oracledb.Connection,
    member_id: int,
    fail_count: int,
    status: str,
    record_login_time: bool = False,
) -> int:
    """
    로그인 결과 저장: FAIL_COUNT, STATUS 수정. 바뀐 행 수를 돌려줌
    record_login_time=True(로그인 성공)이면 LAST_LOGIN_AT = SYSTIMESTAMP 도 기록
    """
    raise NotImplementedError
