# Cancel and rebook

## Sub-features
Registration lifecycle in app.py.

## How to get to it (user POV)
Book a fixture session, inspect confirmation, cancel, check history and book again.

## Driving it with Flask test client
tests/test_postgresql.py test_booking_dashboard_cancel_history_and_rebook requires Canceled in history and one restored row after rebooking.

## Gotchas
A successful redirect alone cannot prove persistence.
