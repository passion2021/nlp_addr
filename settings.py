import os

BASE_URL = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_URL, "logs")
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)
