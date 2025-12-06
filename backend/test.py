from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg://postgres:postgres123@localhost:5500/socialmedia"
)

with engine.connect() as conn:
    from sqlalchemy import text
    result = conn.execute(text("SELECT datname FROM pg_database;"))
    print(result.fetchall())
