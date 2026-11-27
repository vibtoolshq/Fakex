# Automation & Seeding Integrations

Fakex is crafted specifically to empower modern QA, browser automation (Playwright/Selenium), and database seeding workflows.

---

## 🎭 1. Playwright Automation (Python)

Playwright requires a valid file path to simulate file uploads in modern web forms. Here is how you can register a complete user with photo upload in automated tests:

```python
import pytest
from playwright.sync_api import Page
from fakex import Fakex

@pytest.fixture(scope="session")
def fake_user():
    fx = Fakex(locale="en_US")
    # Generates user and downloads photo to local temp directory
    return fx.generate_persona(gender="female", photo_source="real")

def test_user_registration_flow(page: Page, fake_user):
    page.goto("https://app.example.com/register")

    # Fill form fields
    page.fill("#fullName", fake_user.full_name)
    page.fill("#email", fake_user.contact.email)
    page.fill("#phone", fake_user.contact.phone)
    page.fill("#bio", fake_user.bio.summary)

    # 1-Line Photo File Upload
    page.set_input_files("#avatar-upload", str(fake_user.photo.local_path))

    # Submit
    page.click("button[type='submit']")

    # Assert registration successful
    page.wait_for_selector(".welcome-dashboard")
```

---

## 🌐 2. Selenium WebDriver

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from fakex import Fakex

fx = Fakex(locale="en_US")
user = fx.generate_persona(photo_source="ai")

driver = webdriver.Chrome()
try:
    driver.get("https://app.example.com/signup")

    driver.find_element(By.ID, "username").send_keys(user.contact.username)
    driver.find_element(By.ID, "email").send_keys(user.contact.email)

    # Directly pass stringified absolute path to the file input element
    driver.find_element(By.ID, "profile_pic").send_keys(str(user.photo.local_path))

    driver.find_element(By.ID, "submit-btn").click()
finally:
    driver.quit()
```

---

## 🗄️ 3. Database Seeding (SQLAlchemy)

Seed your database with 500 validated users in seconds:

```python
from sqlalchemy.orm import Session
from fakex import Fakex
from myapp.models import User, Address

def seed_database(db: Session, count: int = 500):
    fx = Fakex(locale="en_US")
    
    # Generate bulk personas without photos for raw speed
    personas = fx.generate_batch(count=count, photo_source="none")
    
    db_users = [
        User(
            id=p.id,
            name=p.full_name,
            email=p.contact.email,
            phone=p.contact.phone,
            job_title=p.bio.job_title,
            address=Address(
                street=p.address.street,
                city=p.address.city,
                postal_code=p.address.postal_code,
                country=p.address.country,
            )
        )
        for p in personas
    ]

    db.bulk_save_objects(db_users)
    db.commit()
    print(f"Successfully seeded {count} users into the database!")
```

---

## 🦄 4. Django ORM Bulk Seeding

```python
from mydjangoapp.models import UserProfile
from fakex import Fakex

def seed_django_users(count: int = 200):
    fx = Fakex(locale="bn_BD")
    personas = fx.generate_batch(count=count)

    records = [
        UserProfile(
            full_name=p.full_name,
            email=p.contact.email,
            phone=p.contact.phone,
            city=p.address.city,
            job_title=p.bio.job_title,
            summary=p.bio.summary,
        )
        for p in personas
    ]

    UserProfile.objects.bulk_create(records, batch_size=100)
    print(f"Seeded {count} Django profiles.")
```

---

## 🗄️ 5. Direct SQLite Database Seeding (Zero Dependencies)

Fakex includes native, zero-dependency direct SQLite export with index generation:

```python
from fakex import Fakex, export_sqlite

fx = Fakex(locale="en_GB")
personas = fx.generate_batch(count=1000, photo_source="none")

# Writes directly to a structured SQLite database file with indices
db_file = export_sqlite(personas, file_path="seed_users.db", table_name="users", if_exists="replace")
print(f"Directly seeded SQLite database: {db_file}")
```

