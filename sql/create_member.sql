
CREATE TABLE IF NOT EXISTS DRONE_MEMBER (
    MEMBER_ID      NUMBER         CONSTRAINT PK_DRONE_MEMBER PRIMARY KEY,           -- 회원 번호 (DRONE_MEMBER_SEQ로 자동 증가)
    SERVICE_NO     VARCHAR2(20)   NOT NULL CONSTRAINT UQ_DRONE_MEMBER_SERVICE_NO UNIQUE, -- 군번 = 로그인 아이디 (중복 불가)
    PASSWORD_HASH  VARCHAR2(200)  NOT NULL,                                   -- 암호화한 비밀번호
    NAME           VARCHAR2(60)   NOT NULL,                                   -- 이름 (한글 1자 = 3바이트라서 넉넉히)
    RANK           VARCHAR2(30)   NOT NULL,                                   -- 계급
    UNIT           VARCHAR2(150)  NOT NULL,                                   -- 소속 부대
    ROLE           VARCHAR2(20)   DEFAULT 'USER'   NOT NULL,                  -- 권한: USER / ADMIN
    STATUS         VARCHAR2(20)   DEFAULT 'ACTIVE' NOT NULL,                  -- 상태: ACTIVE / LOCKED
    FAIL_COUNT     NUMBER(2)      DEFAULT 0        NOT NULL,                  -- 비밀번호 연속 오류 횟수
    LAST_LOGIN_AT  TIMESTAMP,                                                 -- 마지막 로그인 시각
    CREATED_AT     TIMESTAMP      DEFAULT SYSTIMESTAMP NOT NULL,              -- 가입 시각
    UPDATED_AT     TIMESTAMP,                                                 -- 마지막 수정 시각
    -- CHECK 제약: 정해진 값만 들어가게 DB가 한 번 더 막아 줌
    CONSTRAINT CK_DRONE_MEMBER_ROLE   CHECK (ROLE   IN ('USER', 'ADMIN')),
    CONSTRAINT CK_DRONE_MEMBER_STATUS CHECK (STATUS IN ('ACTIVE', 'LOCKED'))
);
-- IF NOT EXISTS: 이미 있으면 건너뜀
--               → 여러 번 실행해도 오류가 나지 않고, 들어 있는 데이터도 지워지지 않음
CREATE SEQUENCE IF NOT EXISTS DRONE_MEMBER_SEQ START WITH 1 INCREMENT BY 1 NOCACHE;

-- 테이블과 컬럼에 설명 달기 (SQL Developer에서 테이블을 열면 보임)
COMMENT ON TABLE  DRONE_MEMBER               IS '회원';
COMMENT ON COLUMN DRONE_MEMBER.MEMBER_ID     IS '회원 번호 (PK, DRONE_MEMBER_SEQ)';
COMMENT ON COLUMN DRONE_MEMBER.SERVICE_NO    IS '군번 (로그인 아이디)';
COMMENT ON COLUMN DRONE_MEMBER.PASSWORD_HASH IS '비밀번호 해시 (pbkdf2_sha256)';
COMMENT ON COLUMN DRONE_MEMBER.NAME          IS '이름';
COMMENT ON COLUMN DRONE_MEMBER.RANK          IS '계급';
COMMENT ON COLUMN DRONE_MEMBER.UNIT          IS '소속 부대';
COMMENT ON COLUMN DRONE_MEMBER.ROLE          IS '권한 (USER, ADMIN)';
COMMENT ON COLUMN DRONE_MEMBER.STATUS        IS '상태 (ACTIVE, LOCKED)';
COMMENT ON COLUMN DRONE_MEMBER.FAIL_COUNT    IS '비밀번호 연속 오류 횟수';
COMMENT ON COLUMN DRONE_MEMBER.LAST_LOGIN_AT IS '마지막 로그인 시각';
COMMENT ON COLUMN DRONE_MEMBER.CREATED_AT    IS '가입 시각';
COMMENT ON COLUMN DRONE_MEMBER.UPDATED_AT    IS '마지막 수정 시각';
