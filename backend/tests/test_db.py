from sqlalchemy.pool import NullPool

from app.db import engine


def test_database_engine_uses_null_pool_for_serverless_runtime() -> None:
    assert isinstance(engine.pool, NullPool)
