from fastapi import FastAPI

import models

from db import create_table

from routes.vehicle_routes import router as vehicle_router
from routes.driver_routes import router as driver_router
from routes.assignment_routes import router as assignment_router
from routes.telemetry_routes import router as telemetry_router
from routes.alert_routes import router as alert_router


app = FastAPI()


create_table()


app.include_router(vehicle_router)

app.include_router(driver_router)

app.include_router(assignment_router)

app.include_router(telemetry_router)

app.include_router(alert_router)