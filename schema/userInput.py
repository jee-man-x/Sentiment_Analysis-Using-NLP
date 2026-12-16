from pydantic import BaseModel, Field
from typing import Annotated


class User_input(BaseModel):
    tweet:Annotated[str,Field(...,description="Enter you opinion about world")]