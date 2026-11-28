"""Specialized localization provider for India (hi_IN)."""

import re
from typing import ClassVar

from fakex.locales.base import BaseLocaleProvider
from fakex.models import Address, Contact, ProfessionalBio


class IndiaLocaleProvider(BaseLocaleProvider):
    """Customized high-accuracy dataset provider for India."""

    MALE_FIRST_NAMES: ClassVar[list[str]] = [
        "Rahul", "Amit", "Rohit", "Rajesh", "Suresh", "Vikram", "Aditya",
        "Arjun", "Deepak", "Manish", "Ankit", "Sachin", "Sanjay", "Alok",
        "Nikhil", "Gaurav", "Abhishek", "Pranav", "Siddharth", "Varun",
    ]

    FEMALE_FIRST_NAMES: ClassVar[list[str]] = [
        "Priya", "Ananya", "Neha", "Pooja", "Sneha", "Shreya", "Deepika",
        "Sunita", "Kavita", "Ritu", "Anjali", "Swati", "Meera", "Divya",
        "Nisha", "Aditi", "Shruti", "Pallavi", "Riya", "Rashmi",
    ]

    SURNAMES: ClassVar[list[str]] = [
        "Sharma", "Patel", "Verma", "Singh", "Gupta", "Kumar", "Joshi",
        "Rao", "Reddy", "Mehta", "Nair", "Mukherjee", "Chatterjee",
        "Iyer", "Deshmukh", "Kulkarni", "Bhat", "Nambiar", "Agarwal", "Bansal",
    ]

    IN_DIVISIONS: ClassVar[list[tuple[str, str, str, str]]] = [
        ("Maharashtra", "Mumbai", "400001", "Colaba Causeway, Fort"),
        ("Maharashtra", "Mumbai", "400050", "Hill Road, Bandra West"),
        ("Maharashtra", "Pune", "411001", "MG Road, Camp"),
        ("Maharashtra", "Pune", "411057", "Hinjawadi IT Park, Phase 1"),
        ("Karnataka", "Bengaluru", "560001", "MG Road, Shivaji Nagar"),
        ("Karnataka", "Bengaluru", "560034", "100 Feet Road, Koramangala 4th Block"),
        ("Karnataka", "Bengaluru", "560038", "12th Main, Indiranagar"),
        ("Karnataka", "Bengaluru", "560100", "Electronic City Phase 1"),
        ("Delhi", "New Delhi", "110001", "Connaught Place, Barakhamba"),
        ("Delhi", "New Delhi", "110017", "Malviya Nagar, South Delhi"),
        ("Telangana", "Hyderabad", "500081", "Hitec City, Madhapur"),
        ("Telangana", "Hyderabad", "500032", "Gachibowli Financial District"),
        ("Tamil Nadu", "Chennai", "600002", "Anna Salai, Mount Road"),
        ("Tamil Nadu", "Chennai", "600096", "OMR IT Corridor, Thoraipakkam"),
        ("West Bengal", "Kolkata", "700016", "Park Street, Central Kolkata"),
        ("Gujarat", "Ahmedabad", "380009", "Ashram Road, Navrangpura"),
        ("Rajasthan", "Jaipur", "302001", "MI Road, Pink City"),
        ("Uttar Pradesh", "Noida", "201301", "Sector 62, Electronic City"),
        ("Haryana", "Gurugram", "122002", "Cyber City, DLF Phase 2"),
        ("Kerala", "Kochi", "682001", "MG Road, Ernakulam"),
    ]

    OPERATOR_PREFIXES: ClassVar[list[str]] = ["98", "99", "97", "96", "95", "91", "88", "87", "80", "79", "78", "70"]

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
        state, city, pin, street = self.rng.choice(self.IN_DIVISIONS)
        full_address = f"{street}, {city} {pin}, {state}, India"
        return Address(
            street=street,
            city=city,
            state_or_division=state,
            postal_code=pin,
            country="India",
            full_address=full_address,
        )

    def generate_contact(self, first_name: str, last_name: str) -> Contact:
        prefix = self.rng.choice(self.OPERATOR_PREFIXES)
        suffix = "".join([str(self.rng.randint(0, 9)) for _ in range(8)])
        phone = f"+91 {prefix}{suffix}"

        clean_first = re.sub(r"[^a-zA-Z0-9]", "", first_name.lower()) or "user"
        clean_last = re.sub(r"[^a-zA-Z0-9]", "", last_name.lower()) or "person"
        rand_num = self.rng.randint(10, 99)
        username = f"{clean_first}_{clean_last}{rand_num}"
        domains = ["gmail.com", "yahoo.com", "outlook.com", "rediffmail.com", "example.com"]
        email = f"{clean_first}.{clean_last}{rand_num}@{self.rng.choice(domains)}"

        return Contact(
            email=email,
            phone=phone,
            username=username,
        )

    def generate_bio(self) -> ProfessionalBio:
        titles = [
            "Senior Software Engineer", "Product Manager", "QA Automation Lead",
            "DevOps Engineer", "Full Stack Developer", "Data Scientist",
            "Solutions Architect", "UI/UX Designer", "Cloud Infrastructure Engineer",
        ]
        companies = [
            "Tata Consultancy Services", "Infosys", "Wipro", "HCLTech",
            "Tech Mahindra", "Razorpay", "Swiggy", "Zomato",
            "Flipkart", "Freshworks", "Paytm", "Cred",
        ]
        industries = ["Information Technology", "FinTech", "E-Commerce", "SaaS", "HealthTech"]
        skills_pool = [
            "Python", "TypeScript", "Java", "React", "Docker", "Kubernetes",
            "AWS", "Playwright", "FastAPI", "SQL", "Spring Boot", "Kafka",
        ]

        title = self.rng.choice(titles)
        company = self.rng.choice(companies)
        industry = self.rng.choice(industries)
        skills = self.rng.sample(skills_pool, k=min(4, len(skills_pool)))
        summary = f"{title} at {company} with core expertise in {', '.join(skills[:2])}."

        return ProfessionalBio(
            job_title=title,
            company=company,
            industry=industry,
            skills=skills,
            summary=summary,
        )
