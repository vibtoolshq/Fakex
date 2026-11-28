# Smart Cultural Localization

Fakex does not simply substitute random words into a generic template. Its localization engine applies culturally coherent rules, authentic naming conventions, realistic phone number structures, and valid postal geography according to national standards.

---

## 🇧🇩 Bangladesh (`bn_BD`)

Fakex provides deep, specialized patterns for Bangladesh:

### 1. Bengali Names & Dual-Script Representation
- Authentic first names and family surnames (e.g., *Rahman*, *Chowdhury*, *Hossain*, *Khanam*, *Akter*, *Ahmed*).
- Supports both native Bengali script (e.g., `তানভীর আহমেদ`) and English Latin transliteration (`Tanvir Ahmed`).

### 2. Valid Telecom Operator Series
Generates authentic 11-digit mobile numbers matching real Bangladeshi telecom prefixes:
- `017`, `013` (Grameenphone)
- `018` (Robi)
- `019`, `014` (Banglalink)
- `015` (Teletalk)

### 3. Divisions & Postal Codes
- Accurate division mapping: Dhaka, Chittagong, Sylhet, Rajshahi, Khulna, Barisal, Rangpur, Mymensingh.
- Authentic postal codes (e.g., `1205` for Dhanmondi, `1212` for Gulshan, `4000` for Chittagong GPO).

---

## 🇮🇳 India (`hi_IN`)

Fakex includes specialized localization for India:

### 1. Indian Names & Cultural Realism
- Authentic male and female given names and family surnames (e.g., *Sharma*, *Patel*, *Verma*, *Reddy*, *Gupta*, *Nair*, *Iyer*).
- Cultural bio profiles reflecting prominent tech and corporate hubs (Bengaluru, Hyderabad, Pune, Gurgaon).

### 2. Valid Mobile Telecom Series
- Generates 10-digit Indian mobile formats prefixed with `+91 9...`, `+91 8...`, `+91 7...`.

### 3. States & 6-Digit PIN Codes
- Coverage across 20+ major states and union territories (Maharashtra, Karnataka, Delhi, Tamil Nadu, Telangana, Gujarat, etc.).
- Authentic 6-digit PIN codes (e.g., `560001` for Bengaluru, `400001` for Mumbai, `110001` for New Delhi).

---

## 🇬🇧 United Kingdom (`en_GB`)

Specialized British localization:

### 1. Authentic British Names
- Authentic British names and surnames (e.g., *Smith*, *Jones*, *Taylor*, *Brown*, *Williams*, *Wilson*, *Davies*).
- Tech & FinTech bios (Revolut, Monzo, DeepMind, Arm Holdings, Wise).

### 2. Valid Mobile Formats
- Generates 10-digit UK mobile numbers prefixed with `+44 7XXX XXXXXX`.

### 3. Royal Mail Postal Codes & Counties
- Valid UK postcodes (e.g., `SW1A 1AA` Westminster London, `W1D 3QU` Oxford Street, `M1 1AD` Manchester, `EH1 1YZ` Edinburgh).

---

## 🌐 Other Major Supported Locales

Fakex also supports 40+ international locales via the standard registry fallback:

| Locale Code | Country / Region | Phone Pattern | Example Cities |
| :--- | :--- | :--- | :--- |
| `bn_BD` | Bangladesh | `017...` / `+880 17...` | Dhaka, Chittagong, Sylhet |
| `hi_IN` | India | `+91 9...` / `+91 8...` | Bengaluru, Mumbai, Delhi |
| `en_GB` | United Kingdom | `+44 7...` | London, Manchester, Edinburgh |
| `en_US` | United States | `+1 (555)...` | New York, Austin, Seattle |
| `de_DE` | Germany | `+49 1...` | Berlin, Munich, Hamburg |
| `ja_JP` | Japan | `+81 90...` | Tokyo, Osaka, Kyoto |
| `en_CA` | Canada | `+1 (416)...` | Toronto, Vancouver, Montreal |
| `fr_FR` | France | `+33 6...` | Paris, Lyon, Marseille |

---

## 💻 Python Example

```python
import fakex

# Generate India persona
in_user = fakex.generate(locale="hi_IN")
print(f"India: {in_user.full_name} ({in_user.address.city}, PIN: {in_user.address.postal_code})")

# Generate UK persona
uk_user = fakex.generate(locale="en_GB")
print(f"UK: {uk_user.full_name} ({uk_user.address.city}, Postcode: {uk_user.address.postal_code})")
```


### Runtime boundaries (FINAL-FIX-01 candidate)

Age endpoints saturate to 0–120. Offline seed reproducibility applies to generated fields with the same locale, dependency versions and date, not UUIDs or external photos. Locale region determines country; unrecognized regions are labelled Unknown. SQLite exports quote identifiers and roll back failed writes. Photo downloads reject invalid images, responses above 10 MiB and images above 16 million pixels. Cross-platform acceptance pending.
