# Framework & Tool Integration Guide

This guide contains complete, verified integration recipes demonstrating how to use Fakex with popular web frameworks, ORMs, and E2E test automation tools.

---

## 🗄️ 1. Direct SQLite Database Seeding (`export_sqlite`)

Fakex includes a native, zero-dependency SQLite exporter that creates structured tables, types, and indexes automatically.

```python
from fakex import Fakex, export_sqlite

# 1. Generate 250 personas
engine = Fakex(locale="en_US", seed=42)
personas = engine.generate_batch(count=250)

# 2. Export directly into a SQLite database file
db_file = export_sqlite(
    personas=personas,
    file_path="production_test.db",
    table_name="test_users",
    if_exists="replace"  # Options: 'replace' or 'append'
)

print(f"Seeded SQLite database at: {db_file}")
```

### Generated Table Schema
```sql
CREATE TABLE IF NOT EXISTS test_users (
    id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    gender TEXT NOT NULL,
    birthdate TEXT NOT NULL,
    age INTEGER NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    username TEXT NOT NULL,
    street TEXT NOT NULL,
    city TEXT NOT NULL,
    state_or_division TEXT NOT NULL,
    postal_code TEXT NOT NULL,
    country TEXT NOT NULL,
    full_address TEXT NOT NULL,
    job_title TEXT NOT NULL,
    company TEXT NOT NULL,
    industry TEXT NOT NULL,
    skills TEXT NOT NULL,
    photo_provider TEXT,
    photo_url TEXT,
    photo_local_path TEXT
);
CREATE INDEX IF NOT EXISTS idx_test_users_email ON test_users(email);
CREATE INDEX IF NOT EXISTS idx_test_users_country ON test_users(country);
```

---

## 🎭 2. Playwright E2E Browser Automation

Fakex is ideal for automated end-to-end registration testing. Because it downloads real local images, you can test file-upload dialogs natively without mock stubs.

```python
import pytest
from playwright.sync_api import Page
from fakex import Fakex

@pytest.fixture
def mock_user():
    engine = Fakex(locale="en_US", seed=10)
    return engine.generate_persona(
        gender="female",
        photo_source="real",
        download_dir="./downloads/playwright_avatars"
    )

def test_user_registration_flow(page: Page, mock_user):
    # Navigate to signup page
    page.goto("https://example.com/register")

    # Fill text inputs
    page.fill("input[name='first_name']", mock_user.first_name)
    page.fill("input[name='last_name']", mock_user.last_name)
    page.fill("input[name='email']", mock_user.contact.email)
    page.fill("input[name='phone']", mock_user.contact.phone)
    page.fill("input[name='job_title']", mock_user.bio.job_title)

    # Native avatar file upload
    if mock_user.photo and mock_user.photo.local_path:
        page.set_input_files("input[type='file']", str(mock_user.photo.local_path))

    # Submit form
    page.click("button[type='submit']")

    # Assert registration success
    page.wait_for_selector(".welcome-banner")
    assert page.is_visible(f"text={mock_user.first_name}")
```

---

## 🤖 3. Selenium WebDriver Automation

Similarly, Selenium can use `persona.photo.local_path` directly with `send_keys()`:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from fakex import Fakex

engine = Fakex(locale="en_GB")
persona = engine.generate_persona(photo_source="real", download_dir="./downloads/selenium")

driver = webdriver.Chrome()
try:
    driver.get("https://example.com/onboarding")

    driver.find_element(By.ID, "full_name").send_keys(persona.full_name)
    driver.find_element(By.ID, "email").send_keys(persona.contact.email)
    driver.find_element(By.ID, "address").send_keys(persona.address.full_address)

    # Upload avatar file
    if persona.photo and persona.photo.local_path:
        file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
        file_input.send_keys(str(persona.photo.local_path.resolve()))

    driver.find_element(By.ID, "submit_btn").click()
finally:
    driver.quit()
```

---

## 🐍 4. Django ORM Fixture Seeding

Seed Django database models directly in management commands or test fixtures:

```python
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from fakex import Fakex

class Command(BaseCommand):
    help = "Seed database with 100 realistic mock users"

    def handle(self, *args, **options):
        engine = Fakex(locale="en_US")
        personas = engine.generate_batch(count=100)

        created_users = []
        for p in personas:
            user = User(
                username=p.contact.username,
                email=p.contact.email,
                first_name=p.first_name,
                last_name=p.last_name,
                is_active=True
            )
            user.set_password("TestSecret123!")
            created_users.append(user)

        User.objects.bulk_create(created_users, ignore_conflicts=True)
        self.stdout.write(self.style.SUCCESS(f"Successfully seeded {len(created_users)} users."))
```

---

## 🛢️ 5. SQLAlchemy 2.0 Integration

Seed an active SQLAlchemy session with strictly-typed `Persona` attributes:

```python
from sqlalchemy import create_engine, Column, Integer, String, Date
from sqlalchemy.orm import declarative_base, sessionmaker
from fakex import Fakex

Base = declarative_base()

class DBUser(Base):
    __tablename__ = "users"
    id = Column(String(36), primary_key=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    birthdate = Column(Date, nullable=False)
    city = Column(String(50), nullable=False)
    company = Column(String(100), nullable=False)

# Seed database
engine = create_engine("sqlite:///app.db")
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

session = Session()
fakex_engine = Fakex(locale="en_US", seed=42)

for persona in fakex_engine.stream_personas(count=50):
    db_user = DBUser(
        id=persona.id,
        full_name=persona.full_name,
        email=persona.contact.email,
        birthdate=persona.birthdate,
        city=persona.address.city,
        company=persona.bio.company
    )
    session.add(db_user)

session.commit()
session.close()
print("SQLAlchemy session populated with 50 personas!")
```

---

## 🚀 6. FastAPI Synthetic Mock Endpoints

Return dynamically generated personas directly from FastAPI endpoint routes for staging APIs:

```python
from typing import List
from fastapi import FastAPI, Query
from fakex import Fakex, Persona

app = FastAPI(title="Synthetic Mock API")
engine = Fakex(locale="en_US")

@app.get("/api/mock/personas", response_model=List[Persona])
def get_mock_personas(
    count: int = Query(default=10, ge=1, le=100),
    gender: str = Query(default="random")
):
    """Return a list of strictly-typed synthetic personas."""
    return engine.generate_batch(count=count, gender=gender)
```
