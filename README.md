# Exam Registration

A web-based exam scheduling application, originally developed for a Systems Analysis & Design course. Students manage exam appointments while faculty create sessions and track registrations. The application uses Flask and PostgreSQL with server-rendered HTML and CSS.

## Features

- **Students:** browse upcoming exam sessions, book available appointments, cancel or rebook, and view appointment history.
- **Faculty:** create exam sessions with dates, locations, proctors, durations, and capacities; view scheduled sessions and registration summaries.
- **PostgreSQL:** relational tables, foreign keys, unique registrations, and transactions with row-level locks prevent duplicate bookings, overbooking, and simultaneous requests from exceeding a student's three-appointment limit.
- **Local demo:** try both roles with fictional records in a separate PostgreSQL workspace; switch roles, reset, or exit without creating an account.

## Tech stack

Python 3.12 · Flask · PostgreSQL · psycopg · Jinja/HTML/CSS · JavaScript

## Run locally

With Python 3.12 and PostgreSQL 16+, create an empty PostgreSQL database named `examregdb`.

```sh
python -m venv .venv
# Activate on macOS/Linux: source .venv/bin/activate
# Activate on Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env`, supply your local `DATABASE_URL`, and generate a session signing key:

```sh
python -c "import secrets; print(secrets.token_hex(32))"
```

Store the generated value as `SECRET_KEY` in `.env`. Keep `.env` local. Then run:

```sh
flask --app app init-db
python app.py
```

Open the local URL printed by Flask. For the demo, set `DEMO_ENABLED=true` in `.env` and restart the app; choose **Try Student Demo** or **Try Faculty Demo**.

## Testing

`python verify.py` runs unit and integration tests for authentication, role access, booking and cancellation, concurrent capacity limits, rollback, and demo isolation. Configure `TEST_DATABASE_URL` for a separate local PostgreSQL test database (`examreg_test`) first. GitHub Actions runs verification with PostgreSQL 16.

See [Development and deployment](docs/development.md) for detailed setup, configuration, demo lifecycle, hosting, database migration, and test commands.
