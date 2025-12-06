from pydantic import BaseModel


class BaseDoc(BaseModel):
    message: str

class NotFoundError(BaseDoc):
    pass

class UnprocessableContentError(BaseDoc):
    pass

class ConflictError(BaseDoc):
    pass