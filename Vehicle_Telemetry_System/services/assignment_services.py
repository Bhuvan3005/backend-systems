from sqlalchemy.orm import Session

from models.driver_vehicle import DriverVehicle

from schemas import DriverVehicleCreate


def assign_driver(
    db: Session,
    data: DriverVehicleCreate
):

    assignment = DriverVehicle(
        **data.model_dump()
    )

    db.add(assignment)

    db.commit()

    db.refresh(assignment)

    return assignment


def get_vehicle_drivers(
    db: Session,
    vehicle_id: int
):

    return db.query(DriverVehicle).filter(
        DriverVehicle.vehicle_id == vehicle_id
    ).all()


def get_driver_vehicles(
    db: Session,
    driver_id: int
):

    return db.query(DriverVehicle).filter(
        DriverVehicle.driver_id == driver_id
    ).all()