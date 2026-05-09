from app.common.exceptions.base import BaseException

class InvalidSetter(BaseException):
    def __init__(self, headers=None):
        detail = (
            "Tried to set invalid redis client with the wrong type"
        )
        super().__init__(502, detail, headers)


class ExhaustionException(BaseException):
    def __init__(self, headers=None):
        detail = (
            "Could not establish connection to redis, "\
            "Please retry in a bit."
        )
        super().__init__(502, detail, headers)

