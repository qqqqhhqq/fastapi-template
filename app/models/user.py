import uuid
from datetime import datetime

from sqlmodel import SQLModel, Field
from typing import Optional


class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    username: str = Field(index=True)
    email: str
    password: str
    phone: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at:  datetime = Field(default_factory=datetime.now)