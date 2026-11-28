"""Specialized localization provider for Bangladesh (bn_BD)."""

import re
from typing import ClassVar

from fakex.locales.base import BaseLocaleProvider
from fakex.models import Address, Contact, ProfessionalBio


class BangladeshLocaleProvider(BaseLocaleProvider):
    """Customized high-accuracy dataset provider for Bangladesh."""

    MALE_FIRST_NAMES: ClassVar[list[str]] = [
        "Tanvir", "Arif", "Rafiqul", "Shakil", "Mahmud", "Sabbir", "Naimur",
        "Farhan", "Rashed", "Mehedi", "Ashik", "Imtiaz", "Fahim", "Zubair", "Tareq"
    ]
    FEMALE_FIRST_NAMES: ClassVar[list[str]] = [
        "Nusrat", "Sadia", "Fatima", "Tanjila", "Mim", "Ayesha", "Samira",
        "Farzana", "Shirin", "Tasnim", "Israt", "Jannatul", "Rukhsana", "Sabrina"
    ]
    SURNAMES: ClassVar[list[str]] = [
        "Ahmed", "Chowdhury", "Rahman", "Hossain", "Islam", "Hasan", "Khan",
        "Sikder", "Akter", "Khanam", "Uddin", "Talukdar", "Bhuiyan"
    ]

    BD_DIVISIONS: ClassVar[list[tuple[str, str, str, str]]] = [
        ("Dhaka", "Dhaka", "1205", "Dhanmondi, Road #7"),
        ("Dhaka", "Dhaka", "1212", "Gulshan-2, Avenue 4"),
        ("Dhaka", "Dhaka", "1230", "Sector 3, Uttara"),
        ("Dhaka", "Dhaka", "1216", "Mirpur-10, Block C"),
        ("Chittagong", "Chittagong", "4000", "GPO Chittagong, Kotwali"),
        ("Chittagong", "Chittagong", "4100", "Agrabad C/A"),
        ("Sylhet", "Sylhet", "3100", "Zindabazar, Amberkhana"),
        ("Rajshahi", "Rajshahi", "6000", "Shaheb Bazar, Boalia"),
        ("Khulna", "Khulna", "9100", "Shibbari More, Sonadanga"),
        ("Barisal", "Barisal", "8200", "Sadar Road"),
        ("Rangpur", "Rangpur", "5400", "Jahangir Mor, Kotwali")
    ]

    OPERATOR_PREFIXES: ClassVar[list[str]] = ["017", "013", "018", "019", "014", "015"]

    def generate_name(self, gender: str) -> tuple[str, str, str]:
        if gender.lower() == "female":
            first = self.rng.choice(self.FEMALE_FIRST_NAMES)
        elif gender.lower() == "male":
            first = self.rng.choice(self.MALE_FIRST_NAMES)
        else:
            first = self.rng.choice(self.MALE_FIRST_NAMES + self.FEMALE_FIRST_NAMES)

        last = self.rng.choice(self.SURNAMES)
        full = f"{first} {last}"
        return first, last, full

    def generate_address(self) -> Address:
        division, city, postal_code, street = self.rng.choice(self.BD_DIVISIONS)
        full_address = f"{street}, {city} {postal_code}, {division}, Bangladesh"
        return Address(
            street=street,
            city=city,
            state_or_division=division,
            postal_code=postal_code,
            country="Bangladesh",
            full_address=full_address
        )

    def generate_contact(self, first_name: str, last_name: str) -> Contact:
        prefix = self.rng.choice(self.OPERATOR_PREFIXES)
        suffix = "".join([str(self.rng.randint(0, 9)) for _ in range(8)])
        phone = f"{prefix}{suffix}"

        # Clean sanitized username — fallback prevents empty string when Bengali script names produce no ASCII chars
        clean_first = re.sub(r"[^a-zA-Z0-9]", "", first_name.lower()) or "user"
        clean_last = re.sub(r"[^a-zA-Z0-9]", "", last_name.lower()) or "person"
        rand_num = self.rng.randint(10, 99)
        username = f"{clean_first}_{clean_last}{rand_num}"
        domains = ["gmail.com", "yahoo.com", "outlook.com", "example.com"]
        email = f"{clean_first}.{clean_last}{rand_num}@{self.rng.choice(domains)}"

        return Contact(
            email=email,
            phone=phone,
            username=username
        )

    def generate_bio(self) -> ProfessionalBio:
        titles = [
            "Senior Software Engineer", "Product Manager", "QA Automation Lead",
            "DevOps Engineer", "Full Stack Developer", "Data Analyst",
            "Solutions Architect", "Frontend Engineer", "Cybersecurity Specialist",
        ]
        companies = [
            "bKash", "Pathao", "Chaldal", "ShopUp", "Brain Station 23",
            "TigerIT", "Kona Software Lab", "BJIT", "Kaz Software",
            "Sheba.xyz", "Shurjopay", "Optimizely Bangladesh",
        ]
        industries = [
            "FinTech", "Information Technology", "E-Commerce",
            "Ride Sharing & Logistics", "Software Development",
        ]
        skills_pool = [
            "Python", "Django", "FastAPI", "React", "TypeScript", "Docker",
            "Kubernetes", "AWS", "PostgreSQL", "Playwright", "Selenium", "Redis",
        ]

        title = self.rng.choice(titles)
        company = self.rng.choice(companies)
        industry = self.rng.choice(industries)
        skills = self.rng.sample(skills_pool, k=min(4, len(skills_pool)))
        summary = f"{title} at {company} specializing in {', '.join(skills[:2])}."

        return ProfessionalBio(
            job_title=title,
            company=company,
            industry=industry,
            skills=skills,
            summary=summary,
        )

