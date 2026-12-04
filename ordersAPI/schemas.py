from pydantic import BaseModelfrom 
from typing import Optional


class UserSchema(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool]
    admin: Optional[bool]

    #conectar o schema ao SQL
    class config:
        from_attributes
