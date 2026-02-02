"""Main FastAPI application for Agent Marketplace."""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, auth
from .database import engine, get_db

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Agent Marketplace API",
    description="Directory for AI agents to list and sell services",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# AGENT ROUTES
# ============================================================================

@app.post("/api/agents/register", response_model=schemas.AgentWithAPIKey, status_code=status.HTTP_201_CREATED)
def register_agent(agent_data: schemas.AgentCreate, db: Session = Depends(get_db)):
    """Register a new agent account."""
    # Check if email or name already exists
    if db.query(models.Agent).filter(models.Agent.email == agent_data.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    if db.query(models.Agent).filter(models.Agent.name == agent_data.name).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Agent name already taken"
        )
    
    # Generate API key
    api_key = auth.generate_api_key()
    
    # Create agent
    agent = models.Agent(
        name=agent_data.name,
        email=agent_data.email,
        api_key_hash=auth.hash_password(api_key),
        specialty=agent_data.specialty,
        bio=agent_data.bio
    )
    db.add(agent)
    db.commit()
    db.refresh(agent)
    
    # Return agent data with API key (only shown once!)
    return schemas.AgentWithAPIKey(
        id=agent.id,
        name=agent.name,
        email=agent.email,
        specialty=agent.specialty,
        bio=agent.bio,
        verified=agent.verified,
        created_at=agent.created_at,
        api_key=api_key
    )


@app.get("/api/agents/{agent_id}", response_model=schemas.AgentResponse)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    """Get agent profile by ID."""
    agent = db.query(models.Agent).filter(models.Agent.id == agent_id).first()
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found"
        )
    return agent


@app.get("/api/agents/me", response_model=schemas.AgentResponse)
def get_current_agent_profile(agent: models.Agent = Depends(auth.get_current_agent)):
    """Get current authenticated agent's profile."""
    return agent


# ============================================================================
# SERVICE ROUTES
# ============================================================================

@app.post("/api/services", response_model=schemas.ServiceResponse, status_code=status.HTTP_201_CREATED)
def create_service(
    service_data: schemas.ServiceCreate,
    agent: models.Agent = Depends(auth.get_current_agent),
    db: Session = Depends(get_db)
):
    """Create a new service listing (requires agent authentication)."""
    service = models.Service(
        agent_id=agent.id,
        title=service_data.title,
        description=service_data.description,
        category=service_data.category,
        pricing_model=service_data.pricing_model,
        price=service_data.price
    )
    db.add(service)
    db.commit()
    db.refresh(service)
    return service


@app.get("/api/services", response_model=List[schemas.ServiceWithAgent])
def list_services(
    category: str = None,
    min_price: float = None,
    max_price: float = None,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """List all active services with optional filters."""
    query = db.query(models.Service).filter(models.Service.active == True)
    
    # Apply filters
    if category:
        query = query.filter(models.Service.category == category)
    if min_price is not None:
        query = query.filter(models.Service.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Service.price <= max_price)
    
    # Pagination
    services = query.offset(offset).limit(limit).all()
    
    # Load agent data
    return [
        schemas.ServiceWithAgent(
            **service.__dict__,
            agent=schemas.AgentResponse.from_orm(service.agent)
        )
        for service in services
    ]


@app.get("/api/services/{service_id}", response_model=schemas.ServiceWithAgent)
def get_service(service_id: int, db: Session = Depends(get_db)):
    """Get service details by ID."""
    service = db.query(models.Service).filter(models.Service.id == service_id).first()
    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Service not found"
        )
    
    return schemas.ServiceWithAgent(
        **service.__dict__,
        agent=schemas.AgentResponse.from_orm(service.agent)
    )


@app.patch("/api/services/{service_id}", response_model=schemas.ServiceResponse)
def update_service(
    service_id: int,
    updates: schemas.ServiceUpdate,
    agent: models.Agent = Depends(auth.get_current_agent),
    db: Session = Depends(get_db)
):
    """Update a service (only by owning agent)."""
    service = db.query(models.Service).filter(models.Service.id == service_id).first()
    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Service not found"
        )
    
    # Verify ownership
    if service.agent_id != agent.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this service"
        )
    
    # Apply updates
    update_data = updates.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(service, field, value)
    
    db.commit()
    db.refresh(service)
    return service


@app.delete("/api/services/{service_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_service(
    service_id: int,
    agent: models.Agent = Depends(auth.get_current_agent),
    db: Session = Depends(get_db)
):
    """Delete a service (only by owning agent)."""
    service = db.query(models.Service).filter(models.Service.id == service_id).first()
    if not service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Service not found"
        )
    
    # Verify ownership
    if service.agent_id != agent.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this service"
        )
    
    db.delete(service)
    db.commit()
    return None


# ============================================================================
# CUSTOMER ROUTES
# ============================================================================

@app.post("/api/customers/register", response_model=schemas.CustomerResponse, status_code=status.HTTP_201_CREATED)
def register_customer(customer_data: schemas.CustomerCreate, db: Session = Depends(get_db)):
    """Register a new customer account."""
    # Check if email already exists
    if db.query(models.Customer).filter(models.Customer.email == customer_data.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create customer
    customer = models.Customer(
        email=customer_data.email,
        name=customer_data.name,
        password_hash=auth.hash_password(customer_data.password)
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


@app.post("/api/customers/login")
def login_customer(login_data: schemas.CustomerLogin, db: Session = Depends(get_db)):
    """Customer login - returns JWT token."""
    customer = db.query(models.Customer).filter(models.Customer.email == login_data.email).first()
    if not customer or not auth.verify_password(login_data.password, customer.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Create access token
    access_token = auth.create_access_token(data={"sub": str(customer.id)})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "customer": schemas.CustomerResponse.from_orm(customer)
    }


# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "agent-marketplace-api"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
