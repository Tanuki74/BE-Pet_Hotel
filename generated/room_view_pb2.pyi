from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetRoomsRequest(_message.Message):
    __slots__ = ("pet_type", "min_price", "max_price", "sort_by")
    PET_TYPE_FIELD_NUMBER: _ClassVar[int]
    MIN_PRICE_FIELD_NUMBER: _ClassVar[int]
    MAX_PRICE_FIELD_NUMBER: _ClassVar[int]
    SORT_BY_FIELD_NUMBER: _ClassVar[int]
    pet_type: str
    min_price: float
    max_price: float
    sort_by: str
    def __init__(self, pet_type: _Optional[str] = ..., min_price: _Optional[float] = ..., max_price: _Optional[float] = ..., sort_by: _Optional[str] = ...) -> None: ...

class RoomIdRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class Room(_message.Message):
    __slots__ = ("id", "name", "description", "capacity", "price_per_day", "pet_type", "facilities", "photos", "is_available", "status", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CAPACITY_FIELD_NUMBER: _ClassVar[int]
    PRICE_PER_DAY_FIELD_NUMBER: _ClassVar[int]
    PET_TYPE_FIELD_NUMBER: _ClassVar[int]
    FACILITIES_FIELD_NUMBER: _ClassVar[int]
    PHOTOS_FIELD_NUMBER: _ClassVar[int]
    IS_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    description: str
    capacity: int
    price_per_day: float
    pet_type: str
    facilities: _containers.RepeatedScalarFieldContainer[str]
    photos: _containers.RepeatedScalarFieldContainer[str]
    is_available: bool
    status: str
    created_at: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., capacity: _Optional[int] = ..., price_per_day: _Optional[float] = ..., pet_type: _Optional[str] = ..., facilities: _Optional[_Iterable[str]] = ..., photos: _Optional[_Iterable[str]] = ..., is_available: bool = ..., status: _Optional[str] = ..., created_at: _Optional[str] = ...) -> None: ...

class RoomResponse(_message.Message):
    __slots__ = ("success", "message", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    data: Room
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., data: _Optional[_Union[Room, _Mapping]] = ...) -> None: ...

class RoomListResponse(_message.Message):
    __slots__ = ("success", "message", "count", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    count: int
    data: _containers.RepeatedCompositeFieldContainer[Room]
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[Room, _Mapping]]] = ...) -> None: ...
