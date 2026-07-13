from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field

T = TypeVar("T")


class ApiResponse(BaseModel, Generic[T]):
    status_code: int
    error: str | None
    message: str
    data: T


class StudentCreate(BaseModel):
    full_name: str = Field(min_length=3, max_length=100)
    email: str = Field(min_length=5, max_length=100)
    major: str = Field(min_length=2, max_length=100)
    gpa: float = Field(ge=0, le=4)


class StudentUpdate(BaseModel):
    full_name: str = Field(min_length=3, max_length=100)
    email: str = Field(min_length=5, max_length=100)
    major: str = Field(min_length=2, max_length=100)
    gpa: float = Field(ge=0, le=4)


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: str
    major: str
    gpa: float

    model_config = ConfigDict(
        from_attributes=True
    )
