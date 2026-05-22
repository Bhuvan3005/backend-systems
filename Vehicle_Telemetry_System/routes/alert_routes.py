from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from db import get_db

import services.alert_service as service

from schemas import (
    AlertCreate,
    AlertResponse
)


router = APIRouter(
    prefix="/alerts",
    tags=["Alerts"]
)


@router.post(
    "/",
    response_model=AlertResponse
)
def create_alert(
    data: AlertCreate,
    db: Session = Depends(get_db)
):

    return service.create_alert(
        db,
        data
    )