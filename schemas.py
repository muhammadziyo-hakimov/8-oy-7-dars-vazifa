from pydantic import BaseModel

class PersonModel(BaseModel):
    id: int = None
    first_name: str
    last_name: str