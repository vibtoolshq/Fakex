"""Base localization provider interface."""

import random
from abc import ABC, abstractmethod
from typing import Optional, Tuple
from faker import Faker

from fakex.models import Address, Contact, ProfessionalBio


class BaseLocaleProvider(ABC):
    """Abstract base class for locale-specific data generation."""

    def __init__(self, locale: str, faker_instance: Faker, rng: Optional[random.Random] = None):
        self.locale = locale
        self.faker = faker_instance
        self.rng = rng or random

    @abstractmethod
    def generate_name(self, gender: str) -> Tuple[str, str, str]:
        """Return (first_name, last_name, full_name)."""
        pass

    @abstractmethod
    def generate_address(self) -> Address:
        """Return localized Address instance."""
        pass

    @abstractmethod
    def generate_contact(self, first_name: str, last_name: str) -> Contact:
        """Return localized Contact instance."""
        pass

    def generate_bio(self) -> ProfessionalBio:
        """Return realistic professional bio and skills."""
        titles = [
            "Senior Software Engineer", "Product Manager", "Data Analyst",
            "QA Automation Lead", "DevOps Engineer", "Frontend Developer",
            "Full Stack Developer", "UX/UI Designer", "System Architect"
        ]
        companies = [
            "TechCorp Global", "NextGen Solutions", "Apex Innovations",
            "DataWave Systems", "CloudScale Labs", "Vanguard Technologies"
        ]
        industries = ["Information Technology", "FinTech", "HealthTech", "E-Commerce", "SaaS"]
        skills_pool = [
            "Python", "TypeScript", "Playwright", "Docker", "SQL",
            "React", "Kubernetes", "AWS", "FastAPI", "GraphQL"
        ]

        title = self.rng.choice(titles)
        company = self.rng.choice(companies)
        industry = self.rng.choice(industries)
        skills = self.rng.sample(skills_pool, k=min(4, len(skills_pool)))
        summary = f"{title} at {company} with deep experience in {', '.join(skills[:2])}."

        return ProfessionalBio(
            job_title=title,
            company=company,
            industry=industry,
            skills=skills,
            summary=summary,
        )

