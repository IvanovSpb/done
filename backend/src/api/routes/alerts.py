from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.deps import get_db_session
from src.schemas import AlertItem
from src.services.alert_service import AlertService


router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.get("", response_model=list[AlertItem])
async def list_alerts_view(session: AsyncSession = Depends(get_db_session)):
    service = AlertService(session)
    return await service.list_alerts()