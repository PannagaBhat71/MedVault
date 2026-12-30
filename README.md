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

## Key Features

- **Authentication & Access Gating:** Sign up, log in, and CSRF-protected `POST` logout, with all locker routes protected by `@login_required`.
- **Patient Profile Management:** Create and update patient details (`full_name`, `age` validated between `1–130`, and `blood_group`).
- **Validated Medical Document Uploads:** Upload `.pdf`, `.png`, `.jpg`, or `.jpeg` files (up to 5 MB) categorized as *Prescription*, *Lab Report*, *Discharge Note*, *Scan*, or *Other*.
- **Current vs. Outdated Tracking:** Toggle any record between **Current** and **Outdated** without deleting the underlying file or history.
- **Dashboard Search & Filtering:** Filter records by title, category, status (*Current* / *Outdated*), and date order, with live vault statistics.
- **Per-User Ownership Security:** Every dashboard query, status toggle, and file download (`FileResponse`) is scoped to `owner=request.user`, returning `404` if another user attempts access.
- **Django Admin Triage:** Custom `ModelAdmin` views with search and filters for `PatientProfile` and `MedicalDocument`.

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
├── LICENSE
├── manage.py
└── README.md
```

---

## Installation & Setup

### 1. Prerequisites
- Python 3.11+ installed
- Git (optional, if cloning)

### 2. Create & Activate a Virtual Environment
```powershell
cd MedVault
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(On macOS/Linux: `source .venv/bin/activate`)*

### 3. Install Dependencies
```powershell
pip install django
```

### 4. Apply Database Migrations & Create Admin User
```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 5. Run the Development Server
```powershell
python manage.py runserver
```
Open your browser at `http://127.0.0.1:8000/` (and `http://127.0.0.1:8000/admin/` for Django Admin).

### 6. Run the Automated Test Suite
```powershell
python manage.py test
```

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

## UI Screenshots

### Landing Page
![MedVault Landing Page](design/landing/screen.png)

### Login & Sign Up
![MedVault Login](design/login/screen.png)
![MedVault Sign Up](design/signup/screen.png)

### Patient Dashboard
![MedVault Patient Dashboard](design/dashboard/screen.png)

### Patient Profile
![MedVault Patient Profile](design/profile/screen.png)

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details (`Copyright (c) 2026 Pannaga G bhat`).
