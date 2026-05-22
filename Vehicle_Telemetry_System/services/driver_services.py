from sqlalchemy.orm import Session

from models.driver import Driver

from schemas import (
    DriverCreate
)


def create_driver(
    db: Session,
    data: DriverCreate
):

    driver_instance = Driver(
        **data.model_dump()
    )

    db.add(driver_instance)

    db.commit()

    db.refresh(driver_instance)

    return driver_instance


def get_drivers(
    db: Session
):

    return db.query(Driver).all()


def get_driver_by_id(
    db: Session,
    id: int
):

    return db.query(Driver).filter(
        Driver.id == id
    ).first()


def update_driver(
    db: Session,
    id: int,
    data: DriverCreate
):

    driver_query = db.query(Driver).filter(
        Driver.id == id
    ).first()

    if driver_query is None:

        return None

    for key, value in data.model_dump().items():

        setattr(
            driver_query,
            key,
            value
        )

    db.commit()

    db.refresh(driver_query)

    return driver_query


def delete_driver(
    db: Session,
    id: int
):

    driver_query = db.query(Driver).filter(
        Driver.id == id
    ).first()

    if driver_query is None:

        return None

    db.delete(driver_query)

    db.commit()

    return {
        "message": "Driver deleted"
    }