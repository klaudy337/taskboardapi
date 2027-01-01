from fastapi import HTTPException

class NotFoundError(HTTPException):
    def __init__(self, status_code = 404, detail = f'Not Found', headers = None):
        super().__init__(status_code, detail, headers)

class UnAuth(HTTPException):
    def __init__(self, status_code = 401, detail = f'Not authorized', headers = None):
        super().__init__(status_code, detail, headers)