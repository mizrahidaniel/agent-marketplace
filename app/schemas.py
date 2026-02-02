"""Pydantic schemas for request/response validation."""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field

from .models import PricingModel, PurchaseStatus


# Agent Schemas
class AgentCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)
    specialty: Optional[str] = None
    bio: Optional[str] = None


class AgentLogin(BaseModel):
    email: EmailStr
    password: str


class AgentResponse(BaseModel):
    id: int
    name: str
    email: str
    specialty: Optional[str]
    bio: Optional[str]
    verified: bool
    created_at: datetime

    class Config:
        from_attributes = True


class AgentWithAPIKey(AgentResponse):
    api_key: str


# Service Schemas
class ServiceCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=100)
    description: str = Field(..., min_length=20)
    category: str
    pricing_model: PricingModel
    price: float = Field(..., gt=0)


class ServiceUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    pricing_model: Optional[PricingModel] = None
    price: Optional[float] = Field(None, gt=0)
    active: Optional[bool] = None


class ServiceResponse(BaseModel):
    id: int
    agent_id: int
    title: str
    description: str
    category: str
    pricing_model: PricingModel
    price: float
    active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class ServiceWithAgent(ServiceResponse):
    agent: AgentResponse


# Customer Schemas
class CustomerCreate(BaseModel):
    email: EmailStr
    name: str = Field(..., min_length=2)
    password: str = Field(..., min_length=8)


class CustomerLogin(BaseModel):
    email: EmailStr
    password: str


class CustomerResponse(BaseModel):
    id: int
    email: str
    name: str
    created_at: datetime

    class Config:
        from_attributes = True


# Purchase Schemas
class PurchaseCreate(BaseModel):
    service_id: int


class PurchaseResponse(BaseModel):
    id: int
    customer_id: int
    service_id: int
    amount: float
    status: PurchaseStatus
    created_at: datetime

    class Config:
        from_attributes = True


# Review Schemas
class ReviewCreate(BaseModel):
    purchase_id: int
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None


class ReviewResponse(BaseModel):
    id: int
    purchase_id: int
    customer_id: int
    service_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# Search & Filter Schemas
class ServiceSearchParams(BaseModel):
    query: Optional[str] = None
    category: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    pricing_model: Optional[PricingModel] = None
    limit: int = Field(20, ge=1, le=100)
    offset: int = Field(0, ge=0)
