# Secret Santa UI

A Streamlit frontend for a Secret Santa gift-preference exchange. Participants verify their email with a one-time code, fill out the questions provided by the backend, and can review or modify their preferences while the form is open.

## Requirements

- Python 3.12 or newer
- A running Secret Santa API backend

## Setup and run

From the project root, create a virtual environment, install the dependencies, and start Streamlit:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run main.py
```

The app opens at `http://localhost:8501`. Run Streamlit through the virtual environment's Python so the installed version satisfies `requirements.txt`.

## Configuration

Settings can be provided in a `.env` file in the project root or as environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `SANTA_API_URL` | `http://localhost:8001` | Base URL of the backend API |
| `SANTA_API_PREFIX` | `/api/v1` | API path prefix |
| `SANTA_FORM_OPEN` | `true` | Set to `false` to close preference submissions |

For example:

```dotenv
SANTA_API_URL=http://localhost:8001
SANTA_API_PREFIX=/api/v1
SANTA_FORM_OPEN=true
```

The frontend calls these backend routes under the configured base URL and prefix:

- `POST /users/register`
- `POST /users/email-2fa`
- `POST /users/verify-email-2fa`
- `GET /questions/`
- `POST /form/submit`
- `POST /form/modify`

## Tests

Run the integration tests with:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

## Project layout

- `main.py` — Streamlit entry point and page routing
- `app/api.py` — Backend API client
- `app/config.py` — Environment and `.env` configuration
- `app/pages/` — Entry, preference form, and confirmation screens
- `tests/` — API and UI integration tests
