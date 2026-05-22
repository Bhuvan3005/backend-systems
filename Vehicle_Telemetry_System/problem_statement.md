# Vehicle Telemetry System

## Problem Statement

Modern fleet management systems require real-time monitoring of vehicles, drivers, and telemetry data to ensure operational efficiency, safety, and predictive maintenance.

The goal of this project is to design and build a scalable backend system capable of managing vehicles, drivers, telemetry ingestion, and automated alert generation using modern backend technologies.

---

# Objective

Build a backend system that can:

* Manage drivers and vehicles
* Handle many-to-many driver-vehicle assignments
* Receive live telemetry data from vehicles
* Store telemetry history efficiently
* Generate alerts for abnormal conditions
* Expose REST APIs for monitoring and analytics

---

# Core Features

## 1. Driver Management

Implement APIs to:

* Create drivers
* Fetch driver details
* Update driver information
* Delete drivers

Example Driver Data:

```json
{
  "name": "Bhuvan Nayak",
  "license_number": "DL123456",
  "phone": "9876543210",
  "email": "bhuvan@gmail.com",
  "age": 22,
  "experience_years": 3,
  "status": "ACTIVE"
}
```

---

## 2. Vehicle Management

Implement APIs to:

* Register vehicles
* Fetch vehicle details
* Update vehicle information
* Delete vehicles

Example Vehicle Data:

```json
{
  "brand": "Toyota",
  "model": "Supra",
  "year": 2022,
  "vehicle_number": "MH01AB1234",
  "fuel_type": "Petrol",
  "status": "ACTIVE"
}
```

---

## 3. Driver-Vehicle Assignment

Implement many-to-many relationships between drivers and vehicles.

Features:

* Assign drivers to vehicles
* Remove assignments
* Fetch all vehicles assigned to a driver
* Fetch all drivers assigned to a vehicle

---

## 4. Telemetry Ingestion

Vehicles continuously send telemetry data to the backend.

Implement APIs to:

* Receive telemetry data
* Store telemetry history
* Fetch latest vehicle telemetry
* Filter telemetry using timestamps

Example Telemetry Payload:

```json
{
  "vehicle_id": 1,
  "speed": 82,
  "fuel_level": 34,
  "engine_temp": 97,
  "latitude": 19.0760,
  "longitude": 72.8777,
  "timestamp": "2026-05-19T10:00:00"
}
```

---

## 5. Alert Generation

Automatically generate alerts for abnormal conditions.

Examples:

* LOW_FUEL
* OVER_SPEED
* ENGINE_OVERHEAT

---

# Database Design

The system should include relational database modeling using PostgreSQL and SQLAlchemy.

Main entities:

* Drivers
* Vehicles
* DriverVehicle (association table)
* Telemetry
* Alerts

---

# Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* Streamlit (optional frontend)

---

# System Design Goals

* Modular backend architecture
* Scalable telemetry ingestion
* Proper database normalization
* Relationship handling using ORM
* Clean API structure
* Separation of routes, services, schemas, and models

---

# Future Improvements

* JWT Authentication
* Redis Caching
* WebSockets for live telemetry
* Kafka-based ingestion
* Docker deployment
* Role-based access control
* Real-time dashboard
* Predictive analytics

---

# Learning Outcomes

This project focuses on learning:

* Backend engineering
* REST API development
* Database schema design
* ORM relationships
* Many-to-many modeling
* Telemetry systems
* Scalable backend architecture
* Production-style project structure
