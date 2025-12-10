from pydantic import BaseModel

class DataCreateSchema(BaseModel):
    data:str
    number:int


class ToDoSchema(BaseModel):
    user_id:int
    contents:str