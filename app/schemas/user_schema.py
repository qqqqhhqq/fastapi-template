from pydantic import BaseModel
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime



class UserRequest(BaseModel):
    username: str
    email: str
    password: str
    phone: str


