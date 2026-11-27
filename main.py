from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import FastAPI, Depends, HTTPException
from pwdlib import PasswordHash
from pydantic import BaseModel, EmailStr, Field, model_validator
import secrets
import uuid
from datetime import datetime, timezone, timedelta
import hashlib
from sqlalchemy import Column, String, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from router import router

app = FastAPI(
    title="MY AI Chatbot API",
    description="CHATBOT API in FastAPI"
)

app.include_router(router)
