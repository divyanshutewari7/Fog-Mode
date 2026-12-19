from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional


class TripCreate(BaseModel):
    first_train: str = Field(..., min_length=1)
    second_train: str = Field(..., min_length=1)

    interchange_station: str = Field(..., min_length=2)
    transfer_minutes: int = Field(..., ge=1, le=1440)

    email: Optional[str] = None

    @field_validator("first_train", "second_train")
    @classmethod
    def validate_train_number(cls, value):
        value = value.strip()

        if not value.isdigit():
            raise ValueError("Train number must contain digits only")

        if len(value) < 4 or len(value) > 6:
            raise ValueError("Enter a valid train number")

        return value

    @field_validator("interchange_station")
    @classmethod
    def validate_station(cls, value):
        return value.strip().title()

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if value:
            value = value.strip().lower()
            if "@" not in value or "." not in value.split("@")[-1]:
                raise ValueError("Enter a valid email address")
        return value