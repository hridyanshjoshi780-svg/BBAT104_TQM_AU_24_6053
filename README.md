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

## BBAT104: Fundamentals of Total Quality Management

### Course Project 2026 to 2027 &bull; Review 2 Milestone

---

## Student Information

| Field | Details |
|---|---|
| **Roll Number** | 31 |
| **Baseline Software System** | Library Management System |
| **Assigned Quality Goal** | Q02 Improve Performance |
| **Core TQM Objective** | Optimize issue and return flow and catalog search speed |
| **Academic Session** | 2026 to 2027 |
| **Course** | BBAT104 Fundamentals of Total Quality Management |
| **Milestone** | Review 2: Full Implementation, Testing & Deployment Preparation |

---

## Review 2 Deliverables & Feature Status

| Mandatory Feature / Requirement | Category | Implementation & Evidence | Status |
|---|---|---|---|
| **1. Fast Search** | Q02 Feature 1 | SQLite FTS5 trigram index for case-insensitive substring searches of 3+ characters, with a short-query fallback; category filtering uses a B-Tree index. `EXPLAIN QUERY PLAN` confirms indexed execution. Mean latency: **2.14 ms** (Target: &le; 50 ms). | **PASS** |
| **2. Optimized Reports** | Q02 Feature 2 | 5 management reports (Inventory Distribution, Currently Issued, Overdue Books, Circulation Activity, Member Summary) with SQL aggregation and CSV export. Mean generation time: **9.27 ms** (Target: &le; 200 ms). | **PASS** |
| **3. Centralized Dashboard** | Q02 Feature 3 | Reusable service-layer aggregation for operational KPIs, category distribution, activity, and student loan/fine summaries. Mean aggregation time: **2.08 ms** (Target: &le; 100 ms). | **PASS** |
| **4. Bulk CSV Import** | Q02 Feature 4 | Batch ingestion with strict headers, positive-copy validation, BOM support, duplicate skipping, row/file limits, and atomic `executemany`. Throughput: **16,218.3 records/sec** (Target: &ge; 1,000 rec/sec). | **PASS** |
| **5. Efficient Database Queries** | Q02 Feature 5 | Parameterized queries, selective projections, seven B-Tree indexes, WAL mode, and indexed substring search. Single-record lookup mean: **0.004 ms** (Target: &le; 10 ms). | **PASS** |
| **Book & Catalog CRUD** | Core System | Add book, view details, update metadata/stock, delete/archive with active loan protection safeguards. | **PASS** |
| **Member Management CRUD** | Core System | Register members, edit profiles, role assignment (`admin`/`student`), safe deletion restricted if active loans exist. | **PASS** |
| **Atomic Issue & Return** | Core Workflow | Single-step ACID transaction (`BEGIN IMMEDIATE`), concurrency race protection, bounded 1–90 day loan duration, and consistent overdue fine estimates. Mean latency: **0.91 ms** (Target: &le; 50 ms). | **PASS** |
| **Desktop Interface** | Usability | Existing Tkinter / CustomTkinter entry point for local library operations. | **AVAILABLE** |
| **Automated Testing Suite** | QA Engineering | 30 core unit and integration tests run against an isolated temporary database. | **PASS** |

**Data model notes:** Student lookup uses the existing username/member identifier because the schema has no separate roll-number field. Fine payment status and audit operator roles are not stored; dashboard outstanding fines therefore estimate active overdue loans, and audit filters cover only the persisted timestamp, operator, and event type.

---

## Preserved Review 1 Documentation

All official Review 1 deliverables are preserved and synchronized with the Review 2 implementation:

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

## Quantitative Performance Benchmark Results

Evaluated against a synthetic dataset of **3,000 catalog books, 300 registered members, and 1,000 circulation transactions** using `python benchmark.py`:

| Performance Metric | SRS Target Benchmark | Measured Result (Mean) | 95th Percentile | Evaluation Status |
|---|---|---|---|---|
| **1. Fast Catalog Search Latency** | &le; 50.0 ms | **2.14 ms** | 4.08 ms | **PASS** |
| **2. Issue / Return Transaction** | &le; 50.0 ms | **0.91 ms** | 1.02 ms | **PASS** |
| **3. Bulk CSV Ingestion Throughput** | &ge; 1,000 records/sec | **16,218.3 rec/s** | 123.3 ms total | **PASS** |
| **4. Optimized Reports Generation** | &le; 200.0 ms | **9.27 ms** | 11.65 ms | **PASS** |
| **5. Dashboard Metric Aggregation** | &le; 100.0 ms | **2.08 ms** | 3.01 ms | **PASS** |
| **6. B-Tree Indexed Point Lookup** | &le; 10.0 ms | **0.004 ms** | 0.005 ms | **PASS** |

*All six local benchmark measurements meet the stated targets. Results may vary by host and dataset size.*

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

## Testing & Verification

### 1. Run Automated Test Suite
The automated test suite runs against an isolated temporary SQLite database, guaranteeing zero interference with persistent data:
```bash
python -m unittest test_app.py -v
```
**Results:** `Ran 30 tests &bull; OK`

### 2. Run Quantitative Performance Benchmark
```bash
python benchmark.py
```
Measures and prints latency distributions across Search, Circulation, Bulk Ingestion, Reports, and Dashboard.


---




---

## Total Quality Management (TQM) Implementation

The project applies foundational TQM principles:
- **PDCA Cycle:** Plan (SRS and architecture targets), Do (atomic circulation, indexed search, vectorized reports), Check (benchmark suite, unit tests, SQC control charts), Act (refining database indexes and error handlers).
- **Process Centric Approach:** Modeled via SIPOC process maps and Critical-to-Quality (CTQ) trees.
- **Risk Mitigation:** Failure Mode and Effects Analysis (FMEA) for race conditions, inventory counter discrepancies, and duplicate records.
- **Statistical Quality Control (SQC):** Individual X-Charts with UCL, Mean, and LCL tracking catalog query response stability over time.