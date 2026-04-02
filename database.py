

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-62a2b41cc65443479d05527531d2321e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMjMzOTIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZDk5LTQwMDEtNzlmZC1hNzMzLTEzMTBlY2Y3NjNjMCJdfSwicnciOnsibnMiOlsiMDE5ZDRkOTktNDAwMS03OWZkLWE3MzMtMTMxMGVjZjc2M2MwIl19fSwicmlkIjoiOTMwMTIyM2EtMTZiNi00OTg0LTk1NmQtZDdjOTNkMDFlOGFiIn0._YbsYwrGbiW17nC4Um4w9Jrd3QIx8RLKXTGjAuYdeQjbEBZE7y-wDow_oK1gUnAtob5-RKxSSnLCQ4w33ljzCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

