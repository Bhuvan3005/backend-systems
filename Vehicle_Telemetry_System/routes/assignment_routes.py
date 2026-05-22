from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from db import get_db

import services.assignment_service as service

from schemas import (
    DriverVehicleCreate,
    DriverVehicleResponse
)


router = APIRouter(
    prefix="/assignments",
    tags=["Assignments"]
)


@router.post(
    "/",
    response_model=DriverVehicleResponse
)
def assign_driver(
    data: DriverVehicleCreate,
    db: Session = Depends(get_db)
):

    return service.assign_driver(
        db,
        data
    )