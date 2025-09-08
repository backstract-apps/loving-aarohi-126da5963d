from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/persons/')
async def get_persons(db: Session = Depends(get_db)):
    try:
        return await service.get_persons(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/persons/id/')
async def put_persons_id(raw_data: schemas.PutPersonsId, db: Session = Depends(get_db)):
    try:
        return await service.put_persons_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/persons/id/')
async def delete_persons_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_persons_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/courses/')
async def get_courses(db: Session = Depends(get_db)):
    try:
        return await service.get_courses(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/courses/id/')
async def get_courses_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_courses_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/courses/id/')
async def put_courses_id(raw_data: schemas.PutCoursesId, db: Session = Depends(get_db)):
    try:
        return await service.put_courses_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/persons/id/')
async def get_persons_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_persons_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/persons/')
async def post_persons(raw_data: schemas.PostPersons, db: Session = Depends(get_db)):
    try:
        return await service.post_persons(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/courses/')
async def post_courses(raw_data: schemas.PostCourses, db: Session = Depends(get_db)):
    try:
        return await service.post_courses(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/courses/id/')
async def delete_courses_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_courses_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

