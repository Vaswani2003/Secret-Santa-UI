

"""API client for the Secret Santa backend."""
import requests

from app import config

_RESPONSES: dict[str, dict] = {}


def _request_json(
    method: str,
    endpoint: str,
    access_token: str | None = None,
    **kwargs,
) -> dict:
    api_url = f"{config.API_BASE_URL}{config.API_PREFIX}{endpoint}"
    headers = dict(kwargs.pop("headers", {}))
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"
    if headers:
        kwargs["headers"] = headers

    try:
        response = requests.request(method, api_url, timeout=10, **kwargs)
    except requests.RequestException as exc:
        return {"ok": False, "message": f"Could not reach the API service: {exc}"}

    try:
        result = response.json()
    except requests.exceptions.JSONDecodeError:
        return {"ok": False, "message": "The API service returned an invalid response."}

    if not isinstance(result, dict):
        return {"ok": False, "message": "The API service returned an invalid response."}

    result["http_status"] = response.status_code
    status_code = result.get("status_code")
    result["ok"] = response.ok and status_code in (200, "200", "SUCCESS")
    if not result["ok"] and not result.get("message"):
        result["message"] = str(
            result.get("detail")
            or f"API request failed with HTTP status {response.status_code}."
        )
    return result


def login_register_user(username: str, email: str) -> dict:
    return _request_json(
        "POST",
        "/users/register",
        json={"username": username, "email": email},
    )


def request_otp(email: str) -> dict:
    return _request_json(
        "POST",
        "/users/email-2fa",
        json={"email": email},
    )


def verify_otp(email: str, otp: str) -> dict:
    return _request_json(
        "POST",
        "/users/verify-email-2fa",
        json={"email": email, "code": otp},
    )


def get_form_status() -> dict:
    return {"open": config.FORM_OPEN}


def get_questions() -> dict:
    result = _request_json("GET", "/questions/")
    questions = result.get("questions")
    if result["ok"] and (
        not isinstance(questions, list)
        or any(not isinstance(question, dict) for question in questions)
    ):
        return {"ok": False, "message": "The API service returned an invalid questions response."}
    return result


def get_response(email: str) -> dict | None:
    return _RESPONSES.get(email)


def _save_response(
    endpoint: str,
    access_token: str,
    email: str,
    name: str,
    answers: dict,
) -> dict:
    if not get_form_status()["open"]:
        return {"ok": False, "message": "The form is closed."}

    responses = [
        {"question_id": question_id, "answer": answer}
        for question_id, answer in answers.items()
        if answer is not None
    ]
    result = _request_json(
        "POST",
        endpoint,
        access_token=access_token,
        json={"responses": responses},
    )
    if result["ok"]:
        _RESPONSES[email] = {"name": name, "answers": answers}
    return result


def submit_response(access_token: str, email: str, name: str, answers: dict) -> dict:
    return _save_response("/form/submit", access_token, email, name, answers)


def modify_response(access_token: str, email: str, name: str, answers: dict) -> dict:
    return _save_response("/form/modify", access_token, email, name, answers)
