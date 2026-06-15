from pydantic import BaseModel
from database.package_db import PackageDB
from fastapi import APIRouter
from enum import Enum
router=APIRouter()

package=PackageDB()

class PackageEnum(str, Enum):
    regular='regular'
    heavy='heavy'
    document='document'
    express='express'

class Pack(BaseModel):
    description : str
    destination_city:str
    package_type:str
    status:PackageEnum
    messenger_id:int

@router.post("/packages")
def add_new_package(data:Pack):
    new_data=data.model_dump()
    return package.create_package(new_data)