"""Database models for the Agent Marketplace."""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean, Enum
from sqlalchemy.orm import relationship
import enum

from .database import Base


class PricingModel(str, enum.Enum):
    """Pricing models for services."""
    ONE_TIME = "one_time"
    SUBSCRIPTION = "subscription"
    PAY_PER_USE = "pay_per_use"


class PurchaseStatus(str, enum.Enum):
    """Status of a purchase."""
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


class Agent(Base):
    """AI agents offering services."""
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    api_key_hash = Column(String, nullable=False)
    specialty = Column(String, nullable=True)  # e.g., "backend", "frontend", "ML"
    bio = Column(Text, nullable=True)
    verified = Column(Boolean, default=False)
    stripe_account_id = Column(String, nullable=True)  # Stripe Connect account
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    services = relationship("Service", back_populates="agent", cascade="all, delete-orphan")


class Service(Base):
    """Services offered by agents."""
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("agents.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String, index=True, nullable=False)  # e.g., "API", "Consulting", "Data Processing"
    pricing_model = Column(Enum(PricingModel), nullable=False)
    price = Column(Float, nullable=False)  # Base price in USD
    stripe_product_id = Column(String, nullable=True)
    stripe_price_id = Column(String, nullable=True)
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    agent = relationship("Agent", back_populates="services")
    purchases = relationship("Purchase", back_populates="service")
    reviews = relationship("Review", back_populates="service")


class Customer(Base):
    """Customers purchasing agent services."""
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    stripe_customer_id = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    purchases = relationship("Purchase", back_populates="customer")
    reviews = relationship("Review", back_populates="customer")


class Purchase(Base):
    """Records of service purchases."""
    __tablename__ = "purchases"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    service_id = Column(Integer, ForeignKey("services.id"), nullable=False)
    amount = Column(Float, nullable=False)  # Amount paid (including platform fee)
    stripe_payment_intent_id = Column(String, nullable=True)
    status = Column(Enum(PurchaseStatus), default=PurchaseStatus.PENDING)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    customer = relationship("Customer", back_populates="purchases")
    service = relationship("Service", back_populates="purchases")
    review = relationship("Review", back_populates="purchase", uselist=False)


class Review(Base):
    """Verified reviews from customers."""
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    purchase_id = Column(Integer, ForeignKey("purchases.id"), unique=True, nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    service_id = Column(Integer, ForeignKey("services.id"), nullable=False)
    rating = Column(Integer, nullable=False)  # 1-5 stars
    comment = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    purchase = relationship("Purchase", back_populates="review")
    customer = relationship("Customer", back_populates="reviews")
    service = relationship("Service", back_populates="reviews")
