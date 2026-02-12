from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base
import enum

class UserRole(str, enum.Enum):
    CLIENT = "CLIENT"
    WORKER = "WORKER"

class BookingStatus(str, enum.Enum):
    PENDING = "En attente"
    ACCEPTED = "Accepté"
    REJECTED = "Refusé"
    COMPLETED = "Terminé"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String) # CLIENT / WORKER
    phone = Column(String)
    city = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    services = relationship("Service", back_populates="worker")
    bookings_as_client = relationship("Booking", back_populates="client", foreign_keys="Booking.client_id")
    bookings_as_worker = relationship("Booking", back_populates="worker", foreign_keys="Booking.worker_id")

class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    worker_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    description = Column(String)
    category = Column(String)
    price = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    worker = relationship("User", back_populates="services")
    bookings = relationship("Booking", back_populates="service")

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("users.id"))
    worker_id = Column(Integer, ForeignKey("users.id"))
    service_id = Column(Integer, ForeignKey("services.id"))
    date = Column(DateTime)
    status = Column(String, default=BookingStatus.PENDING)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    client = relationship("User", foreign_keys=[client_id], back_populates="bookings_as_client")
    worker = relationship("User", foreign_keys=[worker_id], back_populates="bookings_as_worker")
    service = relationship("Service", back_populates="bookings")
    review = relationship("Review", back_populates="booking", uselist=False)

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"))
    rating = Column(Integer)
    comment = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    booking = relationship("Booking", back_populates="review")
