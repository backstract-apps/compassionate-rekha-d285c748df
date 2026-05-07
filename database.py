

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-344a0c95029848c393196c0e762529b7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgxNDUzMzgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwMWI4LTllMDEtNzM2OS1hMjJmLTcyOTFmZTkxNTE2YSJdfSwicnciOnsibnMiOlsiMDE5ZTAxYjgtOWUwMS03MzY5LWEyMmYtNzI5MWZlOTE1MTZhIl19fSwicmlkIjoiMmI3OTMzYTktZDJhOS00ZmMwLTkyZDMtNWQwZWNlOWFkNjdiIn0.Lr3IseQa5xpnud974oGrZ05bYDsZ420Ja8oBSgb4iK_8yOoXsOlEFTE4AcxMsVNyhb4pCSUX4yJMW1mK9sklDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

