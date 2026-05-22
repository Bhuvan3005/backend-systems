from sqlalchemy.orm import Session

from models.telemetry import Telemetry

from schemas import TelemetryCreate


def ingest_telemetry(
    db: Session,
    data: TelemetryCreate
):

    telemetry_instance = Telemetry(
        **data.model_dump()
    )

    db.add(telemetry_instance)

    db.commit()

    db.refresh(telemetry_instance)

    return telemetry_instance


def get_vehicle_history(
    db: Session,
    vehicle_id: int
):

    return db.query(Telemetry).filter(
        Telemetry.vehicle_id == vehicle_id
    ).all()


def get_latest_vehicle_status(
    db: Session,
    vehicle_id: int
):

    return db.query(Telemetry).filter(
        Telemetry.vehicle_id == vehicle_id
    ).order_by(
        Telemetry.timestamp.desc()
    ).first()