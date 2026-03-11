import re
from enum import Enum
from pydantic import BaseModel, EmailStr, Field, field_validator, ConfigDict
from pydantic_core.core_schema import ValidationInfo
from datetime import datetime, date


def to_camel(s: str) -> str:
    parts = s.split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


class User(BaseModel):

    id: int = Field(..., title="User ID", description="Unique user identifier")
    name: str = Field(..., title="Name", description="User full name")
    username: str | None = Field(default=None)
    age: int = Field(..., gt=0)
    is_supervisor: bool = False
    email: EmailStr
    phone_number: str

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        use_enum_values=True
    )

    @field_validator('name')
    @classmethod
    def name_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('name cannot be empty')
        return v



    @field_validator("username", mode="before")
    @classmethod
    def gen_username(cls, v, info: ValidationInfo):
        if v is not None:
            return v
        name = info.data.get("name")
        if isinstance(name, str) and name.strip():
            return name.strip().lower().replace(" ", "_")
        return "user"



    @field_validator('phone_number')
    @classmethod
    def validate_phone(cls, v: str) -> str:
        pattern = r'^\+7 \(\d{3}\) \d{3}-\d{2}-\d{2}$'
        if not re.match(pattern, v):
            raise ValueError('Номер телефона должен быть в формате +7 (000) 000-00-00')
        return v


class DealType(str, Enum):
    purchase = 'покупка'
    sale = 'продажа'


class Deal(BaseModel):
    id: int
    title: str = Field(..., min_length=1)
    comment: str | None = None
    created_at: datetime
    persons_in_charge: list[User] = Field(default_factory=list)
    deal_type: DealType

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        use_enum_values=True
    )

    @field_validator("created_at")
    @classmethod
    def created_not_in_past(cls, v: datetime) -> datetime:
        if v.date() < date.today():
            raise ValueError("created_at cannot be earlier than today")
        return v


