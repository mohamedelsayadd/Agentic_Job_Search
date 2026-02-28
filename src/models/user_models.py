from pydantic import BaseModel, Field

class UserGeneralMessage(BaseModel):
    content: str = Field(
        ...,
        description="The content of the user's message."
    )

class UserSearchRequest(BaseModel):
    content: str = Field(
        ...,
        description="The user's natural language job search query."
    )