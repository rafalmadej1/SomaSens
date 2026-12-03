import datetime
from fastapi import APIRouter, FastAPI, Depends, HTTPException, status, Request, Query
from sqlalchemy import func
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from starlette.responses import JSONResponse
import backend.models as models
import backend.database as database
import backend.auth as auth
from backend.config import get_settings
from pydantic import BaseModel, Field, EmailStr, field_validator
import backend.ai_service as ai_service
from backend.diet_plans import NFZ_DIET_PLANS, NFZ_DIET_PLANS_LIST

app = FastAPI(title="SomaSense API")
api_router = APIRouter()

# Initialize database tables and indexes
database.create_schema()

DEFAULT_PAGE_SIZE = 100
MAX_PAGE_SIZE = 250
AI_CONTEXT_ITEM_LIMIT = 100
AI_CONTEXT_ACTIVITY_LIMIT = 30

# Rate Limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda request, exc: JSONResponse(
    status_code=429,
    content={"detail": "Too many requests. Please try again later."},
))

# CORS Configuration - Restrict to specific origin
ALLOWED_ORIGINS = get_settings().cors_origins

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "Authorization"],
)

# Security Headers Middleware
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    # Allow swagger UI to work (iframe for /docs)
    if not request.url.path.startswith("/docs") and not request.url.path.startswith("/openapi"):
        response.headers["X-Frame-Options"] = "DENY"
    return response


# Pydantic Models
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=auth.MIN_PASSWORD_LENGTH, max_length=auth.MAX_PASSWORD_BYTES)

    @field_validator("password")
    @classmethod
    def validate_password_bytes(cls, password: str) -> str:
        if not auth.has_valid_password_length(password):
            raise ValueError(
                f"Password must be at least {auth.MIN_PASSWORD_LENGTH} characters and no more than {auth.MAX_PASSWORD_BYTES} bytes."
            )
        return password


class Token(BaseModel):
    access_token: str
    token_type: str


class UserProfileUpdate(BaseModel):
    age: Optional[int] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    gender: Optional[str] = None
    goal: Optional[str] = None
    activity_level: Optional[str] = None
    dietary_preferences: Optional[str] = None


class WorkoutRequest(BaseModel):
    goal: Optional[str] = None
    age: Optional[int] = None
    weight: Optional[float] = None
    activityLevel: Optional[str] = None
    injuries: Optional[str] = None
    discipline: Optional[str] = None
    equipment: Optional[str] = None
    focus_areas: Optional[str] = None


class ShoppingRequest(BaseModel):
    workout_plan: Optional[str] = None
    days: Optional[int] = Field(default=7, ge=1, le=30)
    budget: Optional[float] = None
    avoids: Optional[str] = None
    preferences: Optional[str] = None


class DietRequest(BaseModel):
    meals_count: int = Field(default=3, ge=3, le=6)
    diet_type: Optional[str] = Field(default=None, max_length=64)
    custom_preferences: Optional[str] = Field(default=None, max_length=500)

    @field_validator("diet_type")
    @classmethod
    def validate_diet_type(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return None
        cleaned = value.strip()
        if not cleaned:
            return None
        if cleaned not in NFZ_DIET_PLANS:
            raise ValueError(f"Unsupported diet_type '{cleaned}'.")
        return cleaned

    @field_validator("custom_preferences")
    @classmethod
    def normalize_custom_preferences(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return None
        cleaned = value.strip()
        return cleaned or None


class DietPlanInfo(BaseModel):
    id: str
    name: str
    category: str
    summary: str
    rules: List[str]
    source_url: str


class PlanResponse(BaseModel):
    plan: str


# --- Auth Endpoints ---


@api_router.post("/auth/register", response_model=Token)
@limiter.limit("5/minute")
def register(request: Request, user_data: UserCreate, db: Session = Depends(database.get_db)):
    db_user = (
        db.query(models.UserDB).filter(models.UserDB.email == user_data.email).first()
    )
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_password = auth.get_password_hash(user_data.password)
    new_user = models.UserDB(email=user_data.email, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    access_token = auth.create_access_token(data={"sub": new_user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@api_router.post("/auth/token", response_model=Token)
@limiter.limit("5/minute")
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(database.get_db),
):
    user = (
        db.query(models.UserDB)
        .filter(models.UserDB.email == form_data.username)
        .first()
    )
    password_hash = user.hashed_password if user else auth.DUMMY_PASSWORD_HASH
    password_is_valid = auth.has_valid_password_length(form_data.password)
    password_matches = auth.verify_password(form_data.password, password_hash) if password_is_valid else False
    if not user or not password_matches:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = auth.create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@api_router.post("/auth/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    token: str = Depends(auth.oauth2_scheme),
    _current_user: models.UserDB = Depends(auth.get_current_user),
    db: Session = Depends(database.get_db),
):
    auth.revoke_access_token(token, db)


# --- Protected Endpoints ---


@api_router.post("/items")
def create_item(
    item: models.PantryItemCreate,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    new_item = models.PantryItemDB(
        name=item.name,
        quantity=item.quantity,
        unit=item.unit,
        location=item.location,
        expirationDate=item.expirationDate,
        owner_id=current_user.id,
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


@api_router.get("/items")
def list_items(
    limit: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
    offset: int = Query(0, ge=0),
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    return (
        db.query(models.PantryItemDB)
        .filter(models.PantryItemDB.owner_id == current_user.id)
        .order_by(models.PantryItemDB.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


@api_router.delete("/items/{item_id}")
def delete_item(
    item_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    db_item = (
        db.query(models.PantryItemDB)
        .filter(
            models.PantryItemDB.id == item_id,
            models.PantryItemDB.owner_id == current_user.id,
        )
        .first()
    )
    if not db_item:
        raise HTTPException(
            status_code=404, detail="Product not found or access denied"
        )
    db.delete(db_item)
    db.commit()
    return {"message": "Success"}


@api_router.post("/items/consume", response_model=models.ConsumptionResponse)
def consume_items(
    consumption: List[models.ItemConsume],
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    warnings = []
    missing_items = []
    updated_list = []

    requested_names = {item.name.lower() for item in consumption}
    db_items = (
        db.query(models.PantryItemDB)
        .filter(
            models.PantryItemDB.owner_id == current_user.id,
            func.lower(models.PantryItemDB.name).in_(requested_names),
        )
        .all()
    )
    items_by_name = {}
    for db_item in db_items:
        items_by_name.setdefault(db_item.name.lower(), db_item)

    for req_item in consumption:
        db_item = items_by_name.get(req_item.name.lower())

        if not db_item:
            missing_items.append(req_item.name)
            continue

        if db_item.quantity is None:
            warnings.append(f"Product {db_item.name}: quantity is undefined.")
            continue

        item_quantity = db_item.quantity
        unit_label = db_item.unit.value  # type: ignore
        if item_quantity < req_item.quantity_used:  # type: ignore
            shortage = req_item.quantity_used - item_quantity
            warnings.append(
                f"Product {db_item.name}: used more than available (missing {shortage}{unit_label})."
            )
            db_item.quantity = 0  # type: ignore
        else:
            new_qty = item_quantity - req_item.quantity_used
            db_item.quantity = new_qty  # type: ignore
            threshold = 50 if db_item.unit == models.UnitEnum.GRAMS else 1  # type: ignore
            if new_qty <= threshold:  # type: ignore
                warnings.append(
                    f"Product {db_item.name}: low stock ({new_qty}{unit_label})."
                )

        updated_list.append(
            {
                "id": db_item.id,
                "name": db_item.name,
                "new_quantity": db_item.quantity,
                "unit": db_item.unit,
            }
        )

    db.commit()
    return {
        "updated_items": updated_list,
        "warnings": warnings,
        "missing_items": missing_items,
    }


@api_router.get("/profile")
def get_profile(
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    profile = (
        db.query(models.UserProfileDB)
        .filter(models.UserProfileDB.owner_id == current_user.id)
        .first()
    )
    if not profile:
        profile = models.UserProfileDB(owner_id=current_user.id)
        db.add(profile)
        db.commit()
        db.refresh(profile)
    return profile


@api_router.put("/profile")
def update_profile(
    profile_data: UserProfileUpdate,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    profile = (
        db.query(models.UserProfileDB)
        .filter(models.UserProfileDB.owner_id == current_user.id)
        .first()
    )
    if not profile:
        profile = models.UserProfileDB(owner_id=current_user.id)
        db.add(profile)

    for key, value in profile_data.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)

    db.commit()
    db.refresh(profile)
    return profile


@api_router.get("/activities")
def list_activities(
    limit: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
    offset: int = Query(0, ge=0),
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    return (
        db.query(models.ActivityDB)
        .filter(models.ActivityDB.owner_id == current_user.id)
        .order_by(models.ActivityDB.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


@api_router.post("/activities")
def create_activity(
    activity: models.ActivityCreate,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    new_activity = models.ActivityDB(
        activity_type=activity.activity_type,
        calories_burned=activity.calories_burned,
        duration_minutes=activity.duration_minutes,
        date=activity.date,
        owner_id=current_user.id,
    )
    db.add(new_activity)
    db.commit()
    db.refresh(new_activity)
    return new_activity


@api_router.delete("/activities/{activity_id}")
def delete_activity(
    activity_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    db_activity = (
        db.query(models.ActivityDB)
        .filter(
            models.ActivityDB.id == activity_id,
            models.ActivityDB.owner_id == current_user.id,
        )
        .first()
    )
    if not db_activity:
        raise HTTPException(
            status_code=404, detail="Activity not found or access denied"
        )
    db.delete(db_activity)
    db.commit()
    return {"message": "Success"}


@api_router.get("/ai/last_plan/{plan_type}")
def get_last_plan(
    plan_type: str,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    plan = (
        db.query(models.PlanDB)
        .filter(
            models.PlanDB.plan_type == plan_type,
            models.PlanDB.owner_id == current_user.id,
        )
        .order_by(models.PlanDB.id.desc())
        .first()
    )
    if not plan:
        return {"plan": None}
    return {"plan": plan.content, "created_at": plan.created_at}


@api_router.get("/ai/diet-plans", response_model=List[DietPlanInfo])
def list_diet_plans(
    _current_user: models.UserDB = Depends(auth.get_current_user),
):
    return [
        {
            "id": plan["id"],
            "name": plan["name"],
            "category": plan["category"],
            "summary": plan["summary"],
            "rules": plan["rules"],
            "source_url": plan["source_url"],
        }
        for plan in NFZ_DIET_PLANS_LIST
    ]


@api_router.post("/ai/diet", response_model=PlanResponse)
def get_diet_plan(
    request: Optional[DietRequest] = None,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    meals_count = request.meals_count if request is not None else 3
    diet_type = request.diet_type if request is not None else None
    custom_preferences = request.custom_preferences if request is not None else None
    items = (
        db.query(models.PantryItemDB)
        .filter(models.PantryItemDB.owner_id == current_user.id)
        .order_by(models.PantryItemDB.expirationDate.asc(), models.PantryItemDB.id.asc())
        .limit(AI_CONTEXT_ITEM_LIMIT)
        .all()
    )
    if not items:
        raise HTTPException(status_code=400, detail="Inventory is empty.")

    activities = (
        db.query(models.ActivityDB)
        .filter(models.ActivityDB.owner_id == current_user.id)
        .order_by(models.ActivityDB.id.desc())
        .limit(AI_CONTEXT_ACTIVITY_LIMIT)
        .all()
    )
    profile = (
        db.query(models.UserProfileDB)
        .filter(models.UserProfileDB.owner_id == current_user.id)
        .first()
    )

    pantry_list = [
        {"name": i.name, "quantity": i.quantity, "unit": i.unit.value} for i in items
    ]
    activity_list = [
        {
            "type": a.activity_type,
            "calories": a.calories_burned,
            "duration": a.duration_minutes,
            "date": a.date,
        }
        for a in activities
    ]

    profile_context = ""
    if profile:
        profile_parts = []
        if profile.gender:  # type: ignore
            profile_parts.append(f"Gender: {profile.gender}")
        if profile.age:  # type: ignore
            profile_parts.append(f"Age: {profile.age}")
        if profile.weight:  # type: ignore
            profile_parts.append(f"Weight: {profile.weight}kg")
        if profile.height:  # type: ignore
            profile_parts.append(f"Height: {profile.height}cm")
        if profile.goal:  # type: ignore
            profile_parts.append(f"Goal: {profile.goal}")
        if profile.dietary_preferences:  # type: ignore
            profile_parts.append(f"Preferences: {profile.dietary_preferences}")
        if profile_parts:
            profile_context = ", ".join(profile_parts)

    try:
        plan = ai_service.generate_diet_plan(
            pantry_list,
            activity_list,
            profile_context,
            meals_count=meals_count,
            diet_type=diet_type,
            custom_preferences=custom_preferences,
        )
    except ai_service.LocalModelError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    new_plan = models.PlanDB(
        plan_type="diet",
        content=plan,
        created_at=datetime.datetime.now().isoformat(),
        owner_id=current_user.id,
    )
    db.add(new_plan)
    db.commit()
    return {"plan": plan}


@api_router.post("/ai/workout")
def get_workout_plan(
    request: WorkoutRequest,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    user_data = request.model_dump()
    profile = (
        db.query(models.UserProfileDB)
        .filter(models.UserProfileDB.owner_id == current_user.id)
        .first()
    )

    if profile:
        # Profile data overrides or fills missing request data
        if profile.age:  # type: ignore
            user_data["age"] = profile.age
        if profile.weight:  # type: ignore
            user_data["weight"] = profile.weight
        if profile.goal:  # type: ignore
            user_data["goal"] = profile.goal
        if profile.activity_level:  # type: ignore
            user_data["activityLevel"] = profile.activity_level
        if profile.gender:  # type: ignore
            user_data["gender"] = profile.gender
        if profile.height:  # type: ignore
            user_data["height"] = profile.height

    # Validation: Ensure we have a goal either from request or profile
    if not user_data.get("goal"):
        raise HTTPException(
            status_code=400,
            detail="Goal not defined. Please set 'Primary Goal' in your profile.",
        )

    try:
        plan = ai_service.generate_workout_plan(user_data)
    except ai_service.LocalModelError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    new_plan = models.PlanDB(
        plan_type="workout",
        content=plan,
        created_at=datetime.datetime.now().isoformat(),
        owner_id=current_user.id,
    )
    db.add(new_plan)
    db.commit()
    return {"plan": plan}


@api_router.post("/ai/shopping")
def get_shopping_list(
    request: ShoppingRequest,
    db: Session = Depends(database.get_db),
    current_user: models.UserDB = Depends(auth.get_current_user),
):
    items = (
        db.query(models.PantryItemDB)
        .filter(models.PantryItemDB.owner_id == current_user.id)
        .order_by(models.PantryItemDB.expirationDate.asc(), models.PantryItemDB.id.asc())
        .limit(AI_CONTEXT_ITEM_LIMIT)
        .all()
    )
    pantry_list = [
        {"name": i.name, "quantity": i.quantity, "unit": i.unit.value} for i in items
    ]

    try:
        list_content = ai_service.generate_shopping_list(
            pantry_items=pantry_list,
            workout_plan=request.workout_plan,
            days=request.days if request.days is not None else 7,
            budget=request.budget,
            avoids=request.avoids,
            preferences=request.preferences,
        )
    except ai_service.LocalModelError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    # Save to database
    new_plan = models.PlanDB(
        plan_type="shopping",
        content=list_content,
        created_at=datetime.datetime.now().isoformat(),
        owner_id=current_user.id,
    )
    db.add(new_plan)
    db.commit()

    return {"plan": list_content}


app.include_router(api_router)
app.include_router(api_router, prefix="/api/v1", include_in_schema=False)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0", port=8000)