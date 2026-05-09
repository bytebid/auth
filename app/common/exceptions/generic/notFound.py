from app.common.exceptions.base import BaseException

class NotFoundException(BaseException):
    def __init__(self, detail=None, headers=None):
        if not detail:
            detail = (
                "The requested resource either doesnt exist"\
                "Or you dont have the permission to access it"
            )
        super().__init__(403, detail, headers)