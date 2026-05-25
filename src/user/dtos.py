from pydantic import BaseModel

class UserSchema(BaseModel):
    name: str
    username: str
    email: str
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class UserResponseSchema(BaseModel):
    id: int
    name: str
    username: str
    email: str

    class Config:
        from_attributes = True

class TokenSchema(BaseModel):
    token: str