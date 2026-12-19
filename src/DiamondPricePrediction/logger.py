import os
import logging
from datetime import datetime 

LOG_FORMAT = "[%(asctime)s] %(lineno)d %(name)s - %(levelname)s - %(message)s"
LOG_FILE = f"{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}.log"

handlers = []
if not os.environ.get("VERCEL"):
    try:
        log_path = os.path.join(os.getcwd(), "logs")
        os.makedirs(log_path, exist_ok=True)
        LOG_FILEPATH = os.path.join(log_path, LOG_FILE)
        handlers.append(logging.FileHandler(LOG_FILEPATH))
    except OSError:
        # Read-only serverless filesystem: fall back to stream logging
        pass

if not handlers:
    handlers.append(logging.StreamHandler())

logging.basicConfig(level=logging.INFO, handlers=handlers, format=LOG_FORMAT)

if __name__ == "__main__":
    logging.info("This is a test log message")