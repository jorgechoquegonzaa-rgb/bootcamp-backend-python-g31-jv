from pydantic import BaseModel

class CategorySchema(baseModel):
    name_str = Field(min_length=3)