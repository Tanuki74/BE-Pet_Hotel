from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EmptyRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AdditionalService(_message.Message):
    __slots__ = ("service_id", "service_name", "price")
    SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
    SERVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    service_id: str
    service_name: str
    price: float
    def __init__(self, service_id: _Optional[str] = ..., service_name: _Optional[str] = ..., price: _Optional[float] = ...) -> None: ...

class Booking(_message.Message):
    __slots__ = ("id", "customer_id", "customer_name", "customer_email", "pet_id", "pet_name", "pet_type", "room_id", "room_name", "check_in_date", "check_out_date", "total_days", "price_per_day", "additional_services", "total_price", "special_notes", "status", "rejection_reason", "approved_by", "approved_at", "payment_status", "created_at", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    PET_ID_FIELD_NUMBER: _ClassVar[int]
    PET_NAME_FIELD_NUMBER: _ClassVar[int]
    PET_TYPE_FIELD_NUMBER: _ClassVar[int]
    ROOM_ID_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    CHECK_IN_DATE_FIELD_NUMBER: _ClassVar[int]
    CHECK_OUT_DATE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DAYS_FIELD_NUMBER: _ClassVar[int]
    PRICE_PER_DAY_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_SERVICES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_NOTES_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REJECTION_REASON_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BY_FIELD_NUMBER: _ClassVar[int]
    APPROVED_AT_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    customer_id: str
    customer_name: str
    customer_email: str
    pet_id: str
    pet_name: str
    pet_type: str
    room_id: str
    room_name: str
    check_in_date: str
    check_out_date: str
    total_days: int
    price_per_day: float
    additional_services: _containers.RepeatedCompositeFieldContainer[AdditionalService]
    total_price: float
    special_notes: str
    status: str
    rejection_reason: str
    approved_by: str
    approved_at: str
    payment_status: str
    created_at: str
    updated_at: str
    def __init__(self, id: _Optional[str] = ..., customer_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., customer_email: _Optional[str] = ..., pet_id: _Optional[str] = ..., pet_name: _Optional[str] = ..., pet_type: _Optional[str] = ..., room_id: _Optional[str] = ..., room_name: _Optional[str] = ..., check_in_date: _Optional[str] = ..., check_out_date: _Optional[str] = ..., total_days: _Optional[int] = ..., price_per_day: _Optional[float] = ..., additional_services: _Optional[_Iterable[_Union[AdditionalService, _Mapping]]] = ..., total_price: _Optional[float] = ..., special_notes: _Optional[str] = ..., status: _Optional[str] = ..., rejection_reason: _Optional[str] = ..., approved_by: _Optional[str] = ..., approved_at: _Optional[str] = ..., payment_status: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ...) -> None: ...

class CreateBookingRequest(_message.Message):
    __slots__ = ("customer_id", "customer_name", "customer_email", "pet_id", "pet_name", "pet_type", "room_id", "room_name", "price_per_day", "check_in_date", "check_out_date", "additional_services", "special_notes")
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    PET_ID_FIELD_NUMBER: _ClassVar[int]
    PET_NAME_FIELD_NUMBER: _ClassVar[int]
    PET_TYPE_FIELD_NUMBER: _ClassVar[int]
    ROOM_ID_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    PRICE_PER_DAY_FIELD_NUMBER: _ClassVar[int]
    CHECK_IN_DATE_FIELD_NUMBER: _ClassVar[int]
    CHECK_OUT_DATE_FIELD_NUMBER: _ClassVar[int]
    ADDITIONAL_SERVICES_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_NOTES_FIELD_NUMBER: _ClassVar[int]
    customer_id: str
    customer_name: str
    customer_email: str
    pet_id: str
    pet_name: str
    pet_type: str
    room_id: str
    room_name: str
    price_per_day: float
    check_in_date: str
    check_out_date: str
    additional_services: _containers.RepeatedCompositeFieldContainer[AdditionalService]
    special_notes: str
    def __init__(self, customer_id: _Optional[str] = ..., customer_name: _Optional[str] = ..., customer_email: _Optional[str] = ..., pet_id: _Optional[str] = ..., pet_name: _Optional[str] = ..., pet_type: _Optional[str] = ..., room_id: _Optional[str] = ..., room_name: _Optional[str] = ..., price_per_day: _Optional[float] = ..., check_in_date: _Optional[str] = ..., check_out_date: _Optional[str] = ..., additional_services: _Optional[_Iterable[_Union[AdditionalService, _Mapping]]] = ..., special_notes: _Optional[str] = ...) -> None: ...

class GetMyBookingsRequest(_message.Message):
    __slots__ = ("customer_id",)
    CUSTOMER_ID_FIELD_NUMBER: _ClassVar[int]
    customer_id: str
    def __init__(self, customer_id: _Optional[str] = ...) -> None: ...

class GetAllBookingsRequest(_message.Message):
    __slots__ = ("status", "start_date", "end_date")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    status: str
    start_date: str
    end_date: str
    def __init__(self, status: _Optional[str] = ..., start_date: _Optional[str] = ..., end_date: _Optional[str] = ...) -> None: ...

class BookingIdRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ApproveBookingRequest(_message.Message):
    __slots__ = ("id", "admin_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    ADMIN_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    admin_id: str
    def __init__(self, id: _Optional[str] = ..., admin_id: _Optional[str] = ...) -> None: ...

class RejectBookingRequest(_message.Message):
    __slots__ = ("id", "admin_id", "rejection_reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    ADMIN_ID_FIELD_NUMBER: _ClassVar[int]
    REJECTION_REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    admin_id: str
    rejection_reason: str
    def __init__(self, id: _Optional[str] = ..., admin_id: _Optional[str] = ..., rejection_reason: _Optional[str] = ...) -> None: ...

class UpdateStatusRequest(_message.Message):
    __slots__ = ("id", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: str
    status: str
    def __init__(self, id: _Optional[str] = ..., status: _Optional[str] = ...) -> None: ...

class BookingResponse(_message.Message):
    __slots__ = ("success", "message", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    data: Booking
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., data: _Optional[_Union[Booking, _Mapping]] = ...) -> None: ...

class BookingListResponse(_message.Message):
    __slots__ = ("success", "message", "count", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    count: int
    data: _containers.RepeatedCompositeFieldContainer[Booking]
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., count: _Optional[int] = ..., data: _Optional[_Iterable[_Union[Booking, _Mapping]]] = ...) -> None: ...
