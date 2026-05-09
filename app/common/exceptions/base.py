from fastapi import HTTPException
from app.common.config import getConfig

class BaseException(HTTPException):
    def __init__(self, status_code, detail = None, headers = None):
        if detail and isinstance(detail, str):
            _config = getConfig()
            detail += f"\nPlease contant the developer at {_config.developer}"
        super().__init__(status_code, detail, headers)