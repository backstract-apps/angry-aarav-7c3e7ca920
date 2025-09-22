from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student
    address: str = raw_data.address

    record_to_be_added = {
        "age": age,
        "name": name,
        "address": address,
        "is_student": is_student,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student
    address: str = raw_data.address

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "address": address,
            "is_student": is_student,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    title: str = raw_data.title
    credits: int = raw_data.credits

    record_to_be_added = {"title": title, "credits": credits}
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_student_courses(db: Session):

    query = db.query(models.StudentCourses)

    student_courses_all = query.all()
    student_courses_all = (
        [new_data.to_dict() for new_data in student_courses_all]
        if student_courses_all
        else student_courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_courses_all": student_courses_all},
    }
    return res


async def delete_student_courses_id(db: Session, id: int):

    query = db.query(models.StudentCourses)
    query = query.filter(and_(models.StudentCourses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        student_courses_deleted = record_to_delete.to_dict()
    else:
        student_courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_courses_deleted": student_courses_deleted},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    title: str = raw_data.title
    credits: int = raw_data.credits

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {"id": id, "title": title, "credits": credits}.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def get_student_courses_id(db: Session, id: int):

    query = db.query(models.StudentCourses)
    query = query.filter(and_(models.StudentCourses.id == id))

    student_courses_one = query.first()

    student_courses_one = (
        (
            student_courses_one.to_dict()
            if hasattr(student_courses_one, "to_dict")
            else vars(student_courses_one)
        )
        if student_courses_one
        else student_courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_courses_one": student_courses_one},
    }
    return res


async def post_student_courses(db: Session, raw_data: schemas.PostStudentCourses):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id

    record_to_be_added = {"course_id": course_id, "student_id": student_id}
    new_student_courses = models.StudentCourses(**record_to_be_added)
    db.add(new_student_courses)
    db.commit()
    db.refresh(new_student_courses)
    student_courses_inserted_record = new_student_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_courses_inserted_record": student_courses_inserted_record},
    }
    return res


async def put_student_courses_id(db: Session, raw_data: schemas.PutStudentCoursesId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id

    query = db.query(models.StudentCourses)
    query = query.filter(and_(models.StudentCourses.id == id))
    student_courses_edited_record = query.first()

    if student_courses_edited_record:
        for key, value in {
            "id": id,
            "course_id": course_id,
            "student_id": student_id,
        }.items():
            setattr(student_courses_edited_record, key, value)

        db.commit()
        db.refresh(student_courses_edited_record)

        student_courses_edited_record = (
            student_courses_edited_record.to_dict()
            if hasattr(student_courses_edited_record, "to_dict")
            else vars(student_courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_courses_edited_record": student_courses_edited_record},
    }
    return res


async def post_test(db: Session, raw_data: schemas.PostTest):
    test: str = raw_data.test

    record_to_be_added = {"test": test}
    new_tables = models.Tables(**record_to_be_added)
    db.add(new_tables)
    db.commit()
    db.refresh(new_tables)
    test1 = new_tables.to_dict()

    query = db.query(models.Tables)
    query = query.filter(and_(models.Tables.id == test1["id"]))

    kbjg = query.first()

    kbjg = (
        (kbjg.to_dict() if hasattr(kbjg, "to_dict") else vars(kbjg)) if kbjg else kbjg
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"cbnmg": kbjg, "test1": test1},
    }
    return res
