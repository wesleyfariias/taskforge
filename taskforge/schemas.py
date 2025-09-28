from datetime import date
from pydantic import BaseModel, Field, field_validator, ConfigDict

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    due_date: date | None = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, v: str) -> str:
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("title cannot be blank or whitespace-only")
        if len(trimmed) < 3:
            raise ValueError("title must be at least 3 characters")
        if len(trimmed) > 120:
            raise ValueError("title must be at most 120 characters")
        return trimmed

    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, v: date | None) -> date | None:
        if v is None:
            return v
        today = date.today()
        if v < today:
            raise ValueError("due_date cannot be in the past")
        return v



class TaskOut(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    due_date: date | None

    model_config = ConfigDict(from_attributes=True)  


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_lenght=3, max_lenght=120)
    description: str | None = Field(default=None, max_lenght=2000)
    completed: bool | None = None
    due_date: date | None = None
    
    @field_validator("title")
    @classmethod
    def validate_title(cls, v: str) -> str:
        trimmed = v.strip()
        if not trimmed:
            raise ValueError("title cannot be blank or whitespace-only")
        if len(trimmed) < 3:
            raise ValueError("title must be at least 3 characters")
        if len(trimmed) > 120:
            raise ValueError("title must be at most 120 characters")
        return trimmed
    
    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, v: date | None) -> date | None:
        if v is None:
            return v
        from datetime import date as _date
        if v < _date.today():
            raise ValueError("due_date cannot be in the past")
        return v