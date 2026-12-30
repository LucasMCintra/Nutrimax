import pytest

from app.core.config import Settings


@pytest.fixture(autouse=True)
def isolate_database_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in (
        "DATABASE_URL",
        "POSTGRES_URL_NON_POOLING",
        "POSTGRES_URL",
        "POSTGRES_PRISMA_URL",
    ):
        monkeypatch.delenv(name, raising=False)


def test_settings_strips_quotes_from_database_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv(
        "DATABASE_URL",
        '"postgresql://user:password@db.example.com:5432/nutrimax"',
    )

    settings = Settings(_env_file=None)

    assert (
        str(settings.database_url)
        == "postgresql://user:password@db.example.com:5432/nutrimax"
    )


def test_settings_accepts_vercel_postgres_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(
        "POSTGRES_URL", "postgres://user:password@db.example.com:5432/nutrimax"
    )

    settings = Settings(_env_file=None)

    assert (
        str(settings.database_url)
        == "postgresql://user:password@db.example.com:5432/nutrimax"
    )


def test_settings_accepts_vercel_prisma_postgres_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv(
        "POSTGRES_PRISMA_URL",
        "postgres://user:password@db.example.com:5432/nutrimax?pgbouncer=true&sslmode=require&connect_timeout=15",
    )

    settings = Settings(_env_file=None)

    assert str(settings.database_url) == (
        "postgresql://user:password@db.example.com:5432/nutrimax"
        "?connect_timeout=15&sslmode=require"
    )


def test_settings_accepts_vercel_non_pooling_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv(
        "POSTGRES_URL_NON_POOLING",
        "postgres://user:password@db.example.com:5432/nutrimax",
    )

    settings = Settings(_env_file=None)

    assert str(settings.database_url).endswith("/nutrimax")


def test_settings_prefers_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(
        "DATABASE_URL", "postgresql://user:password@db.example.com:5432/primary"
    )
    monkeypatch.setenv(
        "POSTGRES_URL", "postgresql://user:password@db.example.com:5432/fallback"
    )

    settings = Settings(_env_file=None)

    assert str(settings.database_url).endswith("/primary")
