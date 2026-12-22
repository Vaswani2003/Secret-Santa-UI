
import html

import streamlit as st

from app import api


# ============================================================
# STYLES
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
            --surface: #fffdf8;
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

        /* HERO */

        .ss-hero {
            position: relative;
            overflow: hidden;
            text-align: center;
            padding: 35px 25px 30px;
            margin-bottom: 22px;
            border-radius: 20px;
            border-bottom: 6px solid var(--gold);
            background:
                radial-gradient(circle at 85% 15%, #bd3943 0%, transparent 35%),
                linear-gradient(135deg, #a51f2b, #851722);
            box-shadow: 0 10px 25px rgba(91, 31, 31, 0.12);
        }

        .ss-hero::before {
            content: "✦  ❄  ✧  ❄  ✦";
            position: absolute;
            top: 10px;
            left: 0;
            width: 100%;
            color: rgba(255,255,255,0.2);
            font-size: 16px;
            letter-spacing: 20px;
            white-space: nowrap;
        }

        .ss-hero-icon {
            font-size: 35px;
        }

        .ss-hero h1 {
            font-family: 'Playfair Display', serif;
            font-size: clamp(30px, 5vw, 43px);
            color: #fff9ec;
            margin: 0;
        }

        .ss-hero p {
            color: #f8dfb0;
            font-size: 14px;
            margin: 8px 0 0;
        }

        .ss-eyebrow {
            color: #f1d48c;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 2px;
            margin-top: 17px;
        }

        /* EVENT ANNOUNCEMENT */

        .ss-event {
            background: #f1ecdf;
            border: 1px solid #e5dcc8;
            border-left: 5px solid var(--green);
            border-radius: 14px;
            padding: 19px 21px;
            margin-bottom: 22px;
        }

        .ss-event-title {
            color: var(--green-dark);
            font-family: 'Playfair Display', serif;
            font-size: 21px;
            font-weight: 700;
            margin-bottom: 5px;
        }

        .ss-event-description {
            color: #64685e;
            font-size: 13px;
            line-height: 1.7;
            margin-bottom: 16px;
        }

        .ss-event-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }

        .ss-event-item {
            background: #fffdf8;
            border: 1px solid #e8dfce;
            border-radius: 10px;
            padding: 12px 14px;
        }

        .ss-event-label {
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1px;
            color: #898477;
            margin-bottom: 5px;
        }

        .ss-event-value {
            color: var(--red);
            font-size: 19px;
            font-weight: 800;
        }

        .ss-event-note {
            color: #777b72;
            font-size: 11px;
            margin-top: 5px;
        }

        /* FORM CARD */

        [data-testid="stForm"] {
            background: rgba(255,255,255,0.97);
            border: 1.5px solid #c8d8c8 !important;
            border-radius: 18px !important;
            padding: 25px 25px 22px !important;
            box-shadow: 0 9px 25px rgba(40,65,43,0.06);
        }

        .ss-form-heading {
            font-family: 'Playfair Display', serif;
            font-size: 27px;
            font-weight: 700;
            color: var(--green-dark);
            margin-bottom: 4px;
        }

        .ss-form-description {
            font-size: 13px;
            color: var(--muted);
            line-height: 1.6;
            margin-bottom: 23px;
        }

        /* QUESTION SECTIONS */

        .ss-section {
            display: flex;
            align-items: center;
            gap: 10px;
            margin: 20px 0 8px;
            padding-bottom: 8px;
            border-bottom: 1px solid #eee8db;
        }

        .ss-section-number {
            display: flex;
            align-items: center;
            justify-content: center;
            min-width: 28px;
            height: 28px;
            border-radius: 50%;
            background: #eaf0e8;
            color: var(--green);
            font-size: 11px;
            font-weight: 800;
        }

        .ss-section-title {
            color: var(--green-dark);
            font-size: 13px;
            font-weight: 800;
            letter-spacing: 0.4px;
        }

        /* LABELS */

        [data-testid="stTextInput"] label,
        [data-testid="stTextArea"] label,
        [data-testid="stSelectbox"] label,
        [data-testid="stMultiSelect"] label {
            color: var(--ink) !important;
            font-size: 13px !important;
            font-weight: 600 !important;
        }

        /* TEXT INPUTS AND TEXT AREAS */

        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea {
            background: var(--surface) !important;
            border: 1.5px solid #e5e1d7 !important;
            border-radius: 10px !important;
            color: var(--ink) !important;
            font-family: 'DM Sans', sans-serif !important;
            font-size: 13px !important;
            padding: 12px 14px !important;
            transition: border-color .2s, box-shadow .2s;
        }

        [data-testid="stTextArea"] textarea {
            min-height: 95px !important;
            line-height: 1.6 !important;
        }

        [data-testid="stTextInput"] input:focus,
        [data-testid="stTextArea"] textarea:focus {
            border-color: var(--green) !important;
            box-shadow: 0 0 0 3px rgba(32,91,62,.09) !important;
        }

        [data-testid="stTextInput"] input::placeholder,
        [data-testid="stTextArea"] textarea::placeholder {
            color: #aaa69b !important;
            opacity: 1;
        }

        /* SELECTBOX AND MULTISELECT */

        [data-testid="stSelectbox"] > div > div,
        [data-testid="stMultiSelect"] > div > div {
            background: var(--surface) !important;
            border: 1.5px solid #e5e1d7 !important;
            border-radius: 10px !important;
            color: var(--ink) !important;
            min-height: 44px;
        }

        [data-testid="stSelectbox"] [data-baseweb="select"] *,
        [data-testid="stMultiSelect"] [data-baseweb="select"] * {
            color: var(--ink) !important;
            font-size: 13px !important;
        }

        [data-testid="stSelectbox"] > div > div:focus-within,
        [data-testid="stMultiSelect"] > div > div:focus-within {
            border-color: var(--green) !important;
            box-shadow: 0 0 0 3px rgba(32,91,62,.09) !important;
        }

        /* MULTISELECT TAGS */

        [data-testid="stMultiSelect"] span[data-baseweb="tag"] {
            background: #eaf0e8 !important;
            border: 1px solid #c8d8c8 !important;
            border-radius: 20px !important;
        }

        [data-testid="stMultiSelect"] span[data-baseweb="tag"] * {
            color: var(--green-dark) !important;
        }

        /* PRIMARY BUTTON */

        [data-testid="stFormSubmitButton"] button {
            background: var(--red) !important;
            color: white !important;
            border: 2px solid var(--gold) !important;
            border-radius: 30px !important;
            padding: 11px 25px !important;
            min-height: 45px !important;
            font-size: 13px !important;
            font-weight: 700 !important;
            box-shadow: 0 3px 8px rgba(165,31,43,.12);
            transition: all .2s ease !important;
        }

        [data-testid="stFormSubmitButton"] button p {
            color: white !important;
        }

        [data-testid="stFormSubmitButton"] button:hover {
            background: var(--red-dark) !important;
            transform: translateY(-2px);
        }

        /* SECONDARY BUTTON */

        [data-testid="stButton"] button {
            background: #fffdf7 !important;
            color: var(--green) !important;
            border: 1px solid #c8d8c8 !important;
            border-radius: 25px !important;
            box-shadow: none !important;
            font-size: 12px !important;
            font-weight: 600 !important;
        }

        [data-testid="stButton"] button p {
            color: var(--green) !important;
        }

        /* RESPONSE SUMMARY */

        .ss-answer-card {
            background: #fffdf8;
            border: 1px solid #e8dfce;
            border-radius: 10px;
            padding: 13px 15px;
            margin: 9px 0;
        }

        .ss-answer-label {
            color: var(--green);
            font-size: 12px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .ss-answer-value {
            color: #555a50;
            font-size: 13px;
            line-height: 1.6;
            overflow-wrap: anywhere;
        }

        /* FOOTER */

        .ss-footer {
            text-align: center;
            color: #989387;
            font-size: 11px;
            margin-top: 25px;
            letter-spacing: .5px;
        }

        .ss-footer span {
            color: var(--red);
        }

        /* MOBILE */

        @media (max-width: 640px) {
            .block-container {
                padding: 1.5rem 1rem 3rem !important;
            }

            .ss-hero {
                padding: 30px 15px 25px;
            }

            [data-testid="stForm"] {
                padding: 19px 15px !important;
            }

            .ss-event-grid {
                grid-template-columns: 1fr 1fr;
            }

            .ss-form-heading {
                font-size: 23px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# HERO
# ============================================================

def _render_hero(name: str) -> None:
    safe_name = html.escape(name)

    st.markdown(
        f"""
        <div class="ss-hero">
            <div class="ss-hero-icon">🎅🏻</div>
            <h1>Ho ho ho, {safe_name}!</h1>
            <p>Tell your Secret Santa what you'd love.</p>
            <div class="ss-eyebrow">
                ✦ &nbsp; THE ANNUAL GIFT EXCHANGE &nbsp; ✦
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# EVENT INFORMATION
# ============================================================


def _render_event_info() -> None:
    st.html(
        """
<div class="ss-event">
    <div class="ss-event-title">
        A little change of plans! 🎄
    </div>

    <div class="ss-event-description">
        Looks like December has been a little chaotic for everyone.
        So we're moving our gift exchange to New Year's!
        More time to find something thoughtful, less calendar drama.
    </div>

    <div class="ss-event-grid">
        <div class="ss-event-item">
            <div class="ss-event-label">GIFT BUDGET</div>
            <div class="ss-event-value">₹500 – ₹1,000</div>
            <div class="ss-event-note">Keep it thoughtful!</div>
        </div>
        <div class="ss-event-item">
            <div class="ss-event-label">GIFT EXCHANGE</div>
            <div class="ss-event-value">New Year's 🎉</div>
            <div class="ss-event-note">A fresh year, a fresh gift.</div>
        </div>
    </div>
</div>
""",
    )



# ============================================================
# FOOTER
# ============================================================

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
# ANSWER SUMMARY
# ============================================================

def _labelled_answers(questions: list[dict], answers: dict) -> None:
    for question in questions:
        value = answers.get(question["id"])

        if isinstance(value, list):
            value = ", ".join(value)

        display_value = str(value).strip() if value else "Not provided"

        st.markdown(
            f"""
            <div class="ss-answer-card">
                <div class="ss-answer-label">
                    {html.escape(question["label"])}
                </div>
                <div class="ss-answer-value">
                    {html.escape(display_value)}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ============================================================
# HOME
# ============================================================

def home() -> None:
    """Logged-in landing: closed notice, response summary, or form."""

    _inject_styles()

    name = st.session_state.name
    email = st.session_state.email

    _render_hero(name)
    _render_event_info()

    form_status = api.get_form_status()
    form_open = form_status["open"]

    existing = api.get_response(email)

    questions_response = api.get_questions()

    if not questions_response["ok"]:
        st.error(
            questions_response.get(
                "message",
                "Could not load questions.",
            )
        )
        return

    questions = [
        question
        for question in questions_response["questions"]
        if question.get("active", True)
    ]

    # Form closed
    if not form_open:
        st.info(
            "The preference form is now closed. "
            "Stay tuned for your Secret Santa assignment!"
        )

        if existing:
            st.subheader("Your submitted preferences")
            _labelled_answers(questions, existing["answers"])

        _render_footer()
        return

    # Existing response
    if existing and not st.session_state.get("editing"):
        st.markdown(
            """
            <div class="ss-event">
                <div class="ss-event-title">You're on the nice list! 🎅</div>
                <div class="ss-event-description">
                    Your gift preferences have been saved.
                    You can still make changes before the form closes.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        _labelled_answers(questions, existing["answers"])

        if st.button("✏️ Modify my preferences"):
            st.session_state.editing = True
            st.rerun()

        _render_footer()
        return

    _form(
        questions,
        existing["answers"] if existing else {},
    )

    _render_footer()


# ============================================================
# PREFERENCE FORM
# ============================================================

def _form(questions: list[dict], defaults: dict) -> None:

    editing = st.session_state.get("editing", False)

    with st.form("preferences"):

        heading = (
            "Update your gift preferences ✨"
            if editing
            else "Your gift preferences 🎁"
        )

        description = (
            "Changed your mind? Update your answers before the draw."
            if editing
            else "A few hints to help your Secret Santa find the perfect gift."
        )

        st.markdown(
            f"""
            <div class="ss-form-heading">{heading}</div>
            <div class="ss-form-description">{description}</div>
            """,
            unsafe_allow_html=True,
        )

        values = {}

        # Group question IDs for a more structured form.
        sections = [
            (
                "01",
                "THE WISHLIST",
                ["wishlist", "gift_ideas"],
            ),
            (
                "02",
                "THINGS TO AVOID",
                ["dislikes"],
            ),
            (
                "03",
                "YOUR INTERESTS",
                ["interests"],
            ),
            (
                "04",
                "YOUR STYLE",
                ["favorite_colors"],
            ),
            (
                "05",
                "ONE LAST THING",
                ["personal_note"],
            ),
        ]

        rendered_ids = set()

        for number, section_title, question_ids in sections:

            section_questions = [
                q for q in questions
                if q["id"] in question_ids
            ]

            if not section_questions:
                continue

            st.markdown(
                f"""
                <div class="ss-section">
                    <div class="ss-section-number">{number}</div>
                    <div class="ss-section-title">{section_title}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            for question in section_questions:
                values[question["id"]] = _widget(
                    question,
                    defaults.get(question["id"]),
                )
                rendered_ids.add(question["id"])

        # Render any future questions not listed in the sections.
        remaining_questions = [
            q for q in questions
            if q["id"] not in rendered_ids
        ]

        if remaining_questions:
            st.markdown(
                """
                <div class="ss-section">
                    <div class="ss-section-number">06</div>
                    <div class="ss-section-title">MORE ABOUT YOU</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            for question in remaining_questions:
                values[question["id"]] = _widget(
                    question,
                    defaults.get(question["id"]),
                )

        st.markdown(
            """
            <div style="
                color:#888477;
                font-size:11px;
                margin:15px 0;
                line-height:1.6;
            ">
                Your answers will only be shared with the person
                assigned to gift you. No peeking! 🤫
            </div>
            """,
            unsafe_allow_html=True,
        )

        button_label = (
            "Save my changes ✨"
            if editing
            else "Save my preferences 🎁"
        )

        submitted = st.form_submit_button(
            button_label,
            use_container_width=True,
        )

    if not submitted:
        return

    missing = [
        q["label"]
        for q in questions
        if q.get("required") and not values.get(q["id"])
    ]

    if missing:
        st.error("Please answer: " + "; ".join(missing))
        return

    save_response = (
        api.modify_response
        if editing
        else api.submit_response
    )

    res = save_response(
        st.session_state.access_token,
        st.session_state.email,
        st.session_state.name,
        values,
    )

    if res["ok"]:
        st.session_state.step = "done"
        st.session_state.editing = False
        st.rerun()

    else:
        if res.get("http_status") == 401:
            st.session_state.update(
                access_token=None,
                step="otp",
                auth_message=(
                    "Your sign-in expired. "
                    "Resend the code to continue."
                ),
            )
            st.rerun()

        st.error(
            res.get(
                "message",
                "Could not submit your response.",
            )
        )


# ============================================================
# DYNAMIC QUESTION WIDGETS
# ============================================================

def _widget(q: dict, default):

    key = f"q_{q['id']}"
    label = q["label"]
    kind = q["type"]

    if q.get("required"):
        label += " *"

    placeholder = q.get("placeholder") or ""

    if kind == "text":
        return st.text_input(
            label,
            value=default or "",
            placeholder=placeholder,
            key=key,
        )

    if kind == "textarea":
        return st.text_area(
            label,
            value=default or "",
            placeholder=placeholder,
            height=105,
            key=key,
        )

    if kind == "select":
        options = q.get("options") or []

        if not options:
            st.warning(
                f"No options configured for: {q['label']}"
            )
            return None

        index = (
            options.index(default)
            if default in options
            else None
        )

        return st.selectbox(
            label,
            options,
            index=index,
            placeholder="Choose an option",
            key=key,
        )

    if kind == "multiselect":
        options = q.get("options") or []

        valid_defaults = [
            value
            for value in (default or [])
            if value in options
        ]

        return st.multiselect(
            label,
            options,
            default=valid_defaults,
            placeholder="Choose as many as you like",
            key=key,
        )

    st.warning(
        f"Unsupported question type: {kind}"
    )

    return None
