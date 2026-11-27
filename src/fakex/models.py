"""Core Pydantic models and schemas for Fakex."""

from datetime import date
from enum import Enum
from pathlib import Path
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class GenderEnum(str, Enum):
    """Supported gender selections."""
    MALE = "male"
    FEMALE = "female"
    RANDOM = "random"


class PhotoProviderEnum(str, Enum):
    """Supported profile photo providers."""
    NONE = "none"
    REAL = "real"
    AI = "ai"
    DICE = "dice"
    PRAVATAR = "pravatar"


class Address(BaseModel):
    """Normalized postal and geographical address."""
    street: str = Field(description="Street name or landmark")
    city: str = Field(description="City or municipality name")
    state_or_division: str = Field(description="State, province, or division")
    postal_code: str = Field(description="Postal / Zip code")
    country: str = Field(description="Full country name")
    full_address: str = Field(description="Single-line formatted full address")


class Contact(BaseModel):
    """Contact identifiers for automated forms and login."""
    email: EmailStr = Field(description="RFC compliant email address")
    phone: str = Field(description="Formatted national or international phone number")
    username: str = Field(description="Unique sanitized username")


class ProfessionalBio(BaseModel):
    """Career, employment, and biography information."""
    job_title: str = Field(description="Current professional occupation")
    company: str = Field(description="Employer or business name")
    industry: str = Field(description="Industry sector")
    skills: List[str] = Field(default_factory=list, description="Primary technical or domain skills")
    summary: str = Field(description="Short personal bio or profile headline")


class PhotoDetails(BaseModel):
    """Profile photo metadata and downloaded disk path."""
    provider: str = Field(description="Photo provider identifier (e.g. randomuser, pravatar, ai, dice)")
    url: Optional[str] = Field(default=None, description="Original remote image URL")
    local_path: Optional[Path] = Field(default=None, description="Absolute file path on the local disk")


class Persona(BaseModel):
    """Complete, strictly type-safe persona profile."""
    model_config = ConfigDict(arbitrary_types_allowed=True)

    id: str = Field(description="Unique UUID v4 string identifier")
    first_name: str = Field(description="Given name")
    last_name: str = Field(description="Family name or surname")
    full_name: str = Field(description="Combined full name")
    gender: str = Field(description="Persona gender (male or female)")
    birthdate: date = Field(description="Date of birth")
    age: int = Field(ge=0, le=120, description="Calculated age in years")
    address: Address = Field(description="Full physical location details")
    contact: Contact = Field(description="Email, phone, and username")
    bio: ProfessionalBio = Field(description="Career and bio details")
    photo: Optional[PhotoDetails] = Field(default=None, description="Photo details with local file path")

