from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import List
import string
from itertools import product

app = FastAPI()

registered_slaves: List[str] = []
password_found: str | None = None
charset = string.ascii_lowercase + string.digits
prefix_generator = (''.join(p) for p in product(charset, repeat=1))  # pode aumentar depois


class Result(BaseModel):
    slave_id: str
    password: str

class Slave(BaseModel):
    slave_id: str


@app.post("/register")
def register_slave(slave: Slave, request: Request):
    ip = request.client.host
    if ip not in registered_slaves:
        registered_slaves.append(ip)
        print(f"[INFO] Slave registrado: {ip} - {slave.slave_id}")
    return {"status": "registered", "ip": ip}


@app.get("/task")
def get_task():
    if password_found:
        return {"status": "finished"}

    try:
        prefix = next(prefix_generator)
        return {"batch_prefix": prefix}
    except StopIteration:
        return {"status": "no_more_tasks"}


@app.post("/result")
def receive_result(data: Result):
    global password_found
    if not password_found:
        password_found = data.password
        print(f"[SUCCESS] Slave {data.slave_id} encontrou a senha: {password_found}")
    return {"status": "ok", "password": password_found}


@app.get("/status")
def status():
    return {
        "slaves": registered_slaves,
        "found": password_found
    }
