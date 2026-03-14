# 🌩️ MQTT Server

A lightweight **asynchronous MQTT broker** in Python powered by [aMQTT](https://amqtt.readthedocs.io/).

---

## 🐳 Docker

### 1. Build and start the container

```bash
docker compose up -d
```

### 2. Enter the container

```bash
docker exec -it mqtt-server-mqtt-1 bash
```

### 3. Create the passwd file and add a user

Inside the container, run:

```bash
./add_user.sh admin mysecretpassword
```

The `passwd` file will be created automatically if it doesn't exist.

> You can add as many users as needed by running `add_user.sh` again with different credentials.

### 4. Restart the container

The broker loads users only on startup. After adding a user, exit the container and restart:

```bash
docker compose restart mqtt
```

> **Every time you add a new user, you must restart the container.**

The broker will be available at `localhost:1883`.

---

### Troubleshooting: "The connection was lost"

This error usually means the broker rejected the connection due to authentication failure — most commonly because the `passwd` file doesn't exist or has no users.

**Fix:**

```bash
# 1. Enter the container
docker exec -it mqtt-server-mqtt-1 bash

# 2. Add a user
./add_user.sh admin mysecretpassword

# 3. Exit and restart
exit
docker compose restart mqtt
```

To confirm the issue, check the broker logs:

```bash
docker compose logs mqtt
```

Look for: `Password file '/app/passwd' not found` or `0 user(s) loaded`.

---

## 🚀 Quick Start (local)

1. Create and activate virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -e .
```

3. Configure environment:

```bash
cp .env.example .env
```

4. Run the broker:

```bash
mqtt-server
```

Or run directly:

```bash
python -m mqtt_server.main
```

The broker listens on: **TCP `0.0.0.0:1883`**

---

## ⚙️ Requirements

- Python 3.11+

---

## 🔧 Configuration

| Variable           | Default   | Description                           |
| ------------------ | --------- | ------------------------------------- |
| `MQTT_HOST`        | `0.0.0.0` | Bind address                          |
| `MQTT_PORT`        | `1883`    | MQTT TCP port                         |
| `LOG_LEVEL`        | `INFO`    | Logging level (`DEBUG`, `INFO`, ... ) |
| `MQTT_PASSWD_FILE` | `passwd`  | Path to users credentials file        |

---

## 🔒 Users and Authentication

Authentication is required. Anonymous clients are rejected.

### Adding users

Use the `add_user.sh` script to add a user to the `passwd` file (created automatically if it doesn't exist):

```bash
./add_user.sh <username> <password>
```

Example:

```bash
./add_user.sh admin mysecretpassword
./add_user.sh device1 anotherpassword
```

The script will error if the username already exists.

By default it writes to `passwd`. Override with the env variable:

```bash
MQTT_PASSWD_FILE=/custom/path/passwd ./add_user.sh admin mysecretpassword
```

### File format

`passwd` stores one entry per line in the format `username:hash`. Passwords must be hashed with **SHA-512 crypt** — plaintext passwords will be rejected by the broker.

Always use `add_user.sh` to add users; it handles hashing automatically.

```text
admin:$6$rounds=656000$abc...$<sha512_hash>
device1:$6$rounds=656000$xyz...$<sha512_hash>
```

> `passwd` is ignored by git and never committed.

---

## 🧪 Test with Mosquitto (Ubuntu)

### Install client tools

```bash
sudo apt update && sudo apt install -y mosquitto-clients
```

### Subscribe

```bash
mosquitto_sub -h localhost -p 1883 -u admin -P secure_password -t "home/test/one"
```

### Publish

```bash
mosquitto_pub -h localhost -p 1883 -u admin -P secure_password -t "home/test/one" -m "hello"
```

### Wildcards

```bash
# Single-level (+)
mosquitto_sub -h localhost -p 1883 -u admin -P secure_password -t "home/test/+"

# Multi-level (#)
mosquitto_sub -h localhost -p 1883 -u admin -P secure_password -t "home/#"
```

---

## 📘 How it works

- Starts an async MQTT broker (aMQTT)
- Uses environment variables from `.env`
- Requires `passwd` file for credentials

---

## 📦 Project layout

- `src/mqtt_server/main.py` — broker startup and logging
- `src/mqtt_server/config.py` — loading env + broker config
- `passwd.example` — sample user file

---

## 💡 Notes

- Use `LOG_LEVEL=DEBUG` for detailed logs.
- The broker supports standard MQTT QoS 0/1/2 behavior from aMQTT.
