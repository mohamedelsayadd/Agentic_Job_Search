from typing import Optional
from pydantic import BaseModel


class UserGeneralMessage(BaseModel):
    content: str


class UserQuery(BaseModel):
    content: str
