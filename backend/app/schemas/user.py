from pydantic import BaseModel, ConfigDict, EmailStr
from uuid import UUID
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr
    name: str
    workos_user_id: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: UUID
    
    model_config = ConfigDict(from_attributes=True)

class ProfileBase(BaseModel):
    display_name: Optional[str] = None
    bio: Optional[str] = None
    profile_image_url: Optional[str] = None
    cover_image_url: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None

class Profile(ProfileBase):
    user_id: UUID
    
    model_config = ConfigDict(from_attributes=True)
    
class UserWithProfile(User):
    profile: Optional[Profile] = None

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserWithProfile
    
class AuthURL(BaseModel):
    authorization_url: str
