"""Specialized localization provider for the United Kingdom (en_GB)."""

import re
from typing import ClassVar

from fakex.locales.base import BaseLocaleProvider
from fakex.models import Address, Contact, ProfessionalBio


class UKLocaleProvider(BaseLocaleProvider):
    """Customized high-accuracy dataset provider for the United Kingdom."""

    MALE_FIRST_NAMES: ClassVar[list[str]] = [
        "Oliver", "George", "Harry", "Jack", "Noah", "Charlie", "Jacob",
        "Alfie", "Freddie", "Oscar", "Leo", "Arthur", "Thomas", "Henry",
        "William", "Alexander", "Edward", "James", "Benjamin", "Lucas",
    ]

    FEMALE_FIRST_NAMES: ClassVar[list[str]] = [
        "Olivia", "Amelia", "Isla", "Ava", "Emily", "Isabella", "Mia",
        "Poppy", "Ella", "Lily", "Grace", "Sophia", "Charlotte", "Daisy",
        "Freya", "Florence", "Alice", "Phoebe", "Sienna", "Hannah",
    ]

    SURNAMES: ClassVar[list[str]] = [
        "Smith", "Jones", "Taylor", "Brown", "Williams", "Wilson", "Johnson",
        "Davies", "Robinson", "Wright", "Thompson", "Evans", "Walker", "White",
        "Roberts", "Green", "Hall", "Wood", "Clarke", "Hughes", "Edwards",
    ]

    UK_DIVISIONS: ClassVar[list[tuple[str, str, str, str]]] = [
        ("Greater London", "London", "SW1A 1AA", "Buckingham Palace Road, Westminster"),
        ("Greater London", "London", "EC1A 1BB", "Aldersgate Street, City of London"),
        ("Greater London", "London", "W1D 3QU", "Oxford Street, Soho"),
        ("Greater London", "London", "E1 6AN", "Commercial Street, Shoreditch"),
        ("Greater Manchester", "Manchester", "M1 1AD", "Piccadilly Gardens, City Centre"),
        ("Greater Manchester", "Manchester", "M15 6JA", "Oxford Road, Hulme"),
        ("West Midlands", "Birmingham", "B1 1BB", "New Street, City Centre"),
        ("West Midlands", "Birmingham", "B15 2TT", "Harborne Road, Edgbaston"),
        ("West Yorkshire", "Leeds", "LS1 5HD", "Briggate, City Centre"),
        ("Merseyside", "Liverpool", "L1 8JQ", "Paradise Street, Liverpool ONE"),
        ("City of Edinburgh", "Edinburgh", "EH1 1YZ", "Princes Street, New Town"),
        ("City of Edinburgh", "Edinburgh", "EH8 9YL", "Holyrood Road, Old Town"),
        ("Glasgow City", "Glasgow", "G1 2FF", "Buchanan Street, City Centre"),
        ("City of Bristol", "Bristol", "BS1 5AH", "Harbourside, City Centre"),
        ("Cambridgeshire", "Cambridge", "CB2 1TN", "King's Parade, City Centre"),
        ("Oxfordshire", "Oxford", "OX1 2JD", "High Street, City Centre"),
        ("Tyne and Wear", "Newcastle upon Tyne", "NE1 7RU", "Grey Street, Grainger Town"),
        ("Cardiff", "Cardiff", "CF10 1EP", "St Mary Street, City Centre"),
        ("Belfast", "Belfast", "BT1 5GS", "Donegall Square, City Centre"),
    ]

    OPERATOR_PREFIXES: ClassVar[list[str]] = ["71", "72", "73", "74", "75", "76", "77", "78", "79"]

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
        county_or_region, city, postcode, street = self.rng.choice(self.UK_DIVISIONS)
        full_address = f"{street}, {city} {postcode}, {county_or_region}, United Kingdom"
        return Address(
            street=street,
            city=city,
            state_or_division=county_or_region,
            postal_code=postcode,
            country="United Kingdom",
            full_address=full_address,
        )

    def generate_contact(self, first_name: str, last_name: str) -> Contact:
        prefix = self.rng.choice(self.OPERATOR_PREFIXES)
        part1 = "".join([str(self.rng.randint(0, 9)) for _ in range(2)])
        part2 = "".join([str(self.rng.randint(0, 9)) for _ in range(6)])
        phone = f"+44 {prefix}{part1} {part2}"

        clean_first = re.sub(r"[^a-zA-Z0-9]", "", first_name.lower()) or "user"
        clean_last = re.sub(r"[^a-zA-Z0-9]", "", last_name.lower()) or "person"
        rand_num = self.rng.randint(10, 99)
        username = f"{clean_first}_{clean_last}{rand_num}"
        domains = ["gmail.com", "yahoo.co.uk", "outlook.com", "btinternet.com", "example.com"]
        email = f"{clean_first}.{clean_last}{rand_num}@{self.rng.choice(domains)}"

        return Contact(
            email=email,
            phone=phone,
            username=username,
        )

    def generate_bio(self) -> ProfessionalBio:
        titles = [
            "Senior Software Engineer", "Product Manager", "QA Automation Lead",
            "DevOps Engineer", "Frontend Developer", "Full Stack Engineer",
            "Security Architect", "Data Scientist", "Engineering Manager",
        ]
        companies = [
            "Revolut", "Monzo", "Arm Holdings", "DeepMind",
            "Wise", "Deliveroo", "Checkout.com", "Starling Bank",
            "Barclays Tech Labs", "AstraZeneca Digital",
        ]
        industries = ["FinTech", "Artificial Intelligence", "Information Technology", "HealthTech", "E-Commerce"]
        skills_pool = [
            "Python", "TypeScript", "React", "Docker", "AWS", "Kubernetes",
            "Playwright", "FastAPI", "Go", "GraphQL", "PostgreSQL", "Terraform",
        ]

        title = self.rng.choice(titles)
        company = self.rng.choice(companies)
        industry = self.rng.choice(industries)
        skills = self.rng.sample(skills_pool, k=min(4, len(skills_pool)))
        summary = f"{title} at {company} focusing on {', '.join(skills[:2])}."

        return ProfessionalBio(
            job_title=title,
            company=company,
            industry=industry,
            skills=skills,
            summary=summary,
        )
