# Types, Models & Enums Reference

This document provides exhaustive field definitions, validation constraints, and serialization schemas for all Pydantic v2 models and enumerations in `fakex.models`.

---

## 🔢 Enumerations

### `GenderEnum`
Represents supported gender filters for generation. Inherits from `(str, Enum)`.

```python
class GenderEnum(str, Enum):
    MALE = "male"
    FEMALE = "female"
    RANDOM = "random"
```

### `PhotoProviderEnum`
Represents supported profile photo providers. Inherits from `(str, Enum)`.

```python
class PhotoProviderEnum(str, Enum):
    NONE = "none"
    REAL = "real"
    AI = "ai"
    DICE = "dice"
```

---

## 📋 Data Models (Pydantic v2)

### `Address`
Normalized postal and geographical location information.

```python
class Address(BaseModel):
    street: str
    city: str
    state_or_division: str
    postal_code: str
    country: str
    full_address: str
```

| Field Name | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `street` | `str` | Street name, house/building number, or landmark. | `"742 Evergreen Terrace"` |
| `city` | `str` | City or municipality. | `"Springfield"` |
| `state_or_division`| `str` | State, province, division, or prefecture. | `"Oregon"` |
| `postal_code` | `str` | Postal, Zip, or PIN code string. | `"97477"` |
| `country` | `str` | Full country name. | `"United States"` |
| `full_address` | `str` | Single-line formatted complete address. | `"742 Evergreen Terrace, Springfield, Oregon 97477, United States"` |

---

### `Contact`
Contact identifiers suitable for user registration forms, authentication, and communication testing.

```python
class Contact(BaseModel):
    email: EmailStr
    phone: str
    username: str
```

| Field Name | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `email` | `EmailStr` | RFC-compliant email address. Strictly validated by Pydantic. | `"sarah.connor92@gmail.com"` |
| `phone` | `str` | Formatted phone number with national or international prefixes. | `"+1-555-0199"` |
| `username` | `str` | Sanitized, URL-safe alphanumeric username. | `"sarah.connor92"` |

---

### `ProfessionalBio`
Career, industry, employment, and biography information.

```python
class ProfessionalBio(BaseModel):
    job_title: str
    company: str
    industry: str
    skills: List[str] = []
    summary: str
```

| Field Name | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `job_title` | `str` | Current professional occupation. | `"QA Automation Lead"` |
| `company` | `str` | Employer or business name. | `"CloudScale Labs"` |
| `industry` | `str` | Industry or business sector. | `"Information Technology"` |
| `skills` | `List[str]` | List of 3–4 domain technical skills. | `["Python", "Playwright", "Docker", "AWS"]` |
| `summary` | `str` | Short profile headline or career synopsis. | `"QA Automation Lead at CloudScale Labs with deep experience in Python, Playwright."` |

---

### `PhotoDetails`
Profile photo metadata and downloaded disk path.

```python
class PhotoDetails(BaseModel):
    provider: str
    url: Optional[str] = None
    local_path: Optional[Path] = None
```

| Field Name | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `provider` | `str` | Photo provider identifier (e.g. `"real"`, `"ai"`, `"dice"`). | `"real"` |
| `url` | `Optional[str]` | Remote source CDN URL. | `"https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=800..."` |
| `local_path` | `Optional[Path]` | Absolute resolved file path on local disk (if downloaded). | `Path("D:/project/downloads/photos/1a2b3c4d_male.jpg")` |

---

### `Persona`
The root composite model representing a complete synthetic human persona.

```python
class Persona(BaseModel):
    id: str
    first_name: str
    last_name: str
    full_name: str
    gender: str
    birthdate: date
    age: int
    address: Address
    contact: Contact
    bio: ProfessionalBio
    photo: Optional[PhotoDetails] = None
```

| Field Name | Type | Validation Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `str` | Valid UUID v4 string | Unique identifier. |
| `first_name` | `str` | Non-empty string | Given name. |
| `last_name` | `str` | Non-empty string | Surname / Family name. |
| `full_name` | `str` | Non-empty string | Combined full name (`first_name + " " + last_name`). |
| `gender` | `str` | `"male"` or `"female"` | Resolved persona gender. |
| `birthdate` | `datetime.date` | Valid Gregorian date | Calculated date of birth. |
| `age` | `int` | `ge=0`, `le=120` | Current age in years. |
| `address` | `Address` | Nested model | Geographical location details. |
| `contact` | `Contact` | Nested model | Email, phone, username. |
| `bio` | `ProfessionalBio` | Nested model | Job title, company, skills, summary. |
| `photo` | `Optional[PhotoDetails]`| Default `None` | Profile photo details or `None` if offline. |
