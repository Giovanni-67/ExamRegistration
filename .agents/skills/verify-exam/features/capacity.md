# Full sessions

## Sub-features
Capacity checks in app.py.

## How to get to it (user POV)
Fill the single seat, then try booking as a second student with and without a canceled row.

## Driving it with Flask test client
tests/test_postgresql.py test_full_session_rejects_new_and_restored_bookings checks the filled message, one active booking and the preserved cancellation.

## Gotchas
The fixture seeds the canceled row. This case alone does not prove concurrent behavior.
