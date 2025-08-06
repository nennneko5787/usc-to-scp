from typing import Optional

from pydantic import BaseModel


class SRL(BaseModel):
    hash: Optional[str]
    url: Optional[str]
