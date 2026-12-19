# Library Management System

A desktop application for managing a library catalog, student accounts, book circulation, fines, reports, and administrative activity. It provides a role-based workspace for administrators and students, with local SQLite storage and a Tkinter/CustomTkinter graphical interface.

## Project Overview

The Library Management System centralizes common library operations that are otherwise handled across separate records or manual processes. It helps library staff maintain accurate inventory, register and approve accounts, issue and return books, track due dates and overdue fines, review reports, and monitor account activity.

The main purpose of the project is to provide a practical, local desktop library workflow with clear separation between administrative and student responsibilities. It is intended for library staff or administrators and registered students or patrons. A fresh development database starts with a demo administrator and a demo student for evaluation.

Administrators can manage the catalog, students and borrowing records, calculate and clear fines, view operational reports and dashboards, approve pending administrator accounts, and inspect the audit trail. Students can maintain an account, search and browse the catalog, borrow eligible books for a configured duration, return borrowed books, view due dates and fine status, and review their library profile and borrowing history.

## Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [System Requirements](#system-requirements)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Demo Login Credentials](#demo-login-credentials)
- [Project Structure](#project-structure)
- [Testing and Performance](#testing-and-performance)
- [Documentation References](#documentation-references)

## Features

### Authentication and Role-Based Access

- Separate Administrator and Student login roles.
- Password hashing with a per-user salt and PBKDF2-style password verification.
- Role validation and inactive-account blocking during login.
- Self-service account registration and password reset through the desktop interface.
- Default Administrator restriction for administrative approval actions.
- Student registration is active immediately.
- Administrator registration creates an inactive account awaiting approval by the Default Administrator.

### Book Inventory Management

- Add books with title, author, ISBN, category and copy count.
- Edit book metadata and maintain total and available copy counts.
- Delete or deactivate catalog records with safeguards for active loans.
- Search the catalog by text and filter results by category and availability.
- Search uses indexed SQLite queries with a short-query fallback for substring lookup.
- CSV bulk import support is implemented in the service layer.

### Student and Circulation Management

- View the student roster and selected student profiles.
- Review each student's active loans, borrowing history and pending fines.
- Issue a book for a duration from 1 to 90 days.
- Record due dates and return dates.
- Students can only request returns and view records associated with their own account.
- Administrators can review and manage borrowing records.

### Fines and Financial Status

- Overdue fines are calculated against borrowed and returned loans based on elapsed overdue time.
- Pending fine totals and fine status are visible in borrowing views.
- Administrators can mark a returned loan's pending fine as paid or cleared.
- Fine clearance is recorded in an append-only payment history rather than overwriting the loan's assessed fine.

### Dashboards, Reports and Audit

- Administrator dashboard with inventory, circulation and overdue KPIs.
- Inventory distribution and recent activity views.
- Operational reports for inventory, issued books, overdue books, circulation activity and member summaries.
- Role-aware report access and parameterized database queries.
- Audit Trail records account, catalog, circulation and administrative actions.
- Audit records display timestamp, operator, action and event details.

### Performance and Data Quality

- SQLite with WAL mode, transaction protection and targeted indexes.
- Atomic issue and return workflows for consistent copy counts and borrow records.
- Indexed catalog search and report aggregation implemented in the service layer.
- Automated tests run against an isolated temporary database.
- A separate benchmark script measures search, circulation, bulk import, reports, dashboard aggregation and indexed lookup operations.

## Documentation References

The following project documents provide the scope and architecture details preserved in this repository:

| Deliverable | Document Link | Description |
|---|---|---|
| **Software Requirements Specification** | [docs/SRS.md](docs/SRS.md) | Full 16-section SRS covering functional, non-functional, system, database, and Q02 performance requirements |
| **Project Scope Definition** | [docs/Scope_Definition.md](docs/Scope_Definition.md) | Comprehensive scope, boundaries, objectives and success criteria |
| **System Architecture Document** | [docs/System_Architecture.md](docs/System_Architecture.md) | Architecture specification for the desktop interface, service layer and database |
| **Architecture Flowchart (Mermaid)** | [architecture/library_management_architecture.mmd](architecture/library_management_architecture.mmd) | Editable Mermaid architecture flowchart |

---

## Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Programming language | Python 3 | Application logic, authentication, database access, desktop UI and tests. |
| Desktop GUI | Tkinter and CustomTkinter | Native desktop windows, forms, tables and role-based screens. Tkinter is the standard-library fallback. |
| Database | SQLite 3 | Local persistent storage, indexed catalog search, transactions and WAL journaling. |
| Password security | Python `hashlib` and `secrets` or secure random salt support | PBKDF2-HMAC-SHA256 password hashing and per-user salts. |
| Data and analytics | Pandas, NumPy | Data-frame and numerical support for reporting and analysis modules. |
| Statistical quality control | Matplotlib | Statistical control-chart generation. |
| Testing | Python `unittest` | Automated unit and integration tests using isolated temporary databases. |
| Package management | `pip` and `requirements.txt` | Installs the documented Python dependencies. |
| Source control | Git | Repository cloning and version control. |

The direct dependencies declared in `requirements.txt` are:

- `customtkinter>=5.2.0`
- `matplotlib>=3.8.0`
- `numpy>=1.26.0`
- `pandas>=2.2.0`

Tkinter and SQLite are used through Python or the operating system and are not separately installed from this file on every platform.

## System Requirements

### Software Requirements

- **Operating system:** Linux is the primary tested launcher environment. Tkinter-compatible desktop environments on Windows and macOS may also run the application with `python app.py`; this repository provides `run.sh` specifically for Linux and other POSIX shells.
- **Python:** Python 3.10 or newer. Use the Python interpreter that provides Tkinter.
- **Tkinter:** The system Python or selected virtual environment must include Tk support.
- **Git:** Required only to clone and manage the repository.
- **Packages:** Install the dependencies from `requirements.txt`.
- **Display:** A graphical desktop session is required for the GUI. On a headless or display-less session, the application may use its CLI fallback.

On Debian or Ubuntu Linux, if Tkinter is missing from the selected Python installation, it can usually be installed with:

```bash
sudo apt update
sudo apt install -y python3-tk
```

### Hardware Requirements

- **Minimum RAM:** 2 GB for a small local database and basic desktop use.
- **Recommended RAM:** 4 GB or more for smoother operation and when running Pandas, Matplotlib and the benchmark suite.
- **Processor:** A basic modern dual-core CPU is sufficient for normal library operations.
- **Storage:** At least 500 MB free for Python, the virtual environment, dependencies and local database files. Additional space will be needed for larger catalogs or report output.

These are practical desktop estimates, not enforced application limits.

---

## Performance Benchmarking

`benchmark.py` provides a local, synthetic performance workload. It creates a temporary database and does not use the application's normal `library.db` file.

```bash
python benchmark.py
```

The benchmark reports results for catalog search, issue and return transactions, bulk CSV ingestion, report generation, dashboard aggregation and indexed point lookup. Results vary with the host machine, Python build and available system resources; this README does not publish fixed benchmark values.

---

## Installation and Setup

### Linux and Other POSIX Systems

1. Clone the existing repository and enter the project directory:

```bash
git clone https://github.com/hridyanshjoshi780-svg/BBAT104_TQM_AU_24_6053.git
cd BBAT104_TQM_AU_24_6053
```

2. Check the Python version:

```bash
python3 --version
```

Use Python 3.10 or newer.

3. Create a virtual environment:

```bash
python3 -m venv .venv
```

4. Activate it:

```bash
source .venv/bin/activate
```

5. Install the project dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

6. Configure local development environment variables if needed:

```bash
cp .env.example .env
```

The template contains development values for `APP_ENV`, `ADMIN_PASSWORD` and `DATABASE_PATH`. Do not commit `.env`; it is excluded by `.gitignore`.

7. Prepare or initialize the SQLite database:

The application calls `init_db()` automatically before opening the GUI or CLI. No separate migration command is required for normal startup. To initialize explicitly:

```bash
python database.py
```

The database file defaults to `library.db` and is excluded from Git. On a fresh database, the application creates the required tables and demo accounts.

### Windows

The application uses Tkinter and can be run directly when the selected Python installation provides a Tk-enabled desktop environment:

```powershell
git clone https://github.com/hridyanshjoshi780-svg/BBAT104_TQM_AU_24_6053.git
cd BBAT104_TQM_AU_24_6053

py -3.10 -m venv .venv
.venv\Scripts\activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```

`run.sh` is a POSIX launcher and is not used on Windows.

## Running the Application

### Linux

Use the project launcher:

```bash
./run.sh
```

Or run the Python entry point directly:

```bash
.venv/bin/python app.py
```

When no graphical display is available or Tkinter is unavailable, `app.py` falls back to a terminal menu. Tkinter can be installed on Debian/Ubuntu with `sudo apt install -y python3-tk`.

### Windows

From the activated virtual environment:

```powershell
python app.py
```

## Demo Login Credentials

The following accounts are development/demo accounts. They should not be treated as secure production credentials.

| Role | Username | Password | Notes |
|---|---|---|---|
| Administrator | `admin` | `admin123` | Default Administrator in a development database. |
| Student | `student1` | `student123` | Demo Student account. |

For production initialization, set `APP_ENV=production` and provide a strong `ADMIN_PASSWORD` of at least 12 characters that is not `admin123`. The application rejects an unsafe production administrator password.

---

## Project Structure

```text
.
├── app.py                         # Tkinter/CustomTkinter desktop application entry point
├── auth.py                        # Authentication, registration and account approval
├── database.py                    # SQLite schema, migrations and initial data setup
├── library_service.py             # Catalog, circulation, fine and report operations
├── benchmark.py                   # Synthetic performance benchmark suite
├── sqc_analysis.py                # Statistical quality-control analysis utilities
├── test_app.py                    # unittest regression and integration tests
├── requirements.txt               # Direct Python dependencies
├── run.sh                         # Linux/POSIX launcher
├── library.db.bak                 # Backup database file kept in the repository
├── README.md                      # Project documentation
├── docs/
│   ├── SRS.md                     # Software requirements specification
│   └── Scope_Definition.md        # Project scope definition
├── docs/System_Architecture.md    # System architecture specification
└── architecture/
    └── library_management_architecture.mmd
```

### Important Files

- `app.py` builds the login, administrator and student desktop views and initializes the database at startup.
- `auth.py` handles password hashing, authentication, account registration, password reset and Default Administrator approval decisions.
- `database.py` creates tables, applies migrations and seeds a fresh development database.
- `library_service.py` contains role-checked catalog, member, borrowing, fine, report and audit operations.
- `benchmark.py` creates an isolated synthetic database and measures selected performance workloads.
- `sqc_analysis.py` contains statistical quality-control chart support.
- `test_app.py` contains the automated unittest suite.
- `run.sh` loads `.env` when present and starts `app.py` with `.venv/bin/python` when available.

## Testing and Performance

### Automated Tests

Run the unittest suite with the project virtual environment:

```bash
.venv/bin/python -m unittest test_app.py -v
```

On Windows:

```powershell
python -m unittest test_app.py -v
```

The suite currently contains 31 test methods. Tests cover authentication, role mismatch, registration and admin approval, password reset, book CRUD, indexed search, circulation and fine behavior, reporting, dashboard data, CSV import, production initialization, and security restrictions. Tests use an isolated temporary SQLite database.

### Performance Benchmark

```bash
python benchmark.py
```

The benchmark measures catalog search, issue/return transactions, bulk import throughput, report generation, dashboard aggregation and indexed lookup against a temporary synthetic dataset. It prints results for the host where it is run.

Repository: https://github.com/hridyanshjoshi780-svg/BBAT104_TQM_AU_24_6053