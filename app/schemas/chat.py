# from pydantic import BaseModel, Field, field_validator

# @field_validator("message")
# @classmethod
# class ChatRequest(BaseModel):
#     customer_id: str
#     message: str = Field(
#         min_length=1,
#         max_length=1000
#     )

from pydantic import BaseModel, Field, field_validator

class ChatRequest(BaseModel):
    customer_id: str
    message: str = Field(min_length=1, max_length=1000)
    status: str

    @field_validator("customer_id")
    @classmethod
    def validate_customer_id(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("customer_id cannot be empty or only spaces")
        return value

    @field_validator("message")
    @classmethod
    def validate_message(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("message cannot contain only spaces")
        return value