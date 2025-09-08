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


async def get_persons(db: Session):

    query = db.query(models.Persons)

    persons_all = query.all()
    persons_all = (
        [new_data.to_dict() for new_data in persons_all] if persons_all else persons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_all": persons_all},
    }
    return res


async def put_persons_id(db: Session, raw_data: schemas.PutPersonsId):
    id: int = raw_data.id
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student
    address: str = raw_data.address

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))
    persons_edited_record = query.first()

    if persons_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "address": address,
            "is_student": is_student,
        }.items():
            setattr(persons_edited_record, key, value)

        db.commit()
        db.refresh(persons_edited_record)

        persons_edited_record = (
            persons_edited_record.to_dict()
            if hasattr(persons_edited_record, "to_dict")
            else vars(persons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_edited_record": persons_edited_record},
    }
    return res


async def delete_persons_id(db: Session, id: int):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        persons_deleted = record_to_delete.to_dict()
    else:
        persons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_deleted": persons_deleted},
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


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    person_id: int = raw_data.person_id
    title: str = raw_data.title
    credits: int = raw_data.credits

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "credits": credits,
            "person_id": person_id,
        }.items():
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


async def get_persons_id(db: Session, id: int):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    persons_one = query.first()

    persons_one = (
        (
            persons_one.to_dict()
            if hasattr(persons_one, "to_dict")
            else vars(persons_one)
        )
        if persons_one
        else persons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_one": persons_one},
    }
    return res


async def post_persons(db: Session, raw_data: schemas.PostPersons):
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
    new_persons = models.Persons(**record_to_be_added)
    db.add(new_persons)
    db.commit()
    db.refresh(new_persons)
    persons_inserted_record = new_persons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_inserted_record": persons_inserted_record},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    person_id: int = raw_data.person_id
    title: str = raw_data.title
    credits: int = raw_data.credits

    record_to_be_added = {"title": title, "credits": credits, "person_id": person_id}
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
