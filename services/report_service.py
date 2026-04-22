"""
gRPC implementation untuk ReportService.
Fitur 6 Admin: Laporan Rekapan Pemesanan & Pendapatan Bulanan
"""
import grpc
from datetime import datetime, timedelta
from calendar import monthrange
from database.supabase_client import get_supabase

from generated import report_pb2, report_pb2_grpc


class ReportServicer(report_pb2_grpc.ReportServiceServicer):
    """Implementasi gRPC ReportService."""

    def __init__(self):
        self.db = get_supabase()

    def GetDashboardSummary(self, request, context):
        try:
            today = datetime.utcnow()
            start_of_month = datetime(today.year, today.month, 1).isoformat()
            start_of_day = datetime(today.year, today.month, today.day).isoformat()

            # Total bookings
            all_bookings = self.db.table("bookings").select("id", count="exact").execute()
            total = all_bookings.count or 0

            # Pending
            pending = (
                self.db.table("bookings")
                .select("id", count="exact")
                .eq("status", "pending")
                .execute()
            )

            # Today
            today_count = (
                self.db.table("bookings")
                .select("id", count="exact")
                .gte("created_at", start_of_day)
                .execute()
            )

            # Monthly
            monthly = (
                self.db.table("bookings")
                .select("*")
                .gte("created_at", start_of_month)
                .execute()
            )
            monthly_revenue = sum(
                float(b.get("total_price", 0))
                for b in monthly.data
                if b.get("payment_status") == "paid"
            )

            return report_pb2.DashboardResponse(
                success=True,
                message="OK",
                data=report_pb2.DashboardData(
                    total_bookings=total,
                    pending_approvals=pending.count or 0,
                    today_bookings=today_count.count or 0,
                    monthly_bookings=len(monthly.data),
                    monthly_revenue=monthly_revenue
                )
            )
        except Exception as e:
            return report_pb2.DashboardResponse(success=False, message=str(e))

    def GetMonthlyReport(self, request, context):
        try:
            month = request.month or datetime.utcnow().month
            year = request.year or datetime.utcnow().year

            start_date = datetime(year, month, 1).isoformat()
            last_day = monthrange(year, month)[1]
            end_date = datetime(year, month, last_day, 23, 59, 59).isoformat()

            result = (
                self.db.table("bookings")
                .select("*")
                .gte("created_at", start_date)
                .lte("created_at", end_date)
                .execute()
            )
            bookings = result.data

            summary = report_pb2.MonthlySummary(
                period=f"{month}/{year}",
                total_bookings=len(bookings),
                pending_bookings=sum(1 for b in bookings if b["status"] == "pending"),
                approved_bookings=sum(1 for b in bookings if b["status"] == "approved"),
                rejected_bookings=sum(1 for b in bookings if b["status"] == "rejected"),
                completed_bookings=sum(1 for b in bookings if b["status"] == "checked_out"),
                cancelled_bookings=sum(1 for b in bookings if b["status"] == "cancelled"),
                total_revenue=sum(
                    float(b.get("total_price", 0))
                    for b in bookings
                    if b.get("payment_status") == "paid"
                ),
                potential_revenue=sum(
                    float(b.get("total_price", 0))
                    for b in bookings
                    if b.get("status") in ["approved", "checked_in", "checked_out"]
                ),
            )

            return report_pb2.MonthlyReportResponse(
                success=True, message="OK", summary=summary
            )
        except Exception as e:
            return report_pb2.MonthlyReportResponse(success=False, message=str(e))

    def GetRevenueTrend(self, request, context):
        try:
            now = datetime.utcnow()
            start_date = datetime(now.year, now.month, 1) - timedelta(days=365)

            result = (
                self.db.table("bookings")
                .select("*")
                .eq("payment_status", "paid")
                .gte("created_at", start_date.isoformat())
                .execute()
            )

            # Group by month/year
            trend_map = {}
            for b in result.data:
                dt = datetime.fromisoformat(b["created_at"].replace("Z", "+00:00"))
                key = (dt.year, dt.month)
                if key not in trend_map:
                    trend_map[key] = {"revenue": 0, "count": 0}
                trend_map[key]["revenue"] += float(b.get("total_price", 0))
                trend_map[key]["count"] += 1

            trend_items = [
                report_pb2.RevenueTrendItem(
                    period=f"{m}/{y}",
                    month=m,
                    year=y,
                    total_revenue=data["revenue"],
                    total_bookings=data["count"]
                )
                for (y, m), data in sorted(trend_map.items())
            ]

            return report_pb2.RevenueTrendResponse(
                success=True, message="OK", data=trend_items
            )
        except Exception as e:
            return report_pb2.RevenueTrendResponse(success=False, message=str(e))

    def GetTopRooms(self, request, context):
        try:
            result = (
                self.db.table("bookings")
                .select("*")
                .in_("status", ["approved", "checked_in", "checked_out"])
                .execute()
            )

            # Group by room
            room_map = {}
            for b in result.data:
                rid = str(b.get("room_id", ""))
                if rid not in room_map:
                    room_map[rid] = {
                        "room_name": b.get("room_name", ""),
                        "count": 0,
                        "revenue": 0
                    }
                room_map[rid]["count"] += 1
                room_map[rid]["revenue"] += float(b.get("total_price", 0))

            sorted_rooms = sorted(
                room_map.items(),
                key=lambda x: x[1]["count"],
                reverse=True
            )[:10]

            items = [
                report_pb2.TopRoomItem(
                    room_id=rid,
                    room_name=data["room_name"],
                    total_bookings=data["count"],
                    total_revenue=data["revenue"]
                )
                for rid, data in sorted_rooms
            ]

            return report_pb2.TopRoomsResponse(success=True, message="OK", data=items)
        except Exception as e:
            return report_pb2.TopRoomsResponse(success=False, message=str(e))
