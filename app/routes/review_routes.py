from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database, auth

router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post("/", response_model=schemas.ReviewOut)
def create_review(review: schemas.ReviewCreate, db: Session = Depends(database.get_db), current_user: models.User = Depends(auth.get_current_user)):
    booking = db.query(models.Booking).filter(models.Booking.id == review.booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    if booking.client_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the client of the booking can leave a review")
    
    if booking.status != models.BookingStatus.COMPLETED:
        raise HTTPException(status_code=400, detail="Reviews can only be left for completed bookings")

    # Check if review already exists
    existing_review = db.query(models.Review).filter(models.Review.booking_id == review.booking_id).first()
    if existing_review:
        raise HTTPException(status_code=400, detail="Review already exists for this booking")

    new_review = models.Review(**review.dict())
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

@router.get("/service/{service_id}", response_model=List[schemas.ReviewOut])
def get_service_reviews(service_id: int, db: Session = Depends(database.get_db)):
    reviews = db.query(models.Review).join(models.Booking).filter(models.Booking.service_id == service_id).all()
    return reviews
