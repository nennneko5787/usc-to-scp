from typing import TYPE_CHECKING, Any, List, Optional, Union

from pydantic import BaseModel
from typing_extensions import Literal

if TYPE_CHECKING:
    from .form import Form
    from .item import (
        BackgroundItem,
        EffectItem,
        EngineItem,
        LevelItem,
        ParticleItem,
        SkinItem,
    )

Text = str
Icon = str
PostItem = Any
PlaylistItem = Any
ReplayItem = Any
RoomItem = Any


class ItemSectionBase(BaseModel):
    title: Union[Text, str]


class ItemSectionPost(ItemSectionBase):
    itemType: Literal["post"]
    items: List[PostItem]


class ItemSectionPlaylist(ItemSectionBase):
    itemType: Literal["playlist"]
    items: List[PlaylistItem]


class ItemSectionLevel(ItemSectionBase):
    itemType: Literal["level"]
    items: List["LevelItem"]  # 文字列化


class ItemSectionSkin(ItemSectionBase):
    itemType: Literal["skin"]
    items: List["SkinItem"]  # 文字列化


class ItemSectionBackground(ItemSectionBase):
    itemType: Literal["background"]
    items: List["BackgroundItem"]  # 文字列化


class ItemSectionEffect(ItemSectionBase):
    itemType: Literal["effect"]
    items: List["EffectItem"]  # 文字列化


class ItemSectionParticle(ItemSectionBase):
    itemType: Literal["particle"]
    items: List["ParticleItem"]  # 文字列化


class ItemSectionEngine(ItemSectionBase):
    itemType: Literal["engine"]
    items: List["EngineItem"]  # 文字列化


class ItemSectionReplay(ItemSectionBase):
    itemType: Literal["replay"]
    items: List[ReplayItem]


class ItemSectionRoom(ItemSectionBase):
    itemType: Literal["room"]
    items: List[RoomItem]


ItemSection = Union[
    ItemSectionPost,
    ItemSectionPlaylist,
    ItemSectionLevel,
    ItemSectionSkin,
    ItemSectionBackground,
    ItemSectionEffect,
    ItemSectionParticle,
    ItemSectionEngine,
    ItemSectionReplay,
    ItemSectionRoom,
]
