"""Offline-only QA runner for an isolated checkout; never use production data."""
import argparse
import os
import re
import secrets
import socket
import sys
import tempfile
from importlib.metadata import distributions
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def normalized(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def deny(*args, **kwargs):
    raise OSError("QA Python external connection blocked")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=("sqlite", "postgresql"), required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    require(not (root / ".env").exists(), "QA refuses a checkout containing .env")
    require(sys.version_info[:3] == (3, 14, 5), "QA requires the validated Python 3.14.5")
    require(sys.prefix != sys.base_prefix, "QA requires a dedicated virtual environment")
    lock = {}
    for line in (root / "requirements-lock.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            name, version = line.split("==", 1)
            lock[normalized(name)] = version
    actual = {normalized(d.metadata["Name"]): d.version for d in distributions()
              if d.metadata.get("Name")}
    require(len(lock) == 21 and all(actual.get(n) == v for n, v in lock.items())
            and set(actual) - set(lock) == {"pip"}, "QA dependency lock mismatch")
    print("[PASS] Exact 21-package lock and Python 3.14.5", flush=True)

    pg = {}
    if args.backend == "postgresql":
        pg = {name: os.environ.get("PIZZASHOP_QA_PG_" + name, "")
              for name in ("PORT", "PASSWORD", "DB", "TEST_DB", "USER")}
        require(pg["PORT"].isdecimal() and 1 <= int(pg["PORT"]) <= 65535, "Invalid QA PostgreSQL port")
        require(re.fullmatch(r"pizzaqa_[a-z0-9_]{1,30}", pg["DB"]) is not None
                and pg["TEST_DB"] == "test_" + pg["DB"] and pg["USER"] == pg["DB"]
                and len(pg["PASSWORD"]) >= 20, "Invalid dedicated QA database identity")

    with tempfile.TemporaryDirectory(prefix="PizzaShop_CI_") as folder:
        runtime = Path(folder)
        # Discard all environment-provided service credentials and Django settings.
        keep = {key: value for key, value in os.environ.items() if key.upper() in {
            "SYSTEMROOT", "WINDIR", "COMSPEC", "SYSTEMDRIVE", "PATHEXT", "PATH",
            "LANG", "LC_ALL",
        }}
        os.environ.clear()
        os.environ.update(keep)
        os.environ.update({"HOME": str(runtime), "USERPROFILE": str(runtime),
                           "TEMP": str(runtime), "TMP": str(runtime), "TMPDIR": str(runtime),
                           "DJANGO_SETTINGS_MODULE": "pizzashop.settings_qa",
                           "STRIPE_SECRET_KEY": "sk_test_FAKE_COMMERCIAL_QA",
                           "STRIPE_PUBLISHABLE_KEY": "pk_test_FAKE_COMMERCIAL_QA",
                           "STRIPE_WEBHOOK_SECRET": "whsec_FAKE_COMMERCIAL_QA"})
        os.chdir(root)
        sys.path.insert(0, str(root))
        socket.socket.connect = deny
        socket.socket.connect_ex = deny
        socket.socket.sendto = deny
        socket.create_connection = deny
        socket.getaddrinfo = deny
        import psycopg
        from psycopg.conninfo import conninfo_to_dict

        original_connect = psycopg.Connection.connect

        def guarded_connect(conninfo="", **kwargs):
            if args.backend != "postgresql":
                raise RuntimeError("QA non-SQLite database connection blocked")
            non_conninfo = {"autocommit", "prepare_threshold", "context",
                            "row_factory", "cursor_factory"}
            params = conninfo_to_dict(conninfo, **{
                k: v for k, v in kwargs.items() if k not in non_conninfo
            })
            if not (
                params.get("host") == "127.0.0.1"
                and params.get("hostaddr") == "127.0.0.1"
                and str(params.get("port")) == pg["PORT"]
                and params.get("dbname") in {pg["DB"], pg["TEST_DB"], "postgres"}
                and params.get("user") == pg["USER"]
                and params.get("password") == pg["PASSWORD"]
                and params.get("sslmode") == "disable"
                and not params.get("service") and not params.get("passfile")
            ):
                raise RuntimeError("QA PostgreSQL connection outside approved target blocked")
            return original_connect(conninfo, **kwargs)

        psycopg.connect = guarded_connect
        psycopg.Connection.connect = classmethod(
            lambda cls, conninfo="", **kwargs: guarded_connect(conninfo, **kwargs))
        psycopg.AsyncConnection.connect = classmethod(deny)
        try:
            psycopg.connect(host="192.0.2.1", dbname="forbidden")
        except RuntimeError:
            print("[PASS] Other PostgreSQL connections rejected", flush=True)
        else:
            raise RuntimeError("QA database guard test failed")

        import django
        from django.conf import settings
        settings.SECRET_KEY = secrets.token_urlsafe(64)
        if args.backend == "sqlite":
            settings.DATABASES = {"default": {
                "ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:",
                "TEST": {"NAME": ":memory:"},
            }}
        else:
            settings.DATABASES = {"default": {
                "ENGINE": "django.db.backends.postgresql",
                "NAME": pg["DB"], "USER": pg["USER"], "PASSWORD": pg["PASSWORD"],
                "HOST": "127.0.0.1", "PORT": pg["PORT"], "CONN_MAX_AGE": 0,
                "OPTIONS": {"sslmode": "disable", "connect_timeout": 5,
                            "hostaddr": "127.0.0.1",
                            "options": "-c statement_timeout=60000 -c lock_timeout=15000"},
                "TEST": {"NAME": pg["TEST_DB"]},
            }}
        settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
        settings.MEDIA_ROOT = str(runtime / "media")
        settings.EMAIL_FILE_PATH = str(runtime / "email")
        settings.STATIC_ROOT = str(runtime / "static")
        settings.CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
        settings.CART_REMINDER_SCHEDULER_ENABLED = False
        settings.STRIPE_SECRET_KEY = "sk_test_FAKE_COMMERCIAL_QA"
        settings.STRIPE_PUBLISHABLE_KEY = "pk_test_FAKE_COMMERCIAL_QA"
        settings.STRIPE_WEBHOOK_SECRET = "whsec_FAKE_COMMERCIAL_QA"
        settings.STRIPE_PAYMENT_MODE = "test"

        django.setup()
        from django.core.management import call_command
        from django.db import connection, connections
        from django.test.runner import DiscoverRunner

        require(connection.vendor == args.backend, "Unexpected test database backend")
        if args.backend == "postgresql":
            with connection.cursor() as cursor:
                cursor.execute("SELECT current_database(), current_user, current_setting('server_version_num')")
                db_name, db_user, version_num = cursor.fetchone()
            require(db_name == pg["DB"] and db_user == pg["USER"]
                    and 170000 <= int(version_num) < 180000, "Unexpected QA PostgreSQL identity")
        print("[PASS] Dedicated QA database; in-memory email; fake Stripe; scheduler disabled", flush=True)
        print("[PASS] Python socket and Psycopg public connection guards", flush=True)
        call_command("makemigrations", check=True, dry_run=True, verbosity=1)
        print("[PASS] Migration model consistency", flush=True)
        connections.close_all()

        class Runner(DiscoverRunner):
            result = None

            def run_suite(self, suite, **kwargs):
                self.result = super().run_suite(suite, **kwargs)
                return self.result

        labels = ["accounts", "cart", "order", "product", "contact"]
        if args.backend == "postgresql":
            labels.append("order.qa_postgresql")
        expected = 99 if args.backend == "postgresql" else 95
        runner = Runner(verbosity=2, interactive=False, keepdb=False, parallel=1)
        failures = runner.run_tests(labels)
        result = runner.result
        require(result is not None, "QA test runner returned no result")
        print("CI_BACKEND =", args.backend, flush=True)
        print("TESTS_RUN =", result.testsRun, flush=True)
        print("FAILURES =", len(result.failures), flush=True)
        print("ERRORS =", len(result.errors), flush=True)
        print("SKIPPED =", len(result.skipped), flush=True)
        print("EXPECTED_FAILURES =", len(result.expectedFailures), flush=True)
        print("UNEXPECTED_SUCCESSES =", len(result.unexpectedSuccesses), flush=True)
        passed = (failures == 0 and result.testsRun == expected and not result.skipped
                  and not result.expectedFailures and not result.unexpectedSuccesses)
        connections.close_all()
        print(f"CI_{args.backend.upper()}_RESULT = {'PASS' if passed else 'REVIEW_REQUIRED'}", flush=True)
        return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
