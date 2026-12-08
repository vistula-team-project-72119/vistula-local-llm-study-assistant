"""Domain errors mapped to clear HTTP responses by the API layer."""


class RuntimeUnavailable(Exception):
    pass


class RuntimeTimedOut(Exception):
    pass


class InvalidModelResponse(Exception):
    pass
