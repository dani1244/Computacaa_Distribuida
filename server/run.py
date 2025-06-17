import socket
import logging
import uvicorn

# Logging Configuration
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s %(asctime)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("runner")

# Entry point
if __name__ == "__main__":
    try:
        ip = socket.gethostbyname(socket.gethostname())
        logger.info("Starting server at IP: %s", ip)
    except socket.gaierror:
        logger.warning("Unable to determine IP address")

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)