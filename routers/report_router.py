"""
FastAPI Router untuk Report endpoints.
Gateway REST -> panggil gRPC ReportService.
Fitur 6 Admin: Laporan Rekapan Pemesanan & Pendapatan
"""
import os
import grpc
from fastapi import APIRouter, HTTPException, Depends, Header, Query
from typing import Optional

from generated import report_pb2, report_pb2_grpc
from app.jwt_helper import verify_token, is_admin

router = APIRouter(prefix="/api/reports", tags=["Report"])

GRPC_REPORT_HOST = os.getenv("GRPC_REPORT_HOST", "localhost:50056")


def get_current_user(authorization: str = Header(None)) -> dict:
    if not authorization:
        raise HTTPException(401, "Tidak ada token")
    try:
        return verify_token(authorization)
    except Exception as e:
        raise HTTPException(401, f"Token tidak valid: {e}")


def require_admin(user: dict = Depends(get_current_user)) -> dict:
    if not is_admin(user):
        raise HTTPException(403, "Akses khusus admin")
    return user


def get_grpc_stub():
    channel = grpc.insecure_channel(GRPC_REPORT_HOST)
    return report_pb2_grpc.ReportServiceStub(channel)


@router.get("/dashboard")
def get_dashboard(admin: dict = Depends(require_admin)):
    stub = get_grpc_stub()
    resp = stub.GetDashboardSummary(report_pb2.EmptyRequest())
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "data": {
            "total_bookings": resp.data.total_bookings,
            "pending_approvals": resp.data.pending_approvals,
            "today_bookings": resp.data.today_bookings,
            "monthly_bookings": resp.data.monthly_bookings,
            "monthly_revenue": resp.data.monthly_revenue,
        }
    }


@router.get("/monthly")
def get_monthly_report(
    month: int = Query(..., ge=1, le=12),
    year: int = Query(..., ge=2020, le=2100),
    admin: dict = Depends(require_admin)
):
    stub = get_grpc_stub()
    req = report_pb2.MonthlyReportRequest(month=month, year=year)
    resp = stub.GetMonthlyReport(req)
    if not resp.success:
        raise HTTPException(500, resp.message)
    s = resp.summary
    return {
        "success": True,
        "data": {
            "period": s.period,
            "total_bookings": s.total_bookings,
            "pending_bookings": s.pending_bookings,
            "approved_bookings": s.approved_bookings,
            "rejected_bookings": s.rejected_bookings,
            "completed_bookings": s.completed_bookings,
            "cancelled_bookings": s.cancelled_bookings,
            "total_revenue": s.total_revenue,
            "potential_revenue": s.potential_revenue,
        }
    }


@router.get("/revenue-trend")
def get_revenue_trend(admin: dict = Depends(require_admin)):
    stub = get_grpc_stub()
    resp = stub.GetRevenueTrend(report_pb2.EmptyRequest())
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "data": [
            {
                "period": item.period,
                "month": item.month,
                "year": item.year,
                "total_revenue": item.total_revenue,
                "total_bookings": item.total_bookings,
            }
            for item in resp.data
        ]
    }


@router.get("/top-rooms")
def get_top_rooms(admin: dict = Depends(require_admin)):
    stub = get_grpc_stub()
    resp = stub.GetTopRooms(report_pb2.EmptyRequest())
    if not resp.success:
        raise HTTPException(500, resp.message)
    return {
        "success": True,
        "data": [
            {
                "room_id": item.room_id,
                "room_name": item.room_name,
                "total_bookings": item.total_bookings,
                "total_revenue": item.total_revenue,
            }
            for item in resp.data
        ]
    }
