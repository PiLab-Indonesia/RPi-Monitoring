# RPi-NMS Dashboard & Manager Guide

## Overview
RPi-NMS is a FastAPI network monitoring backend (`app/main.py`) backed by a SQLite database (`data/rpi_nms.db` by default) and configured via `Settings` in `app/config.py` (`.env` / environment variables).

## API & Monitoring Endpoints
- `GET /`: Returns service health (`{"status": "ok", "version": ...}`).
- `GET /devices`: Lists tracked devices (`id`, `ip`, `name`, `alive`).
- `GET /devices/{device_id}`: Returns details for a single device (`404` if not found).

## Configuration (`app/config.py`)
- **App & Storage:** `APP_NAME` (`RPi-NMS`), `ENV` (`development`), `DB_PATH` (`data/rpi_nms.db`).
- **Network Scan:** `DEFAULT_NETWORK` (`192.168.1.0/24`), `SCAN_INTERVAL_MINUTES` (`5`).
- **Alerts & Notifications:** `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID`, SMTP settings (`SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM`), and `WEBHOOK_URLS`.
- **Auth:** `SECRET_KEY` (replace default before production), `ACCESS_TOKEN_EXPIRE_MINUTES` (`60`).

## Alerting & History (`app/alertrules.py`)
- `AlertRules` maintains the `device_history` table (`id`, `ip`, `alive`, `ts`).
- `process_state(ip, alive)` records the latest state and triggers an alert (`[RPi-NMS] Device down: <ip>`) when a previously alive (`True`) device becomes down (`False`).

## Manager & Operations Guidance
- **Daily Shift Checks:** Verify `GET /` returns `status: "ok"`, check `GET /devices` for offline nodes (`alive: false`), and review alert logs/notifications.
- **Incident Response:**
  - *Device goes down:* Confirm network reachability and inspect recent `device_history` transitions for flapping or host outages.
  - *Alert delivery issues:* Check `TELEGRAM_TOKEN`/`TELEGRAM_CHAT_ID`, SMTP settings, or `WEBHOOK_URLS` in `.env`.
  - *Startup or DB errors:* Verify `DB_PATH` (`data/rpi_nms.db`) is writable and `SECRET_KEY` is set to a strong secret in non-dev environments.
