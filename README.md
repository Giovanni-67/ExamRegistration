# Exam Registration

**One place to schedule an exam and manage the appointments that follow.**

Exam Registration is a web application that connects students looking for available exam appointments with faculty responsible for scheduling and managing exam sessions. I originally developed the project for a Systems Analysis & Design course in Fall 2025 and later rebuilt its database layer around PostgreSQL.

## Why I built it

Exam scheduling is a coordination problem: students need accurate availability and faculty need to know who is registered for each session. A booking system has to do more than display a calendar. It must keep registrations consistent when multiple students act at the same time, enforce capacity limits, and preserve a useful history of previous appointments.

## How it works

| Student | Faculty |
| --- | --- |
| Browse upcoming exam sessions and available seats | Create exam sessions with dates, locations, proctors, duration, and capacity |
| Book an appointment and receive confirmation | View scheduled sessions and registration summaries |
| Cancel or rebook an appointment and review history | Use the faculty calendar to manage upcoming sessions |

For example, a faculty member schedules a 12-seat math exam. A student selects it, books an available seat, and sees the appointment in their dashboard. If the student cancels, the seat becomes available again while the registration remains in their history. The same student can rebook if there is still space.

## Technical design

Flask handles requests and role-based access. Jinja templates render the student and faculty dashboards, while PostgreSQL stores users, exams, locations, sessions, and registrations as related tables.

One of the main engineering challenges is preventing race conditions during booking. Suppose two students try to book the last available seat at the same time. Checking the number of seats before inserting a registration is not enough: both requests could see the same empty seat.

The booking handler resolves this conflict directly in PostgreSQL:

1. Start a transaction and lock the student's row using `SELECT ... FOR UPDATE`. Concurrent requests from that student cannot bypass the three-upcoming-appointment limit.
2. Lock the selected exam session and recheck its availability, after any earlier booking transaction completes.
3. Insert the registration or restore a canceled registration using `ON CONFLICT (user_id, session_id) DO UPDATE`. A database-level unique constraint prevents duplicate registrations.
4. Commit before showing the booking confirmation. If a database operation fails, roll back the transaction.

The database also enforces relationships with foreign keys and requires positive session capacities and durations. See [`schema.sql`](schema.sql) and the booking handler in [`app.py`](app.py).

### A separate demo workspace

The local demo creates fictional student and faculty accounts in a dedicated PostgreSQL schema. Visitors can switch roles, create sessions, book appointments, reset their sample data, or exit without registering with personal information. The role views share the same workspace, so a session created in the faculty view can be booked from the student view. See [`demo.py`](demo.py).

## Technology stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Flask |
| Database | PostgreSQL, psycopg |
| Frontend | Jinja, HTML, CSS, JavaScript |
| Testing | Python unittest, PostgreSQL integration tests |

## Run locally

Use Python 3.12 and PostgreSQL 16 or newer. Clone the repository, create a virtual environment, and install the dependencies:

```sh
git clone https://github.com/Giovanni-67/ExamRegistration.git
cd ExamRegistration
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Create an empty PostgreSQL database named `examregdb`. Copy `.env.example` to `.env`, set the local `DATABASE_URL`, and generate a private session key using `python -c "import secrets; print(secrets.token_hex(32))"`. Put that value in `SECRET_KEY` and keep `.env` local.

```sh
flask --app app init-db
python app.py
```

Open the local URL printed by Flask. To explore the demo, set `DEMO_ENABLED=true` in `.env`, restart the app, and choose **Try Student Demo** or **Try Faculty Demo**. The project currently offers a local demo rather than a hosted public instance.

For detailed configuration, demo behavior, deployment options, migration, and testing instructions, see the [development guide](docs/development.md).
