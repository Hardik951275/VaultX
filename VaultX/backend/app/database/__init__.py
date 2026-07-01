"""
Database initialization.

This module is responsible for creating all database tables
during development. In production, Alembic migrations should
be used instead.
"""

from sqlalchemy.orm import Session

from app.database.session import Base, engine


def create_database() -> None:
    """
    Create all database tables.
    """
    Base.metadata.create_all(bind=engine)


def init_db(db: Session) -> None:
    """
    Initialize the database.

    Reserved for:
    - Creating default admin user
    - Seeding default roles
    - Creating default settings
    """
    pass