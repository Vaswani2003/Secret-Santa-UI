import importlib
import os
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from streamlit.testing.v1 import AppTest

from app import api, config


class JwtApiIntegrationTests(unittest.TestCase):
    def response(self, body: dict, status_code: int = 200):
        response = Mock()
        response.status_code = status_code
        response.ok = 200 <= status_code < 300
        response.json.return_value = body
        return response

    def test_form_open_configuration_parses_false(self) -> None:
        with patch.dict(os.environ, {"SANTA_FORM_OPEN": "false"}):
            importlib.reload(config)
            self.addCleanup(importlib.reload, config)
            self.assertFalse(config.FORM_OPEN)

    @patch("app.api.get_form_status", return_value={"open": False})
    @patch("app.api.get_questions", return_value={"ok": True, "questions": []})
    @patch("app.api.get_response", return_value=None)
    def test_closed_form_renders_without_exception(
        self,
        _get_response,
        _get_questions,
        _get_form_status,
    ) -> None:
        app_path = Path(__file__).resolve().parents[1] / "main.py"
        app = AppTest.from_file(str(app_path))
        app.session_state["step"] = "home"
        app.session_state["name"] = "Santa"
        app.session_state["email"] = "santa@example.test"
        app.session_state["access_token"] = "signed-jwt"
        app.run()

        self.assertFalse(app.exception)
        self.assertTrue(
            any("preference form is now closed" in item.value for item in app.info)
        )

    @patch("app.api.requests.request")
    def test_otp_verification_uses_backend_and_returns_jwt(self, request) -> None:
        request.return_value = self.response(
            {
                "status_code": "200",
                "message": "Email verification successful.",
                "access_token": "signed-jwt",
                "token_type": "bearer",
            }
        )

        result = api.verify_otp("santa@example.test", "123456")

        self.assertTrue(result["ok"])
        self.assertEqual(result["access_token"], "signed-jwt")
        request.assert_called_once_with(
            "POST",
            f"{api.config.API_BASE_URL}{api.config.API_PREFIX}"
            "/users/verify-email-2fa",
            timeout=10,
            json={"email": "santa@example.test", "code": "123456"},
        )

    @patch("app.api.requests.request")
    @patch("app.api.get_form_status", return_value={"open": True})
    def test_form_submission_sends_bearer_and_omits_user_id(
        self,
        _form_status,
        request,
    ) -> None:
        request.return_value = self.response(
            {"status_code": "200", "message": "Form submission processed."}
        )

        result = api.submit_response(
            "signed-jwt",
            "santa@example.test",
            "Santa",
            {"gift_ideas": "Books"},
        )

        self.assertTrue(result["ok"])
        request.assert_called_once_with(
            "POST",
            f"{api.config.API_BASE_URL}{api.config.API_PREFIX}/form/submit",
            timeout=10,
            headers={"Authorization": "Bearer signed-jwt"},
            json={
                "responses": [
                    {"question_id": "gift_ideas", "answer": "Books"},
                ]
            },
        )

    def test_ui_keeps_verified_token_and_uses_it_for_form_submission(self) -> None:
        with (
            patch("app.api.login_register_user", return_value={"ok": True}),
            patch("app.api.request_otp", return_value={"ok": True}),
            patch(
                "app.api.verify_otp",
                return_value={"ok": True, "access_token": "signed-jwt"},
            ),
            patch(
                "app.api.get_questions",
                return_value={
                    "ok": True,
                    "questions": [
                        {
                            "id": "gift_ideas",
                            "label": "Gift ideas",
                            "type": "text",
                            "required": True,
                            "active": True,
                        }
                    ],
                },
            ),
            patch("app.api.get_response", return_value=None),
            patch("app.api.get_form_status", return_value={"open": True}),
            patch("app.api.submit_response", return_value={"ok": True}) as submit,
        ):
            app_path = Path(__file__).resolve().parents[1] / "main.py"
            app = AppTest.from_file(str(app_path)).run()
            self.assertFalse(app.exception)

            app.text_input[0].set_value("Santa")
            app.text_input[1].set_value("santa@example.test")
            app.form_submit_button[0].click().run()
            self.assertEqual(app.session_state["step"], "otp")

            app.text_input[0].set_value("123456")
            app.form_submit_button[0].click().run()
            self.assertEqual(app.session_state["access_token"], "signed-jwt")
            self.assertEqual(app.session_state["step"], "home")

            app.text_input[0].set_value("Books")
            app.form_submit_button[0].click().run()
            self.assertEqual(app.session_state["step"], "done")
            submit.assert_called_once_with(
                "signed-jwt",
                "santa@example.test",
                "Santa",
                {"gift_ideas": "Books"},
            )
            self.assertFalse(app.exception)

    def test_expired_token_returns_ui_to_otp_step(self) -> None:
        with (
            patch(
                "app.api.get_questions",
                return_value={
                    "ok": True,
                    "questions": [
                        {
                            "id": "gift_ideas",
                            "label": "Gift ideas",
                            "type": "text",
                            "required": True,
                            "active": True,
                        }
                    ],
                },
            ),
            patch("app.api.get_response", return_value=None),
            patch("app.api.get_form_status", return_value={"open": True}),
            patch(
                "app.api.submit_response",
                return_value={
                    "ok": False,
                    "http_status": 401,
                    "message": "Invalid or expired access token.",
                },
            ),
        ):
            app_path = Path(__file__).resolve().parents[1] / "main.py"
            app = AppTest.from_file(str(app_path))
            app.session_state["step"] = "home"
            app.session_state["name"] = "Santa"
            app.session_state["email"] = "santa@example.test"
            app.session_state["access_token"] = "expired-token"
            app.session_state["editing"] = False
            app.run()

            app.text_input[0].set_value("Books")
            app.form_submit_button[0].click().run()

            self.assertEqual(app.session_state["step"], "otp")
            self.assertIsNone(app.session_state["access_token"])
            self.assertTrue(app.warning)
            self.assertFalse(app.exception)


if __name__ == "__main__":
    unittest.main()
