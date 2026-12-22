
import streamlit as st

from app import api


# ============================================================
# DESIGN SYSTEM
# ============================================================

def _inject_thank_you_styles() -> None:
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
            max-width: 850px !important;
            padding-top: 2.5rem !important;
            padding-bottom: 4rem !important;
        }

        /* SUCCESS HERO */

        .ss-success-hero {
            position: relative;
            overflow: hidden;
            background:
                radial-gradient(
                    circle at 85% 15%,
                    #bd3943 0%,
                    transparent 35%
                ),
                linear-gradient(135deg, #a51f2b, #851722);
            border-radius: 20px;
            border-bottom: 6px solid var(--gold);
            padding: 36px 25px 31px;
            margin-bottom: 25px;
            text-align: center;
            box-shadow: 0 10px 25px rgba(91,31,31,.12);
        }

        .ss-success-hero::before {
            content: "✦  ❄  ✧  ❄  ✦";
            position: absolute;
            top: 10px;
            left: 0;
            width: 100%;
            color: rgba(255,255,255,.2);
            font-size: 16px;
            letter-spacing: 20px;
            white-space: nowrap;
        }

        .ss-success-icon {
            font-size: 42px;
            margin-bottom: 7px;
        }

        .ss-success-hero h1 {
            font-family: 'Playfair Display', serif;
            font-size: clamp(30px, 5vw, 43px);
            color: #fff9ec;
            margin: 0;
        }

        .ss-success-hero p {
            color: #f8dfb0;
            font-size: 14px;
            margin-top: 9px;
        }

        .ss-success-eyebrow {
            color: #f1d48c;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 2px;
            margin-top: 18px;
        }

        /* CONFIRMATION CARD */

        .ss-confirmation {
            background: #fff;
            border: 1.5px solid #c8d8c8;
            border-radius: 15px;
            padding: 23px 22px;
            box-shadow: 0 7px 20px rgba(40,65,43,.05);
            margin-bottom: 17px;
        }

        .ss-confirmation-title {
            font-family: 'Playfair Display', serif;
            font-size: 22px;
            font-weight: 700;
            color: var(--green-dark);
            margin-bottom: 8px;
        }

        .ss-confirmation-description {
            color: var(--muted);
            font-size: 13px;
            line-height: 1.7;
        }

        .ss-status {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            background: #eaf3e9;
            color: var(--green);
            border: 1px solid #c8d8c8;
            padding: 6px 11px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
            margin-top: 15px;
        }

        /* EVENT DETAILS */

        .ss-event-summary {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-top: 20px;
        }

        .ss-event-box {
            background: #f7f2e8;
            border: 1px solid var(--border);
            border-radius: 11px;
            padding: 13px;
        }

        .ss-event-label {
            color: #898477;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1px;
            margin-bottom: 6px;
        }

        .ss-event-value {
            color: var(--green-dark);
            font-size: 17px;
            font-weight: 800;
        }

        /* NEXT STEPS */

        .ss-secret-note {
            background: #f1ecdf;
            border: 1px solid #e5dcc8;
            border-left: 4px solid var(--gold);
            border-radius: 12px;
            padding: 21px 20px;
            margin: 17px 0;
        }

        .ss-secret-title {
            color: var(--green-dark);
            font-family: 'Playfair Display', serif;
            font-size: 21px;
            font-weight: 700;
            margin-bottom: 14px;
        }

        .ss-step {
            display: flex;
            gap: 12px;
            margin-bottom: 15px;
            align-items: flex-start;
        }

        .ss-step:last-child {
            margin-bottom: 0;
        }

        .ss-step-number {
            display: flex;
            align-items: center;
            justify-content: center;
            min-width: 27px;
            height: 27px;
            border-radius: 50%;
            background: var(--green);
            color: white;
            font-size: 11px;
            font-weight: 800;
        }

        .ss-step-content {
            flex: 1;
            color: #66695f;
            font-size: 13px;
            line-height: 1.7;
        }

        .ss-step-content strong {
            color: var(--green-dark);
        }

        /* SECRECY REMINDER */

        .ss-secrecy {
            background: #fff8e6;
            border: 1px solid #ead9a9;
            border-radius: 12px;
            padding: 16px 18px;
            margin-top: 15px;
        }

        .ss-secrecy-title {
            color: #956c1c;
            font-size: 14px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .ss-secrecy-text {
            color: #766647;
            font-size: 12px;
            line-height: 1.7;
        }

        /* EDIT BUTTON */

        [data-testid="stButton"] button {
            background: #fffdf7 !important;
            color: var(--green) !important;
            border: 1px solid #c8d8c8 !important;
            border-radius: 25px !important;
            box-shadow: none !important;
            min-height: 42px !important;
            padding: 8px 20px !important;
            font-size: 12px !important;
            font-weight: 700 !important;
            transition: all .2s ease !important;
        }

        [data-testid="stButton"] button p {
            color: var(--green) !important;
        }

        [data-testid="stButton"] button:hover {
            background: #eaf0e8 !important;
            border-color: var(--green) !important;
            transform: translateY(-2px);
        }

        /* FOOTER */

        .ss-thank-footer {
            text-align: center;
            color: #989387;
            font-size: 11px;
            margin-top: 25px;
            letter-spacing: .5px;
        }

        .ss-thank-footer span {
            color: var(--red);
        }

        /* MOBILE */

        @media (max-width: 640px) {
            .block-container {
                padding: 1.5rem 1rem 3rem !important;
            }

            .ss-success-hero {
                padding: 32px 16px 26px;
            }

            .ss-confirmation {
                padding: 19px 16px;
            }

            .ss-event-summary {
                grid-template-columns: 1fr 1fr;
            }

            .ss-secret-note {
                padding: 17px 14px;
            }

            .ss-event-value {
                font-size: 15px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# SUCCESS HERO
# ============================================================

def _render_success_hero() -> None:
    st.html(
        """
        <div class="ss-success-hero">
            <div class="ss-success-icon">🎅🏻</div>

            <h1>Thank you!</h1>

            <p>
                Your preferences have been safely saved.
            </p>

            <div class="ss-success-eyebrow">
                ✦ &nbsp; YOU'RE ON THE NICE LIST &nbsp; ✦
            </div>
        </div>
        """
    )


# ============================================================
# CONFIRMATION CARD
# ============================================================

def _render_confirmation() -> None:
    st.html(
        """
        <div class="ss-confirmation">

            <div class="ss-confirmation-title">
                Santa has your wishlist! 🎁
            </div>

            <div class="ss-confirmation-description">
                Your preferences are saved!
                Once everyone has filled out the form,
                the Secret Santa draw will take place.

                You'll receive an email revealing who you're
                gifting to, along with their preferences
                and wishlist.
            </div>

            <div class="ss-status">
                ✓ &nbsp; Preferences saved successfully
            </div>

            <div class="ss-event-summary">

                <div class="ss-event-box">
                    <div class="ss-event-label">
                        GIFT BUDGET
                    </div>

                    <div class="ss-event-value">
                        ₹500 – ₹1,000
                    </div>
                </div>

                <div class="ss-event-box">
                    <div class="ss-event-label">
                        GIFT EXCHANGE
                    </div>

                    <div class="ss-event-value">
                        New Year's 🎉
                    </div>
                </div>

            </div>
        </div>
        """
    )


# ============================================================
# WHAT HAPPENS NEXT
# ============================================================

def _render_next_steps() -> None:
    st.html(
        """
        <div class="ss-secret-note">

            <div class="ss-secret-title">
                What happens next? 🎄
            </div>

            <div class="ss-step">
                <div class="ss-step-number">1</div>

                <div class="ss-step-content">
                    <strong>The draw</strong><br>
                    Once everyone has submitted their gift
                    preferences, we'll randomly assign
                    Secret Santas.
                </div>
            </div>

            <div class="ss-step">
                <div class="ss-step-number">2</div>

                <div class="ss-step-content">
                    <strong>Check your inbox</strong><br>
                    You'll receive an email notifying you
                    of your Secret Santa draw, revealing
                    who you're gifting to, along with
                    their gift preferences.
                </div>
            </div>

            <div class="ss-step">
                <div class="ss-step-number">3</div>

                <div class="ss-step-content">
                    <strong>Get your gift ready!</strong><br>
                    Find something thoughtful within
                    the decided budget and get ready
                    for the New Year's exchange.
                </div>
            </div>

        </div>

        <div class="ss-secrecy">

            <div class="ss-secrecy-title">
                🤫 A little request: Keep it secret!
            </div>

            <div class="ss-secrecy-text">
                We request everyone to keep their
                assignments confidential. Please don't
                reveal who you've been assigned, drop
                suspicious hints, or spoil the surprise.

                Let's keep the mystery alive until
                the gift exchange!
            </div>

        </div>
        """
    )


# ============================================================
# FOOTER
# ============================================================

def _render_footer() -> None:
    st.html(
        """
        <div class="ss-thank-footer">
            MADE WITH <span>♥</span> AND A LITTLE CHRISTMAS MAGIC
        </div>
        """
    )


# ============================================================
# MAIN PAGE
# ============================================================

def thank_you() -> None:
    """Confirmation page after successful preference submission."""

    _inject_thank_you_styles()

    _render_success_hero()

    _render_confirmation()

    _render_next_steps()

    # Allow modifications only while registration is open.
    form_status = api.get_form_status()

    if form_status["open"]:
        st.write("")

        if st.button(
            "✏️  Modify my preferences",
            use_container_width=False,
        ):
            st.session_state.update(
                step="home",
                editing=True,
            )
            st.rerun()

    _render_footer()

    # Festive celebration
    st.snow()
