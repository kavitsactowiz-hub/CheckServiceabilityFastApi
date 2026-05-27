from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from config import *

import schemas
import json
from curl_cffi import requests
import jmespath
from parser import *

app = FastAPI()

# CREATE
@app.post("/service")
def checkService_is_available(
    InputData: schemas.InputData
):
    add_data = InputData.model_dump()
    return {
        "Blinkit": check_Blinkit_service(add_data),
        "Swiggy ": check_Swiggy_service(add_data),
        "Zomato" : check_Zomato_service(add_data)
     }




