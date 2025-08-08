#integrating all fields here
from sys import prefix
from fastapi import FastAPI
import database,models,auth,chatmodel,courses
#  from 
app=FastAPI(title="EdzTech API")
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI(title="EdTech API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers =["*"]
)

models.Base.metadata.create_all(bind=database.engine)


#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"]
# )
app.include_router(auth.router, prefix="/auth") 
app.include_router(chatmodel.router,prefix="/suggest") 

@app.get("/")
def home():
    return {"message":"Edtech API is running"}
# app.include_router(auth.router,prefix)
