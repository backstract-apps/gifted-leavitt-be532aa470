from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Zones(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    capacity: Optional[Union[int, float]]=None
    hourly_rate: Optional[float]=None


class ReadZones(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    capacity: Optional[Union[int, float]]=None
    hourly_rate: Optional[float]=None
    class Config:
        from_attributes = True


class VehicleSessions(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[Any]=None
    exit_time_dt: Optional[Any]=None
    amount_charged: Optional[float]=None


class ReadVehicleSessions(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[Any]=None
    exit_time_dt: Optional[Any]=None
    amount_charged: Optional[float]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    status: Optional[str]=None


class ReadReservations(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicleSessions(BaseModel):
    zone_id: Optional[int]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[str]=None
    exit_time_dt: Optional[str]=None
    amount_charged: Optional[Any]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Union[int, float] = Field(...)
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostZones(BaseModel):
    lot_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    capacity: Optional[Union[int, float]]=None
    hourly_rate: Optional[Any]=None

    class Config:
        from_attributes = True



class PutZonesId(BaseModel):
    id: Union[int, float] = Field(...)
    lot_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    capacity: Optional[Union[int, float]]=None
    hourly_rate: Optional[Any]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutVehicleSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    zone_id: Optional[Union[int, float]]=None
    license_plate: Optional[str]=None
    entry_time_dt: Optional[str]=None
    exit_time_dt: Optional[str]=None
    amount_charged: Optional[Any]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehicleSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicle_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetZonesIdQueryParams(BaseModel):
    """Query parameter validation for get_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteZonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_zones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehicleSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicle_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
