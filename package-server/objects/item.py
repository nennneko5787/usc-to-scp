from typing import Generic, List, Optional, TypeVar

from pydantic import BaseModel

from .any import SRL
from .form import Form
from .section import ItemSection

T = TypeVar("T")


class Tag(BaseModel):
    title: str
    icon: Optional[str]


class SkinItem(BaseModel):
    name: str
    source: Optional[str]
    version: int = 4
    title: str
    subtitle: str
    author: str
    tags: List[Tag]
    thumbnail: SRL
    data: SRL
    texture: SRL


class BackgroundItem(BaseModel):
    name: str
    source: Optional[str]
    version: int = 2
    title: str
    subtitle: str
    author: str
    tags: List[Tag]
    thumbnail: SRL
    data: SRL
    configuration: SRL


class EffectItem(BaseModel):
    name: str
    source: Optional[str]
    version: int = 5
    title: str
    subtitle: str
    author: str
    tags: List[Tag]
    thumbnail: SRL
    data: SRL
    audio: SRL


class ParticleItem(BaseModel):
    name: str
    source: Optional[str]
    version: int = 3
    title: str
    subtitle: str
    author: str
    tags: List[Tag]
    thumbnail: SRL
    data: SRL
    texture: SRL


class EngineItem(BaseModel):
    name: str
    source: Optional[str]
    version: int = 13
    title: str
    subtitle: str
    author: str
    tags: List[Tag]
    skin: SkinItem
    background: BackgroundItem
    effect: EffectItem
    particle: ParticleItem
    thumbnail: SRL
    playData: SRL
    watchData: SRL
    previewData: SRL
    tutorialData: SRL
    rom: Optional[SRL]
    configuration: SRL


class UseItem(BaseModel, Generic[T]):
    useDefault: bool
    item: Optional[T]


class LevelItem(BaseModel):
    name: str
    source: Optional[str]
    version: int = 1
    rating: int
    title: str
    artists: str
    author: str
    tags: List[Tag]
    engine: EngineItem
    useSkin: UseItem
    useBackground: UseItem
    useEffect: UseItem
    useParticle: UseItem
    cover: SRL
    bgm: SRL
    preview: Optional[SRL]
    data: SRL


class ItemList(BaseModel, Generic[T]):
    pageCount: int
    items: List[T]


class ItemInfo(BaseModel):
    sections: List[ItemSection]
