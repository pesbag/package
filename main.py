from database.connection_db import ConnectionDb
from fastapi import FastAPI,APIRouter
from routes import package_routes
app=FastAPI()
app.include_router(package_routes.router)
connection=ConnectionDb()
connection.setup()
connection.create_table()