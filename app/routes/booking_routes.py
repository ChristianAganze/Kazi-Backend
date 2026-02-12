from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database, auth

router = APIRouter(prefix="/bookings", tags=["bookings"])

@router.post("/", response_model=schemas.BookingOut)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    service = db.query(models.Service).filter(models.Service.id == booking.service_id).first()
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    new_booking = models.Booking(
        client_id=current_user.id,
        worker_id=service.worker_id,
        service_id=service.id,
        date=booking.date,
        status=models.BookingStatus.PENDING
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking

@router.get("/user/{user_id}", response_model=List[schemas.BookingOut])
def list_user_bookings(user_id: int, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to view these bookings")
    
    bookings = db.query(models.Booking).filter(
        (models.Booking.client_id == user_id) | (models.Booking.worker_id == user_id)
    ).all()
    return bookings

@router.put("/{booking_id}/status", response_model=schemas.BookingOut)
def update_booking_status(booking_id: int, status: str, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    booking = db.query(models.Booking).filter(models.Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    if current_user.id != booking.worker_id:
        raise HTTPException(status_code=403, detail="Only the worker can change the booking status")
    
    booking.status = status
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking
