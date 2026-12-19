"""
utils: 업무 예외
services는 HTTP를 모르므로 아래 예외만 던지고, main.py의 예외 처리기가 상태 코드로 바꿔 응답함
"""


class AppException(Exception):
    """모든 업무 예외의 부모. status_code와 message를 가짐"""

    status_code: int = 400

    def __init__(self, message: str):
        """TODO: message 저장 (부모 Exception에도 넘기기)"""
        raise NotImplementedError


class BadRequestError(AppException):
    """400: 요청 내용이 업무 규칙에 맞지 않음 (예: 지금 비밀번호 틀림)"""
    status_code = 400


class UnauthorizedError(AppException):
    """401: 로그인 안 됨 / 토큰 없음·만료 / 군번·비밀번호 틀림"""
    status_code = 401


class ForbiddenError(AppException):
    """403: 로그인은 됐지만 허용 안 됨 (예: 잠긴 계정)"""
    status_code = 403


class NotFoundError(AppException):
    """404: 대상이 없음"""
    status_code = 404


class ConflictError(AppException):
    """409: 이미 있음 (예: 같은 군번으로 가입)"""
    status_code = 409
