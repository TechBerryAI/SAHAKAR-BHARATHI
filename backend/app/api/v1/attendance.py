from fastapi import APIRouter, Depends, Query, Request

from app.core.config import Settings, get_settings
from app.core.deps import get_attendance_service, get_current_user, get_limiter
from app.core.rate_limit import RateLimiter
from app.models.user import User
from app.schemas.attendance import AttendanceList, AttendanceRecord, CheckInCreate
from app.services.attendance import AttendanceService

router = APIRouter(prefix="/attendance", tags=["attendance"])


@router.post("", response_model=AttendanceRecord)
def check_in(
    payload: CheckInCreate,
    request: Request,
    user: User = Depends(get_current_user),
    service: AttendanceService = Depends(get_attendance_service),
    limiter: RateLimiter = Depends(get_limiter),
    settings: Settings = Depends(get_settings),
) -> AttendanceRecord:
    return service.check_in(user, payload, limiter, settings, request.state.client_ip)


@router.get("", response_model=AttendanceList)
def list_my_attendance(
    limit: int = Query(default=50, ge=1, le=50),
    offset: int = Query(default=0, ge=0),
    user: User = Depends(get_current_user),
    service: AttendanceService = Depends(get_attendance_service),
) -> AttendanceList:
    return service.list_mine(user, limit, offset)
