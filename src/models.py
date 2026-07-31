from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


def _validate_date(value: str) -> str:
    try:
        datetime.strptime(value, "%d-%m-%Y")
    except ValueError:
        raise ValueError("date must be a valid calendar date in DD-MM-YYYY format")
    return value


def normalize_category(value: str) -> str:
    return value.upper()


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
    date: str

    @field_validator("title", "category")
    @classmethod
    def not_blank(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("must not be blank")
        return stripped

    @field_validator("category")
    @classmethod
    def _normalize_category(cls, value: str) -> str:
        return normalize_category(value)

    @field_validator("date")
    @classmethod
    def valid_date(cls, value: str) -> str:
        return _validate_date(value)


class Expense(ExpenseCreate):
    id: str = Field(default_factory=lambda: str(uuid4()))


class TotalResponse(BaseModel):
    total: float
    category: str | None = None
