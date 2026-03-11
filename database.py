

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3f2368fa3085499ebb9d8177ebaebc56-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyMTg2MTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkYzEwLWIwMDEtN2Y3YS1hYjAwLTUyMjM4OGJlOTViNSJdfSwicnciOnsibnMiOlsiMDE5Y2RjMTAtYjAwMS03ZjdhLWFiMDAtNTIyMzg4YmU5NWI1Il19fSwicmlkIjoiMmRlZGJiOGYtYTgwNS00OTgwLTg0N2QtZWJhMGIzOTM4M2FlIn0.IYEYlNYF9a_OoIArAeUy-dv9Vwj1d_6N1_HRWHl25-zUfdhoDgsEJ9shF1GSxJA7kKS_uX9M0fmF7XqtdlKdBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

