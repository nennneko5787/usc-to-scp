from typing import Dict, List, Literal, Optional

from pydantic import BaseModel

from .any import SRL


class InfoButton(BaseModel):
    type: Literal[
        "authentication",
        "multiplayer",
        "post",
        "playlist",
        "level",
        "replay",
        "skin",
        "background",
        "effect",
        "particle",
        "engine",
        "configuration",
    ]


class Info(BaseModel):
    title: str
    description: Optional[str]
    buttons: List[InfoButton]
    configuration: Dict[str, List[Dict[str, str]]]
    banner: Optional[SRL]
