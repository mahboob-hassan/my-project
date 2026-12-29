from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    customer_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=1000)

    @field_validator("customer_id", "message")
    @classmethod
    def validate_not_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Field cannot be empty or whitespace.")
        return value.strip()
