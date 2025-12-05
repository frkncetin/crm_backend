"""Account Manager Schemas for API Request/Response"""
from pydantic import BaseModel


class AccountManagerResponse(BaseModel):
    """Account Manager Response Schema"""
    id: int
    first_name: str
    last_name: str
    full_name: str
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "first_name": "Ayşe",
                "last_name": "Kara",
                "full_name": "Ayşe Kara"
            }
        }
