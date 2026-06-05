from db import connect_to_db
from contextlib import asynccontextmanager
from fastapi import FastAPI, Query
from models import PlantRequest
from typing import Annotated
from fastapi.middleware.cors import CORSMiddleware

collection = None

@asynccontextmanager
async def lifespan(app):
    # startup code
    global collection 
    collection = connect_to_db()
    yield
    # shutdown code
    pass

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Define Routes Here ----
@app.get("/plants/")
async def get_plants(filter_query: Annotated[PlantRequest, Query()]):
    
    number_of_entries = 20 if not filter_query.size else filter_query.size
    
    if filter_query.category:
        cursor = collection.aggregate([
            {"$match": {"category": filter_query.category}},
            {"$sample": {"size": number_of_entries}}
        ])
    else:
        cursor = collection.aggregate([
            {"$sample": {"size": number_of_entries}}
        ])
      
    plants = await cursor.to_list(length=number_of_entries)
    
    for plant in plants:
        plant["_id"] = str(plant["_id"])
    
    return plants
    