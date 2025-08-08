#creating routes

from typing import List,Optional
from pydantic import BaseModel



class StudentCreate(BaseModel):
    # id:int
    name:str
    email:str
    password:str
    phno:str
    role:Optional[str]="student"
class Token(BaseModel):
    access_token:str
    token_type:str
class CourseCreate(BaseModel):
    # courseid:int
    coursename:str
    coursedesc:str
    price:float
class LessonCreate(BaseModel):
    # id:int
    # courseid:int
    lessonname:str
    video_url:str