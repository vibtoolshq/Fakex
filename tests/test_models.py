"""Unit tests for Pydantic models in Fakex."""

from datetime import date

import pytest
from pydantic import ValidationError

from fakex.models import Address, Contact, Persona, ProfessionalBio


def test_persona_creation_and_validation():
    address = Address(
        street="Road 7, Dhanmondi",
        city="Dhaka",
        state_or_division="Dhaka",
        postal_code="1205",
        country="Bangladesh",
        full_address="Road 7, Dhanmondi, Dhaka 1205, Bangladesh"
    )

    contact = Contact(
        email="tanvir.ahmed@example.com",
        phone="01711223344",
        username="tanvir_ahmed21"
    )

    bio = ProfessionalBio(
        job_title="QA Engineer",
        company="TechCorp",
        industry="Software",
        skills=["Playwright", "Python"],
        summary="Experienced QA Engineer."
    )

    persona = Persona(
        id="test-uuid-1234",
        first_name="Tanvir",
        last_name="Ahmed",
        full_name="Tanvir Ahmed",
        gender="male",
        birthdate=date(1995, 5, 10),
        age=29,
        address=address,
        contact=contact,
        bio=bio,
        photo=None
    )

    assert persona.first_name == "Tanvir"
    assert persona.contact.email == "tanvir.ahmed@example.com"
    assert persona.age == 29

    # Test Pydantic model serialization
    dump = persona.model_dump()
    assert dump["full_name"] == "Tanvir Ahmed"
    assert dump["address"]["city"] == "Dhaka"


def test_photo_provider_enum_pravatar():
    """Verify BUG-04: PhotoProviderEnum includes PRAVATAR."""
    from fakex.models import PhotoProviderEnum

    assert PhotoProviderEnum.PRAVATAR.value == "pravatar"
    assert "pravatar" in [p.value for p in PhotoProviderEnum]


def test_contact_email_validation_contract():
    """EmailStr remains a runtime validation contract, not a plain string."""
    contact = Contact(email="qa@example.com", phone="123456789", username="qa")
    assert contact.email == "qa@example.com"
    with pytest.raises(ValidationError):
        Contact(email="not-an-email", phone="123456789", username="qa")
