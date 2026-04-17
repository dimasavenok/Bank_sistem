from datetime import datetime
from typing import Optional
from pydantic import Field, conint, constr
from app.db.base import BaseModel

class BaseSchema(BaseModel):
    id: conint(gt=0)
    created_at: datetime


class UserSchema(BaseSchema):
    username: constr(min_length=1, max_length=15)
    email: constr(min_length=1, max_length=30)
    password: constr(min_length=1, max_length=255)
    is_active: bool = True

class UserUpdate(BaseSchema):
    email: Optional[str]
    username: Optional[str]
    password: Optional[str]

class UserResponse(BaseSchema):
    id: int
    email: str
    username: str
    is_active: bool

class TransactionCreate(BaseSchema):
    user_id: int
    from_account_id: int
    to_account_id: int
    amount: int
    previous_hash: str
    current_hash: str



class AccountCreate(BaseModel):
    name: str
    is_active: bool = True
    currency: str


class AccountUpdate(BaseModel):
    name: str
    currency: str

