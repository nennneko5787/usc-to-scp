from .any import SRL
from .form import (
    CollectionItemOption,
    FileOption,
    Form,
    ItemOption,
    ItemsOption,
    MultiOption,
    Option,
    SelectOption,
    SliderOption,
    TextAreaOption,
    TextOption,
    ToggleOption,
)
from .info import Info, InfoButton
from .item import (
    BackgroundItem,
    EffectItem,
    EngineItem,
    ItemInfo,
    ItemList,
    LevelItem,
    ParticleItem,
    SkinItem,
    Tag,
    UseItem,
)
from .section import (
    ItemSection,
    ItemSectionBackground,
    ItemSectionEffect,
    ItemSectionEngine,
    ItemSectionLevel,
    ItemSectionParticle,
    ItemSectionPlaylist,
    ItemSectionPost,
    ItemSectionReplay,
    ItemSectionRoom,
    ItemSectionSkin,
)

for cls in [
    ItemSectionLevel,
    ItemSectionSkin,
    ItemSectionBackground,
    ItemSectionEffect,
    ItemSectionParticle,
    ItemSectionEngine,
    ItemInfo,
]:
    cls.model_rebuild()
