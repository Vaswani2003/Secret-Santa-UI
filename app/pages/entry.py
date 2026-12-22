
import re
from html import escape

import streamlit as st

from app import api


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# ============================================================
# DESIGN SYSTEM
# ============================================================

def _inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

        :root {
            --red: #a51f2b;
            --red-dark: #851722;
            --green: #205b3e;
            --green-dark: #17452f;
            --gold: #e3b94f;
            --cream: #fffaf0;
            --ink: #26352d;
            --muted: #777b72;
            --border: #e8dfce;
        }

        /* PAGE */

        .stApp {
            background-color: var(--cream);
            background-image:
                radial-gradient(#e9dfc9 1px, transparent 1px);
            background-size: 32px 32px;
            font-family: 'DM Sans', sans-serif;
        }

        #MainMenu, footer, header {
            visibility: hidden;
        }

        .block-container {
            max-width: 820px !important;
            padding-top: 3rem !important;
            padding-bottom: 3rem !important;
        }

        /* HERO */

        .ss-hero {
            position: relative;
            overflow: hidden;
            text-align: center;
            padding: 36px 25px 32px;
            margin-bottom: 27px;
            border-radius: 22px;
            border-bottom: 7px solid var(--gold);
            background:
                radial-gradient(circle at 85% 15%, #bd3943 0%, transparent 35%),
                linear-gradient(135deg, #a51f2b, #851722);
            box-shadow: 0 12px 28px rgba(91, 31, 31, 0.13);
        }

        .ss-hero::before {
            content: "✦  ❄  ✧  ❄  ✦";
            position: absolute;
            top: 13px;
            left: 0;
            width: 100%;
            color: rgba(255,255,255,0.2);
            font-size: 17px;
            letter-spacing: 20px;
            white-space: nowrap;
        }

        .ss-hero::after {
            content: "✧";
            position: absolute;
            bottom: -55px;
            right: 25px;
            font-size: 160px;
            color: rgba(255,255,255,0.045);
            pointer-events: none;
        }

        .ss-hero-icon {
            font-size: 38px;
            margin-bottom: 5px;
        }

        .ss-hero h1 {
            font-family: 'Playfair Display', serif;
            font-size: clamp(32px, 5vw, 46px);
            font-weight: 700;
            color: #fff9ec;
            margin: 0;
            letter-spacing: -1px;
        }

        .ss-hero p {
            color: #f8dfb0;
            font-size: 14px;
            margin: 9px 0 0;
        }

        .ss-eyebrow {
            display: inline-block;
            color: #f1d48c;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 2.5px;
            margin-top: 20px;
            text-transform: uppercase;
        }

        /* FORM CARD */

        [data-testid="stForm"] {
            background: rgba(255,255,255,0.97);
            border: 1.5px solid #c8d8c8 !important;
            border-radius: 18px !important;
            padding: 27px 27px 22px !important;
            box-shadow: 0 9px 25px rgba(40, 65, 43, 0.06);
        }

        .ss-form-heading {
            font-family: 'Playfair Display', serif;
            font-size: 27px;
            font-weight: 700;
            color: var(--green-dark);
            margin: 0 0 5px;
        }

        .ss-form-description {
            font-size: 13px;
            color: var(--muted);
            line-height: 1.6;
            margin-bottom: 22px;
        }

        /* INPUTS */

        [data-testid="stTextInput"] label {
            color: var(--ink) !important;
            font-weight: 600 !important;
            font-size: 13px !important;
        }

        [data-testid="stTextInput"] input {
            background: #fffdf8 !important;
            border: 1.5px solid #e5e1d7 !important;
            border-radius: 10px !important;
            color: var(--ink) !important;
            min-height: 46px !important;
            padding: 10px 14px !important;
            font-family: 'DM Sans', sans-serif !important;
            transition: border-color 0.2s, box-shadow 0.2s;
        }

        [data-testid="stTextInput"] input:focus {
            border-color: var(--green) !important;
            box-shadow: 0 0 0 3px rgba(32,91,62,0.10) !important;
        }

        [data-testid="stTextInput"] input::placeholder {
            color: #b2b0a7 !important;
        }

        /* OTP SPECIFIC INPUT */

        div[data-testid="stForm"]:has(.ss-otp-marker)
        [data-testid="stTextInput"] input {
            text-align: center;
            letter-spacing: 7px;
            font-size: 20px !important;
            font-weight: 700 !important;
        }

        /* PRIMARY BUTTON */

        [data-testid="stFormSubmitButton"] button {
            background: var(--red) !important;
            color: white !important;
            border: 2px solid var(--gold) !important;
            border-radius: 30px !important;
            padding: 10px 24px !important;
            min-height: 44px !important;
            font-weight: 700 !important;
            font-size: 13px !important;
            box-shadow: 0 3px 8px rgba(165,31,43,0.12);
            transition: all 0.2s ease !important;
        }

        [data-testid="stFormSubmitButton"] button p {
            color: white !important;
        }

        [data-testid="stFormSubmitButton"] button:hover {
            background: var(--red-dark) !important;
            transform: translateY(-2px);
            box-shadow: 0 5px 13px rgba(165,31,43,0.2);
        }

        /* SECONDARY BUTTONS */

        [data-testid="stButton"] button {
            background: #fffdf7 !important;
            color: var(--green) !important;
            border: 1px solid #c8d8c8 !important;
            border-radius: 30px !important;
            box-shadow: none !important;
            min-height: 42px !important;
            font-size: 12px !important;
            font-weight: 600 !important;
            transition: all 0.2s ease !important;
        }

        [data-testid="stButton"] button p {
            color: var(--green) !important;
        }

        [data-testid="stButton"] button:hover {
            background: #f2f5ed !important;
            border-color: var(--green) !important;
            transform: translateY(-1px);
        }

        /* OTP NOTICE */

        .ss-otp-notice {
            background: #f7f2e8;
            border: 1px solid var(--border);
            border-left: 4px solid var(--green);
            border-radius: 12px;
            padding: 16px 18px;
            margin: 17px 0 22px;
        }

        .ss-otp-label {
            color: #898477;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1.5px;
            margin-bottom: 7px;
        }

        .ss-otp-email {
            color: var(--green);
            font-size: 15px;
            font-weight: 700;
            overflow-wrap: anywhere;
        }

        .ss-otp-hint {
            color: var(--muted);
            font-size: 12px;
            margin-top: 6px;
            line-height: 1.6;
        }

        .ss-otp-actions-label {
            text-align: center;
            color: #898477;
            font-size: 12px;
            margin: 19px 0 10px;
        }

        /* FOOTER */

        .ss-footer {
            text-align: center;
            color: #989387;
            font-size: 11px;
            margin-top: 25px;
            letter-spacing: 0.5px;
        }

        .ss-footer span {
            color: var(--red);
        }

        /* ALERTS */

        [data-testid="stAlert"] {
            border-radius: 11px !important;
        }

        /* MOBILE */

        @media (max-width: 640px) {
            .block-container {
                padding: 1.5rem 1rem 2rem !important;
            }

            .ss-hero {
                padding: 35px 17px 27px;
                border-radius: 16px;
            }

            [data-testid="stForm"] {
                padding: 21px 16px !important;
            }

            .ss-form-heading {
                font-size: 23px;
            }

            .ss-otp-email {
                font-size: 13px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# SHARED COMPONENTS
# ============================================================

def _render_hero() -> None:
    st.markdown(
        """
        <div class="ss-hero">
            <div class="ss-hero-icon">🎅🏻</div>
            <h1>Secret Santa</h1>
            <p>A little mystery. A little magic. A lot of gifting.</p>
            <div class="ss-eyebrow">
                ✦ &nbsp; The Christmas Exchange &nbsp; ✦
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_footer() -> None:
    st.markdown(
        """
        <div class="ss-footer">
            MADE WITH <span>♥</span> AND A LITTLE CHRISTMAS MAGIC
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# MAIN RENDER
# ============================================================

def render() -> None:
    _inject_styles()
    _render_hero()

    if st.session_state.step == "entry":
        _details_form()
    else:
        _otp_form()

    _render_footer()


# ============================================================
# REGISTRATION
# ============================================================

def _details_form() -> None:
    with st.form("details"):
        st.markdown(
            """
            <div class="ss-form-heading">Who's joining? 🎄</div>
            <div class="ss-form-description">
                Let's get you on the nice list.
                Enter your details to join the Christmas exchange.
            </div>
            """,
            unsafe_allow_html=True,
        )

        name = st.text_input(
            "Your full name",
            value=st.session_state.get("name", ""),
            placeholder="What should Santa call you?",
        )

        email = st.text_input(
            "Your email address",
            value=st.session_state.get("email", ""),
            placeholder="you@example.com",
        )

        sent = st.form_submit_button("Send me an OTP 🎁")

    if not sent:
        return

    name = name.strip()
    email = email.strip().lower()

    if not name:
        st.error("Please enter your name.")
        return

    if not EMAIL_RE.match(email):
        st.error("Please enter a valid email address.")
        return

    registration = api.login_register_user(name, email)

    if not registration["ok"]:
        st.error(
            registration.get(
                "message",
                "Could not register your account.",
            )
        )
        return

    res = api.request_otp(email)

    if res["ok"]:
        st.session_state.update(
            name=name,
            email=email,
            access_token=None,
            step="otp",
        )
        st.rerun()
    else:
        st.error(res.get("message", "Could not send OTP."))


# ============================================================
# OTP VERIFICATION
# ============================================================

def _otp_form() -> None:
    email = st.session_state.email
    auth_message = st.session_state.get("auth_message")

    if auth_message:
        st.warning(auth_message)

    safe_email = escape(email)

    with st.form("otp"):
        st.markdown(
            f"""
            <div class="ss-otp-marker"></div>

            <div class="ss-form-heading">
                A little something is on its way... ✉️
            </div>

            <div class="ss-form-description">
                Check your inbox. Santa needs to make sure it's really you!
            </div>

            <div class="ss-otp-notice">
                <div class="ss-otp-label">YOUR EMAIL ADDRESS</div>
                <div class="ss-otp-email">
                    📩 &nbsp; {safe_email}
                </div>
                <div class="ss-otp-hint">
                    We've sent a 6-digit verification code.
                    It should arrive shortly.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        otp = st.text_input(
            "Verification code",
            max_chars=6,
            placeholder="Enter your 6-digit code",
        )

        verify = st.form_submit_button(
            "Verify & Continue ✨",
            use_container_width=True,
        )

    if verify:
        otp = otp.strip()

        if not otp.isdigit() or len(otp) != 6:
            st.error("Please enter a valid 6-digit OTP.")
        else:
            res = api.verify_otp(email, otp)
            access_token = res.get("access_token")

            if (
                res["ok"]
                and isinstance(access_token, str)
                and access_token
            ):
                st.session_state.update(
                    access_token=access_token,
                    auth_message=None,
                    step="home",
                    editing=False,
                )
                st.rerun()
            else:
                st.error(
                    res.get(
                        "message",
                        "That code isn't right. Please try again.",
                    )
                )

    st.markdown(
        '<div class="ss-otp-actions-label">'
        'Need a different option?</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    if col1.button("← Change email", use_container_width=True):
        st.session_state.step = "entry"
        st.session_state.auth_message = None
        st.rerun()

    if col2.button("Resend code ↗", use_container_width=True):
        res = api.request_otp(email)

        if res["ok"]:
            st.toast("A fresh OTP is on its way!", icon="🎅")
        else:
            st.error(
                res.get("message", "Could not resend OTP.")
            )
