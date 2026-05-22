from sqlalchemy.orm import Session

from models.alert import Alert

from schemas import AlertCreate


def create_alert(
    db: Session,
    data: AlertCreate
):

    alert_instance = Alert(
        **data.model_dump()
    )

    db.add(alert_instance)

    db.commit()

    db.refresh(alert_instance)

    return alert_instance


def get_vehicle_alerts(
    db: Session,
    vehicle_id: int
):

    return db.query(Alert).filter(
        Alert.vehicle_id == vehicle_id
    ).all()