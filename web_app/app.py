import logging
import time
import random

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler("/logs/app.log"), logging.StreamHandler()]
)

messages = ["User logged in", "Data processed", "Connection reset", "Database timeout", "Payment success"]

while True:
    level = random.choice(["INFO", "INFO", "ERROR"])
    msg = random.choice(messages)
    if level == "INFO":
        logging.info(msg)
    else:
        logging.error(f"CRITICAL FAILURE: {msg}")
    time.sleep(5)
