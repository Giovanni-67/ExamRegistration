# Student sign-up

## Sub-features
Student identifiers and authentication in app.py.

## How to get to it (user POV)
Submit /signup with the fictional student fixture and try /login with the wrong password.

## Driving it with Flask test client
tests/test_postgresql.py test_student_signup_and_invalid_login checks the stored identifier including leading zeros and the invalid credentials message.

## Gotchas
HTTP and database proof only. Never use a real student.
