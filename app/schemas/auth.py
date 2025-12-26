from pydantic import BaseModel, EmailStr

class MFASetup(BaseModel):
    secret: str
    uri: str

class MFAVerify(BaseModel):
    code: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str
