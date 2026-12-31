# MedVault — Patient Record Locker

**MedVault** is a secure, authentication-gated Django web application that helps patients and caregivers organize scattered medical records—prescriptions, lab reports, discharge notes, and scans—into a single private digital locker while keeping raw files and history intact.

---

## Problem Statement

Patients and caregivers often keep medical documents scattered across clinics, phones, and messaging apps without a single place to log in, organize them, or tell what is **current** versus **outdated**.

MedVault solves this by providing a two-app Django web application (`accounts` and `document`) that:
- Gates all patient data behind user **signup and login**.
- Lets authenticated users manage their **patient profile** (full name, age, blood group) and upload validated **medical documents** through function-based views and `ModelForm` validation.
- Tracks **Current** vs. **Outdated** records non-destructively so raw files and medical history remain intact.
- Routes reviewer/CMS management through **Django Admin**—without treating uploaded folders or unverified symptom lookups as medical diagnoses.

---

## Target Users

- **Patients:** Individuals who want one private, organized locker for their prescriptions, lab reports, discharge notes, and scans—ready to pull up before any doctor visit.
- **Caregivers & Family Members:** People managing medical records for children or elderly parents who need a clear way to separate current prescriptions from outdated ones.
- **Clinic / System Reviewers:** Administrators who need to inspect or organize uploaded records via the built-in admin panel without altering original patient files.

---

## Key Features

- **Private Patient Accounts:** Sign up and log in to a personal locker so your medical files stay private and inaccessible to anyone else.
- **Patient Profile Card:** Store and update essential patient details—full name, age, and blood group—right from your dashboard and profile page.
- **Categorized Document Uploads:** Upload medical files (`.pdf`, `.png`, `.jpg`, `.jpeg` up to 5 MB) with a title, document date, optional notes, and category (*Prescription*, *Lab Report*, *Discharge Note*, *Scan*, or *Other*).
- **Current vs. Outdated Tracking:** Mark older prescriptions or superseded lab reports as **Outdated** with one click—keeping your active records clear while preserving every original file and its history.
- **Instant Search, Filtering & Vault Stats:** See total, current, outdated, and format counts at a glance, and quickly search or filter documents by status and date.
- **One-Click View & Download:** Open or download your stored medical records directly from the dashboard whenever you need them for an appointment.

---

## Project Directory

```text
MedVault/
├── core/                         # Project configuration (settings, root URLs, WSGI/ASGI)
├── accounts/                     # Authentication & PatientProfile app
│   ├── migrations/
│   ├── templates/accounts/
│   │   ├── login.html
│   │   ├── signup.html
│   │   └── profile.html
│   ├── admin.py
│   ├── forms.py                  # SignUpForm & PatientProfileForm
│   ├── models.py                 # PatientProfile model
│   ├── tests.py                  # Auth & profile tests
│   ├── urls.py
│   └── views.py
├── document/                     # MedicalDocument locker app
│   ├── migrations/
│   ├── templates/document/
│   │   ├── landing.html
│   │   ├── dashboard.html
│   │   └── upload.html
│   ├── admin.py
│   ├── forms.py                  # MedicalDocumentForm (file type & size validation)
│   ├── models.py                 # MedicalDocument model
│   ├── tests.py                  # Upload, validation, history & ownership tests
│   ├── urls.py
│   └── views.py
├── design/                       # Midnight Neumorphic UI design system & mockups
│   ├── design_system.md
│   ├── landing/
│   ├── login/
│   ├── signup/
│   ├── dashboard/
│   └── profile/
├── media/                        # User-uploaded medical files (organized by %Y/%m/)
├── .gitignore                    # Excludes .env, .venv, db.sqlite3, media, and staticfiles
├── build.sh                      # Render build script (install, collectstatic, migrate)
├── render.yaml                   # Render 1-click Blueprint (Web Service + Postgres)
├── requirements.txt              # Python dependencies
├── LICENSE
├── manage.py
└── README.md
```

---

## Installation & Setup

### 1. Prerequisites
- Python 3.11+ installed
- Git installed
- A free Groq API key from [console.groq.com](https://console.groq.com) (optional, for the MedVault Assistant chatbot)

### 2. Clone the Repository
```powershell
git clone https://github.com/<your-username>/MedVault.git
cd MedVault
```

### 3. Create & Activate a Virtual Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(On macOS/Linux: `source .venv/bin/activate`)*

### 4. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 5. Configure Your API Key (`.env`) — Never Push Secrets!
Create a `.env` file in the `MedVault/` root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```
> **Security Rule:** Never hardcode API keys in Python/HTML files or push `.env` to GitHub. `.gitignore` automatically blocks `.env`, `.venv/`, `db.sqlite3`, and `media/` from being committed. If a key is ever exposed publicly, revoke and regenerate it immediately in the Groq Console.

### 6. Apply Database Migrations & Create Admin User
```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 7. Run the Development Server
```powershell
python manage.py runserver
```
Open your browser at `http://127.0.0.1:8000/` (and `http://127.0.0.1:8000/admin/` for Django Admin).

### 8. Run the Automated Test Suite
```powershell
python manage.py test
```

---

## Deploying on Render (1-Click Blueprint)

1. Push your code to GitHub (`.gitignore` ensures `.env` stays local):
   ```powershell
   git add .
   git commit -m "Deploy MedVault"
   git push origin main
   ```
2. In the **Render Dashboard**, click **New + → Blueprint** and select your `MedVault` repository.
3. Render reads `render.yaml` to provision PostgreSQL (`medvault-db`) and the web service automatically, and prompts you once for `GROQ_API_KEY`.
4. *(Optional)* Set up a free 10-minute `GET` ping to `https://<your-app>.onrender.com/healthz/` (e.g., via UptimeRobot) to prevent free-tier spin-down delays.

---

## Core Django Concepts Used

| Concept | How It's Used in MedVault |
|---|---|
| **Two-App Architecture** | Separates identity/profile logic (`accounts`) from medical file storage (`document`). |
| **ORM & Relational Keys** | `OneToOneField` links each `User` to one `PatientProfile`; `ForeignKey` links each `User` to many `MedicalDocument` records; `TextChoices` defines document categories. |
| **Function-Based Views (FBVs)** | Explicit `request.method == 'POST'` handling for signup, login, profile updates, document uploads, and status toggles. |
| **`ModelForm` Validation & `commit=False`** | `clean_age()` and `clean_file()` validate inputs before saving, while `form.save(commit=False)` securely binds `request.user` on the server. |
| **Media & Protected Downloads** | `MEDIA_ROOT` / `MEDIA_URL` store uploaded files by `%Y/%m/`, and `download_document` serves files via `FileResponse` only after verifying `owner=request.user`. |
| **Access Control** | `@login_required` gates all private routes, and `get_object_or_404(..., owner=request.user)` prevents cross-user access. |
| **Automated Testing** | `django.test.TestCase`, `SimpleUploadedFile`, and `@override_settings(MEDIA_ROOT=...)` verify auth gating, form validation, history preservation, and ownership isolation. |

---

## UI Screenshot

### Patient Dashboard
![MedVault Patient Dashboard](design/dashboard/screen.png)

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details (`Copyright (c) 2026 Pannaga G bhat`).
