import argparse
from datetime import datetime
from sqlalchemy import text
from app.db.base import engine, Base

# Load model modules so SQLAlchemy metadata includes them
from app.db.models import customer, job  # noqa: F401

MIGRATION_TABLE = "schema_migrations"
MIGRATIONS = [
    {"version": 1, "name": "initial_schema"}
]


def ensure_migration_table(conn):
    conn.execute(text(
        f"""
        CREATE TABLE IF NOT EXISTS {MIGRATION_TABLE} (
            version INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            applied_at TEXT NOT NULL
        )
        """
    ))


def get_applied_versions(conn):
    result = conn.execute(text(f"SELECT version FROM {MIGRATION_TABLE}"))
    return {row[0] for row in result.fetchall()}


def record_migration(conn, version, name):
    conn.execute(text(
        f"INSERT INTO {MIGRATION_TABLE} (version, name, applied_at)"
        f" VALUES (:version, :name, :applied_at)"
    ), {
        "version": version,
        "name": name,
        "applied_at": datetime.utcnow().isoformat()
    })


def apply_initial_schema(conn):
    Base.metadata.create_all(bind=conn)


def upgrade():
    with engine.begin() as conn:
        ensure_migration_table(conn)
        applied_versions = get_applied_versions(conn)

        for migration in MIGRATIONS:
            if migration["version"] not in applied_versions:
                if migration["version"] == 1:
                    apply_initial_schema(conn)
                record_migration(conn, migration["version"], migration["name"])
                print(f"Applied migration {migration['version']}: {migration['name']}")

        if all(m["version"] in applied_versions for m in MIGRATIONS):
            print("No pending migrations.")


def status():
    with engine.connect() as conn:
        ensure_migration_table(conn)
        applied_versions = get_applied_versions(conn)
        print("Applied migrations:")
        for migration in MIGRATIONS:
            status = "applied" if migration["version"] in applied_versions else "pending"
            print(f"- {migration['version']} {migration['name']}: {status}")


def main():
    parser = argparse.ArgumentParser(description="Run database migrations")
    parser.add_argument("command", nargs="?", choices=["upgrade", "status"], default="upgrade")
    args = parser.parse_args()

    if args.command == "upgrade":
        upgrade()
    elif args.command == "status":
        status()


if __name__ == "__main__":
    main()
