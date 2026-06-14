from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

import schemas, models, auth
from database import get_db

router = APIRouter(
    prefix="/clinics",
    tags=["clinics"],
)

@router.get("/", response_model=List[schemas.ClinicOut])
async def get_clinics(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Clinic).offset(skip).limit(limit))
    return result.scalars().all()

@router.post("/", response_model=schemas.ClinicOut, status_code=status.HTTP_201_CREATED)
async def create_clinic(clinic: schemas.ClinicCreate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    new_clinic = models.Clinic(**clinic.model_dump())
    db.add(new_clinic)
    await db.commit()
    await db.refresh(new_clinic)
    return new_clinic

@router.get("/{clinic_id}", response_model=schemas.ClinicOut)
async def get_clinic(clinic_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Clinic).filter(models.Clinic.id == clinic_id))
    clinic = result.scalars().first()
    if not clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")
    return clinic

@router.put("/{clinic_id}", response_model=schemas.ClinicOut)
async def update_clinic(clinic_id: int, clinic_update: schemas.ClinicUpdate, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    result = await db.execute(select(models.Clinic).filter(models.Clinic.id == clinic_id))
    db_clinic = result.scalars().first()
    
    if not db_clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")
        
    update_data = clinic_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_clinic, key, value)
        
    await db.commit()
    await db.refresh(db_clinic)
    return db_clinic

@router.delete("/{clinic_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_clinic(clinic_id: int, db: AsyncSession = Depends(get_db), current_user: models.User = Depends(auth.get_current_user)):
    result = await db.execute(select(models.Clinic).filter(models.Clinic.id == clinic_id))
    db_clinic = result.scalars().first()
    
    if not db_clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")
        
    await db.delete(db_clinic)
    await db.commit()
    return None
