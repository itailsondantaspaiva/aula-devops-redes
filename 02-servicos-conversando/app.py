import os
import socket

from flask import Flask
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest
from redis import Redis

app = Flask(__name__)
redis = Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)
visits_total = Counter("app_visitas_total", "Total de visitas na pagina inicial")


@app.get("/")
def index():
    visits_total.inc()
    count = redis.incr("visitas")
    container = socket.gethostname()
    return f"Ola, turma de Redes! Esta pagina foi vista {count} vezes. Respondido pelo container {container}\n"


@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}
