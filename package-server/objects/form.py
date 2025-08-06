from typing import Any, List, Optional, Union

from pydantic import BaseModel
from typing_extensions import Literal

Text = str
Icon = str
ItemType = str
Sil = Any


class TextOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["text"]
    def_: str
    placeholder: Union[Text, str]
    limit: int
    shortcuts: List[str]

    class Config:
        fields = {"def_": "def"}


class TextAreaOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["textArea"]
    def_: str
    placeholder: Union[Text, str]
    limit: int
    shortcuts: List[str]

    class Config:
        fields = {"def_": "def"}


class SliderOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["slider"]
    def_: float
    min: float
    max: float
    step: float
    unit: Optional[Union[Text, str]]

    class Config:
        fields = {"def_": "def"}


class ToggleOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["toggle"]
    def_: bool

    class Config:
        fields = {"def_": "def"}


class SelectValue(BaseModel):
    name: str
    title: Union[Text, str]


class SelectOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["select"]
    def_: str
    values: List[SelectValue]

    class Config:
        fields = {"def_": "def"}


class MultiOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["multi"]
    def_: List[bool]
    values: List[SelectValue]

    class Config:
        fields = {"def_": "def"}


class ItemOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["Item"]
    itemType: ItemType
    def_: Optional[Sil]
    allowOthers: bool

    class Config:
        fields = {"def_": "def"}


class ItemsOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["Items"]
    itemType: ItemType
    def_: List[Sil]
    allowOthers: bool
    limit: int

    class Config:
        fields = {"def_": "def"}


class CollectionItemOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["collectionItem"]
    itemType: ItemType


class FileOption(BaseModel):
    query: str
    name: Union[Text, str]
    description: Optional[str]
    required: bool
    type: Literal["file"]
    def_: str

    class Config:
        fields = {"def_": "def"}


Option = Union[
    TextOption,
    TextAreaOption,
    SliderOption,
    ToggleOption,
    SelectOption,
    MultiOption,
    ItemOption,
    ItemsOption,
    CollectionItemOption,
    FileOption,
]


class Form(BaseModel):
    type: str
    title: Union[Text, str]
    icon: Optional[Union[Icon, str]]
    description: Optional[str]
    help: Optional[str]
    requireConfirmation: bool
    options: List[Option]
