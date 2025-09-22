from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    address: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    address: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    title: Optional[str]=None
    credits: Optional[int]=None


class ReadCourses(BaseModel):
    title: Optional[str]=None
    credits: Optional[int]=None
    class Config:
        from_attributes = True


class StudentCourses(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None


class ReadStudentCourses(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    class Config:
        from_attributes = True


class Tables(BaseModel):
    test: Optional[str]=None


class ReadTables(BaseModel):
    test: Optional[str]=None
    class Config:
        from_attributes = True




class PostStudents(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    address: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    title: Optional[str]=None
    credits: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    title: Optional[str]=None
    credits: Optional[int]=None

    class Config:
        from_attributes = True



class PostStudentCourses(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutStudentCoursesId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostTest(BaseModel):
    test: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

