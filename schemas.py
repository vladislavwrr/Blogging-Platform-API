from datetime import datetime
from pydantic import BaseModel, Field

class PostBase(BaseModel):
    title: str 
    content: str 
    category: str   
    tags: list[str] = []

class PostCreate(PostBase):
    pass

class PostUpdate(PostBase):
    pass

class PostResponse(PostBase):
    id: int 
    created_at: datetime = Field(serialization_alias="createdAt")
    updated_at: datetime = Field(serialization_alias="updatedAt")   

    model_config = {"from_attributes": True}

