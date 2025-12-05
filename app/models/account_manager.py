"""Account Manager Domain Models"""
from typing import Optional
from pydantic import BaseModel, Field


class AccountManager(BaseModel):
    """Müşteri Sorumlusu (Account Manager) Modeli"""
    
    id: Optional[int] = None
    first_name: str = Field(..., min_length=2, max_length=50, description="Ad")
    last_name: str = Field(..., min_length=2, max_length=50, description="Soyad")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "first_name": "Ali",
                "last_name": "Yılmaz"
            }
        }
