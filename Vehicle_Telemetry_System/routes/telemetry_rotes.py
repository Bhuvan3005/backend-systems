from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from db import get_db

import services.telemetry_service as service

from schemas import (
    TelemetryCreate,
    TelemetryResponse
)


router = APIRouter(
    prefix="/telemetry",
    tags=["Telemetry"]
)


@router.post(
    "/",
    response_model=TelemetryResponse
)
def ingest_telemetry(
    data: TelemetryCreate,
    db: Session = Depends(get_db)
):

    return service.ingest_telemetry(
        db,
        data
    )