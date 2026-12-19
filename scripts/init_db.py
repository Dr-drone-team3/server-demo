
import sys
from pathlib import Path

from app.db.database import close_pool, transaction

# 이 파일 위치 기준으로 drone-demo/sql 폴더 찾기
SQL_DIR = Path(__file__).resolve().parent.parent / "sql"


def read_statements(file_name: str) -> list[str]:
    """
    .sql 파일을 읽어서 문장(;로 끝나는 단위) 목록으로 나눕니다.
    - "--" 로 시작하는 주석 줄은 뺍니다.
    - python-oracledb는 한 번에 한 문장만 실행할 수 있고, 끝의 ";"를 붙이면 오류가 나서 떼어 냅니다.
    """
    text = (SQL_DIR / file_name).read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if not line.strip().startswith("--")]
    statements = []
    for chunk in "\n".join(lines).split(";"):
        # 줄 끝 주석(컬럼 옆 "-- 설명")은 Oracle이 알아서 무시하므로 그대로 둬도 됨
        if chunk.strip():
            statements.append(chunk.strip())
    return statements


def run_file(file_name: str) -> None:
    """sql 파일 하나의 문장을 차례로 실행합니다."""
    statements = read_statements(file_name)
    # DDL(CREATE, DROP)은 실행 즉시 자동 commit 되므로 트랜잭션으로 묶어도 되돌릴 수는 없습니다.
    with transaction() as conn:
        with conn.cursor() as cur:
            for sql in statements:
                first_line = sql.splitlines()[0]
                print(f"  실행: {first_line[:70]}")
                cur.execute(sql)
    print(f"완료: {file_name}")


def main() -> None:
    # 윈도우 터미널에서 한글이 깨지지 않게 출력 인코딩을 UTF-8로
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        if "--drop" in sys.argv:
            run_file("drop_member.sql")
        run_file("create_member.sql")
    finally:
        close_pool()


if __name__ == "__main__":
    main()
