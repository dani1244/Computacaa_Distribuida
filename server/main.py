"""Impenetrable Server - Modernized Version"""

import secrets
import string
import time
import random
import logging
from datetime import datetime, timedelta
from pathlib import Path

from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import StreamingResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from typing import Annotated

import uvicorn

from const import (
    BANNED_TIME,
    COOLDOWN_TIME,
    NEW_PENALTY,
    MIN_VALIDATE,
    MAX_VALIDATE,
    MIN_TRIES,
    MAX_TRIES,
    PASSWORD_SIZE,
)

# Logging Configuration
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s %(asctime)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("server")

# FastAPI App Setup
app = FastAPI()
security = HTTPBasic()

# In-memory tracking
monitored: dict[str, tuple[int, datetime]] = {}
banned: dict[str, datetime] = {}

# Password Generation
def generate_password(length: int = 4) -> str:
    characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(characters) for _ in range(length))

PASSWORD = generate_password(PASSWORD_SIZE)
logger.debug("Generated Password: %s", PASSWORD)


# Authentication Dependency
def authenticate(
    credentials: Annotated[HTTPBasicCredentials, Depends(security)],
    request: Request,
) -> str:
    client_ip = request.client.host
    current_time = datetime.now()

    tries, last_seen = monitored.get(client_ip, (0, current_time))

    # Banned check
    if client_ip in banned:
        banned_until = banned[client_ip] + timedelta(milliseconds=BANNED_TIME)
        if current_time < banned_until:
            logger.debug("Access denied. %s is currently banned.", client_ip)
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                headers={"WWW-Authenticate": "Basic"},
            )
        else:
            logger.debug("Unbanning %s", client_ip)
            del banned[client_ip]
            tries = 0

    # Cooldown check
    if current_time > last_seen + timedelta(milliseconds=COOLDOWN_TIME):
        logger.debug("Cooldown expired for %s", client_ip)
        time.sleep(NEW_PENALTY / 1000)
        tries = 0
    else:
        tries += 1
        logger.debug("Try #%d from %s", tries, client_ip)

    monitored[client_ip] = (tries, current_time)

    if tries >= random.randint(MIN_TRIES, MAX_TRIES):
        banned[client_ip] = current_time
        logger.debug("Banning %s after too many tries", client_ip)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            headers={"WWW-Authenticate": "Basic"},
        )

    # Credential check
    is_valid_user = secrets.compare_digest(credentials.username, "root")
    is_valid_pass = secrets.compare_digest(credentials.password, PASSWORD)
    print("current password: ", PASSWORD)

    if not (is_valid_user and is_valid_pass):
        time.sleep(random.uniform(MIN_VALIDATE, MAX_VALIDATE) / 1000)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            headers={"WWW-Authenticate": "Basic"},
        )

    return credentials.password


@app.get("/", response_class=StreamingResponse)
def read_protected_file(password: Annotated[str, Depends(authenticate)]):
    file_path = Path("success.jpg")
    if not file_path.is_file():
        raise HTTPException(status_code=404, detail="File not found")

    return StreamingResponse(file_path.open("rb"), media_type="image/jpeg")



