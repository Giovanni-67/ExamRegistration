"""Run the same fail-fast, disposable database checks as GitHub Actions."""
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent


def main():
    # Insist on an explicitly configured local test database; never read .env
    # or accept a hosted connection string, socket, or connection overrides.
    url = os.environ.get("TEST_DATABASE_URL", "")
    try:
        connection = urlsplit(url)
        valid = (
            connection.scheme in ("postgresql", "postgres")
            and connection.hostname in ("127.0.0.1", "::1")
            and connection.port is not None
            and bool(connection.username and connection.password)
            and connection.path == "/examreg_test"
            and not connection.query
            and not connection.fragment
        )
    except ValueError:
        valid = False
    if not valid:
        raise SystemExit(
            "Full verification requires TEST_DATABASE_URL for a disposable local "
            "PostgreSQL database named examreg_test (explicit credentials and port). "
            "Never use a production database."
        )

    # Ignore libpq environment defaults and app configuration in verification.
    env = {key: value for key, value in os.environ.items()
           if not key.upper().startswith("PG")
           and key.upper() not in {"DATABASE_URL", "SECRET_KEY", "APP_ENV"}}
    for args in (
        [sys.executable, "-m", "pip", "check"],
        [sys.executable, "-m", "compileall", "-q", "app.py", "demo.py", "serve.py", "tests"],
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        ["git", "diff", "--check"],
    ):
        subprocess.run(args, cwd=ROOT, env=env, check=True)


if __name__ == "__main__":
    main()
