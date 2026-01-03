from fastapi import HTTPException, Security, Request, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.core.config import settings
from app.db.session import get_db
from app.models.user import User
from app.core.workos import client as workos_client

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    Validates the Bearer token against WorkOS and returns the local user.
    """
    token = credentials.credentials
    if not token:
        raise HTTPException(status_code=403, detail="Invalid authorization code.")
    
    try:
        # Verify session/user with WorkOS using the token
        # We assume the token provided is valid for getUser retrieval
        workos_user = workos_client.user_management.get_user(token)
        
        # Get internal user ID from database
        stmt = select(User).where(User.workos_user_id == workos_user.id).options(selectinload(User.profile))
        result = await db.execute(stmt)
        db_user = result.scalars().first()
        
        if not db_user:
            raise HTTPException(status_code=401, detail="User account not found")
            
        return db_user
        
    except Exception as e:
        # logger.error(f"WorkOS session verification failed: {e}")
        print(f"WorkOS session verification failed: {e}")
        raise HTTPException(status_code=401, detail="Invalid or expired session")
