import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BROKER_HOST = os.getenv("MQTT_HOST", "0.0.0.0")
BROKER_PORT = int(os.getenv("MQTT_PORT", "1883"))

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

PASSWD_FILE = Path(os.getenv("MQTT_PASSWD_FILE", "passwd")).resolve()


def build_broker_config() -> dict:
    listeners: dict = {
        "default": {
            "type": "tcp",
            "bind": f"{BROKER_HOST}:{BROKER_PORT}",
        }
    }

    return {
        "listeners": listeners,
        "plugins": {
            "amqtt.plugins.authentication.AnonymousAuthPlugin": {"allow_anonymous": False},
            "amqtt.plugins.authentication.FileAuthPlugin": {"password_file": str(PASSWD_FILE)},
        },
    }
