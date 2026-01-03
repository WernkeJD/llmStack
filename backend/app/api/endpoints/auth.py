from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.db.session import get_db
from app.core.config import settings
from app.core.workos import client as workos_client
from app.models.user import User, Profile
from app.schemas.user import AuthURL, Token, UserWithProfile
from app.api.deps import get_current_user
import os

router = APIRouter()

@router.get("/login", response_model=AuthURL)
def login():
    """
    Initiates WorkOS OAuth flow
    """
    # Use environment variable for redirect_uri or default to localhost:8000
    redirect_uri = os.getenv("WORKOS_REDIRECT_URI", "http://localhost:8000/api/v1/auth/callback")
    
    authorization_url = workos_client.user_management.get_authorization_url(
        provider="authkit",
        redirect_uri=redirect_uri,
    )
    return {"authorization_url": authorization_url}

@router.get("/callback", response_model=Token)
async def callback(code: str = Query(...), db: AsyncSession = Depends(get_db)):
    """
    Handles WorkOS OAuth callback
    """
    try:
        response = workos_client.user_management.authenticate_with_code(
            client_id=settings.WORKOS_CLIENT_ID,
            code=code,
        )
        
        workos_user = response.user
        
        stmt = select(User).where(User.workos_user_id == workos_user.id).options(selectinload(User.profile))
        result = await db.execute(stmt)
        db_user = result.scalars().first()
        
        if not db_user:
            # Handle name potentially being None or constructing it
            name = f"{workos_user.first_name} {workos_user.last_name}".strip()
            if not name:
                name = workos_user.email.split("@")[0]
                
            db_user = User(
                workos_user_id=workos_user.id,
                email=workos_user.email,
                name=name
            )
            db.add(db_user)
            await db.commit()
            await db.refresh(db_user)
            
            profile = Profile(user_id=db_user.id)
            db.add(profile)
            await db.commit()
            
            # Re-fetch with profile
            stmt = select(User).where(User.id == db_user.id).options(selectinload(User.profile))
            result = await db.execute(stmt)
            db_user = result.scalars().first()

        return {
            "access_token": response.token,
            "token_type": "bearer",
            "user": db_user
        }
        
    except Exception as e:
        print(f"Auth error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/logout")
def logout():
    return {"message": "Logged out successfully"}

@router.get("/me", response_model=UserWithProfile)
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user
