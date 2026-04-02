from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """ONhI4xLA1DuFEKm3oeD-B3_4t_MYL2Akjm1_nK94LuI=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": user_profile},
    }
    return res


async def get_vehicle_sessions(request: Request, db: Session):

    query = db.query(models.VehicleSessions)

    vehicle_sessions_all = query.all()
    vehicle_sessions_all = (
        [new_data.to_dict() for new_data in vehicle_sessions_all]
        if vehicle_sessions_all
        else vehicle_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_all": vehicle_sessions_all},
    }
    return res


async def get_vehicle_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.VehicleSessions)
    query = query.filter(and_(models.VehicleSessions.id == id))

    vehicle_sessions_one = query.first()

    vehicle_sessions_one = (
        (
            vehicle_sessions_one.to_dict()
            if hasattr(vehicle_sessions_one, "to_dict")
            else vars(vehicle_sessions_one)
        )
        if vehicle_sessions_one
        else vehicle_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_one": vehicle_sessions_one},
    }
    return res


async def post_vehicle_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostVehicleSessions,
):
    zone_id: Union[int, float] = raw_data.zone_id
    license_plate: str = raw_data.license_plate
    entry_time_dt: str = convert_to_datetime(raw_data.entry_time_dt)
    exit_time_dt: str = convert_to_datetime(raw_data.exit_time_dt)
    amount_charged: float = raw_data.amount_charged

    record_to_be_added = {
        "zone_id": zone_id,
        "exit_time_dt": exit_time_dt,
        "entry_time_dt": entry_time_dt,
        "license_plate": license_plate,
        "amount_charged": amount_charged,
    }
    new_vehicle_sessions = models.VehicleSessions(**record_to_be_added)
    db.add(new_vehicle_sessions)
    db.commit()
    db.refresh(new_vehicle_sessions)
    vehicle_sessions_inserted_record = new_vehicle_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_inserted_record": vehicle_sessions_inserted_record},
    }
    return res


async def get_reservations(request: Request, db: Session):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_reservations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def post_reservations(
    request: Request,
    db: Session,
    raw_data: schemas.PostReservations,
):
    zone_id: Union[int, float] = raw_data.zone_id
    license_plate: str = raw_data.license_plate
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "zone_id": zone_id,
        "end_time_dt": end_time_dt,
        "license_plate": license_plate,
        "start_time_dt": start_time_dt,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def put_reservations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReservationsId,
):
    id: Union[int, float] = raw_data.id
    zone_id: Union[int, float] = raw_data.zone_id
    license_plate: str = raw_data.license_plate
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    status: str = raw_data.status

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "zone_id": zone_id,
            "end_time_dt": end_time_dt,
            "license_plate": license_plate,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()

        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def get_parking_lots(request: Request, db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def get_parking_lots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def get_zones(request: Request, db: Session):

    query = db.query(models.Zones)

    zones_all = query.all()
    zones_all = (
        [new_data.to_dict() for new_data in zones_all] if zones_all else zones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_all": zones_all},
    }
    return res


async def get_zones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Zones)
    query = query.filter(and_(models.Zones.id == id))

    zones_one = query.first()

    zones_one = (
        (zones_one.to_dict() if hasattr(zones_one, "to_dict") else vars(zones_one))
        if zones_one
        else zones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_one": zones_one},
    }
    return res


async def post_zones(
    request: Request,
    db: Session,
    raw_data: schemas.PostZones,
):
    lot_id: Union[int, float] = raw_data.lot_id
    name: str = raw_data.name
    capacity: Union[int, float] = raw_data.capacity
    hourly_rate: float = raw_data.hourly_rate

    record_to_be_added = {
        "name": name,
        "lot_id": lot_id,
        "capacity": capacity,
        "hourly_rate": hourly_rate,
    }
    new_zones = models.Zones(**record_to_be_added)
    db.add(new_zones)
    db.commit()
    db.refresh(new_zones)
    zones_inserted_record = new_zones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_inserted_record": zones_inserted_record},
    }
    return res


async def put_zones_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutZonesId,
):
    id: Union[int, float] = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    name: str = raw_data.name
    capacity: Union[int, float] = raw_data.capacity
    hourly_rate: float = raw_data.hourly_rate

    query = db.query(models.Zones)
    query = query.filter(and_(models.Zones.id == id))
    zones_edited_record = query.first()

    if zones_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "lot_id": lot_id,
            "capacity": capacity,
            "hourly_rate": hourly_rate,
        }.items():
            setattr(zones_edited_record, key, value)

        db.commit()

        db.refresh(zones_edited_record)

        zones_edited_record = (
            zones_edited_record.to_dict()
            if hasattr(zones_edited_record, "to_dict")
            else vars(zones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_edited_record": zones_edited_record},
    }
    return res


async def delete_zones_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Zones)
    query = query.filter(and_(models.Zones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        zones_deleted = record_to_delete.to_dict()
    else:
        zones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"zones_deleted": zones_deleted},
    }
    return res


async def post_parking_lots(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingLots,
):
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: Union[int, float] = raw_data.total_capacity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "address": address,
        "created_at_dt": created_at_dt,
        "total_capacity": total_capacity,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def put_parking_lots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingLotsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: Union[int, float] = raw_data.total_capacity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "created_at_dt": created_at_dt,
            "total_capacity": total_capacity,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()

        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_reservations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJrZXNoYXYuc2hhcm1hQG5vdm9zdGFjay5jb20iLCAidXNlcl9pZCI6ICI0NGFjNTA2NmRiODE0ZWZjYmI2ZDJlZDY1ZDRiYjk2OCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJLZXNoYXYgU2hhcm1hIiwgInNpZ251cF9xdWVzdGlvbiI6IDMsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc1NzI4MjExLCAiZXhwaXJ5X3RpbWUiOiAxNzc1NzI4MjExfbPgLaLXrMapJOBcugfb0Kj6oZnmoBR2XqvqCkvW9cvyfepQxIBCaIt8H4y-_fQP2xEE3encT7JMGzr3hRltTwM",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_62a2b41cc65443479d05527531d2321e",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ONhI4xLA1DuFEKm3oeD-B3_4t_MYL2Akjm1_nK94LuI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """ONhI4xLA1DuFEKm3oeD-B3_4t_MYL2Akjm1_nK94LuI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def put_vehicle_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVehicleSessionsId,
):
    id: Union[int, float] = raw_data.id
    zone_id: Union[int, float] = raw_data.zone_id
    license_plate: str = raw_data.license_plate
    entry_time_dt: str = convert_to_datetime(raw_data.entry_time_dt)
    exit_time_dt: str = convert_to_datetime(raw_data.exit_time_dt)
    amount_charged: float = raw_data.amount_charged

    query = db.query(models.VehicleSessions)
    query = query.filter(and_(models.VehicleSessions.id == id))
    vehicle_sessions_edited_record = query.first()

    if vehicle_sessions_edited_record:
        for key, value in {
            "id": id,
            "zone_id": zone_id,
            "exit_time_dt": exit_time_dt,
            "entry_time_dt": entry_time_dt,
            "license_plate": license_plate,
            "amount_charged": amount_charged,
        }.items():
            setattr(vehicle_sessions_edited_record, key, value)

        db.commit()

        db.refresh(vehicle_sessions_edited_record)

        vehicle_sessions_edited_record = (
            vehicle_sessions_edited_record.to_dict()
            if hasattr(vehicle_sessions_edited_record, "to_dict")
            else vars(vehicle_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_edited_record": vehicle_sessions_edited_record},
    }
    return res


async def delete_vehicle_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.VehicleSessions)
    query = query.filter(and_(models.VehicleSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicle_sessions_deleted = record_to_delete.to_dict()
    else:
        vehicle_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicle_sessions_deleted": vehicle_sessions_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
