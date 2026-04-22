from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EmptyRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MonthlyReportRequest(_message.Message):
    __slots__ = ("month", "year")
    MONTH_FIELD_NUMBER: _ClassVar[int]
    YEAR_FIELD_NUMBER: _ClassVar[int]
    month: int
    year: int
    def __init__(self, month: _Optional[int] = ..., year: _Optional[int] = ...) -> None: ...

class MonthlySummary(_message.Message):
    __slots__ = ("period", "total_bookings", "pending_bookings", "approved_bookings", "rejected_bookings", "completed_bookings", "cancelled_bookings", "total_revenue", "potential_revenue")
    PERIOD_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    PENDING_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    REJECTED_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    CANCELLED_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_REVENUE_FIELD_NUMBER: _ClassVar[int]
    POTENTIAL_REVENUE_FIELD_NUMBER: _ClassVar[int]
    period: str
    total_bookings: int
    pending_bookings: int
    approved_bookings: int
    rejected_bookings: int
    completed_bookings: int
    cancelled_bookings: int
    total_revenue: float
    potential_revenue: float
    def __init__(self, period: _Optional[str] = ..., total_bookings: _Optional[int] = ..., pending_bookings: _Optional[int] = ..., approved_bookings: _Optional[int] = ..., rejected_bookings: _Optional[int] = ..., completed_bookings: _Optional[int] = ..., cancelled_bookings: _Optional[int] = ..., total_revenue: _Optional[float] = ..., potential_revenue: _Optional[float] = ...) -> None: ...

class MonthlyReportResponse(_message.Message):
    __slots__ = ("success", "message", "summary")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    summary: MonthlySummary
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., summary: _Optional[_Union[MonthlySummary, _Mapping]] = ...) -> None: ...

class DashboardData(_message.Message):
    __slots__ = ("total_bookings", "pending_approvals", "today_bookings", "monthly_bookings", "monthly_revenue")
    TOTAL_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    PENDING_APPROVALS_FIELD_NUMBER: _ClassVar[int]
    TODAY_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    MONTHLY_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    MONTHLY_REVENUE_FIELD_NUMBER: _ClassVar[int]
    total_bookings: int
    pending_approvals: int
    today_bookings: int
    monthly_bookings: int
    monthly_revenue: float
    def __init__(self, total_bookings: _Optional[int] = ..., pending_approvals: _Optional[int] = ..., today_bookings: _Optional[int] = ..., monthly_bookings: _Optional[int] = ..., monthly_revenue: _Optional[float] = ...) -> None: ...

class DashboardResponse(_message.Message):
    __slots__ = ("success", "message", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    data: DashboardData
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., data: _Optional[_Union[DashboardData, _Mapping]] = ...) -> None: ...

class RevenueTrendItem(_message.Message):
    __slots__ = ("period", "month", "year", "total_revenue", "total_bookings")
    PERIOD_FIELD_NUMBER: _ClassVar[int]
    MONTH_FIELD_NUMBER: _ClassVar[int]
    YEAR_FIELD_NUMBER: _ClassVar[int]
    TOTAL_REVENUE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    period: str
    month: int
    year: int
    total_revenue: float
    total_bookings: int
    def __init__(self, period: _Optional[str] = ..., month: _Optional[int] = ..., year: _Optional[int] = ..., total_revenue: _Optional[float] = ..., total_bookings: _Optional[int] = ...) -> None: ...

class RevenueTrendResponse(_message.Message):
    __slots__ = ("success", "message", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    data: _containers.RepeatedCompositeFieldContainer[RevenueTrendItem]
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., data: _Optional[_Iterable[_Union[RevenueTrendItem, _Mapping]]] = ...) -> None: ...

class TopRoomItem(_message.Message):
    __slots__ = ("room_id", "room_name", "total_bookings", "total_revenue")
    ROOM_ID_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    TOTAL_BOOKINGS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_REVENUE_FIELD_NUMBER: _ClassVar[int]
    room_id: str
    room_name: str
    total_bookings: int
    total_revenue: float
    def __init__(self, room_id: _Optional[str] = ..., room_name: _Optional[str] = ..., total_bookings: _Optional[int] = ..., total_revenue: _Optional[float] = ...) -> None: ...

class TopRoomsResponse(_message.Message):
    __slots__ = ("success", "message", "data")
    SUCCESS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    success: bool
    message: str
    data: _containers.RepeatedCompositeFieldContainer[TopRoomItem]
    def __init__(self, success: bool = ..., message: _Optional[str] = ..., data: _Optional[_Iterable[_Union[TopRoomItem, _Mapping]]] = ...) -> None: ...
