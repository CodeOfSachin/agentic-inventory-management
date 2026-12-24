from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):
    name: str = Field(min_length=2)
    email: EmailStr
    password: str = Field(min_length=8)
    role: str = Field(min_length=2)


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    