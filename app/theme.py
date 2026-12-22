import streamlit as st

RED = "#B3202A"
GREEN = "#165B33"
CREAM = "#FFF8E7"
GOLD = "#D4A017"

_CSS = f"""
<style>
.stApp {{
    background: {CREAM};
    background-image:
        radial-gradient(circle, rgba(22,91,51,0.08) 2px, transparent 2px),
        radial-gradient(circle, rgba(179,32,42,0.07) 2px, transparent 2px);
    background-size: 48px 48px, 48px 48px;
    background-position: 0 0, 24px 24px;
}}
header[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{ max-width: 720px; padding-top: 2rem; }}
.stApp, .stApp p, .stApp label, .stApp li, .stApp span {{ color: #2b2b2b; }}
h1, h2, h3 {{ color: {GREEN} !important; font-family: Georgia, serif; }}

.santa-banner {{
    background: linear-gradient(135deg, {RED}, #8e1820);
    border-bottom: 6px solid {GOLD};
    border-radius: 16px;
    padding: 1.5rem 1rem;
    text-align: center;
    margin-bottom: 1.5rem;
    box-shadow: 0 4px 14px rgba(0,0,0,0.18);
}}
.santa-banner h1 {{ color: {CREAM} !important; margin: 0; font-size: 2.2rem; }}
.santa-banner p {{ color: #FFE9B0 !important; margin: .3rem 0 0; }}
.garland {{ text-align: center; font-size: 1.6rem; letter-spacing: .6rem; margin-bottom: .5rem; }}

.card {{
    background: #ffffff;
    border: 2px solid {GREEN};
    border-radius: 14px;
    padding: 1rem 1.25rem;
    margin: .75rem 0;
}}
.card.closed {{ border-color: {RED}; background: #FDECEC; }}
.card h4 {{ margin: 0 0 .4rem; color: {GREEN}; }}
.card.closed h4 {{ color: {RED}; }}

div[data-testid="stForm"] {{
    background: #ffffff;
    border: 2px solid {GREEN};
    border-radius: 14px;
}}
.stButton > button, div[data-testid="stFormSubmitButton"] > button {{
    background: {RED};
    color: {CREAM} !important;
    border: 2px solid {GOLD};
    border-radius: 999px;
    font-weight: 600;
    padding: .4rem 1.6rem;
}}
.stButton > button *, div[data-testid="stFormSubmitButton"] > button * {{ color: {CREAM} !important; }}
.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {{
    background: {GREEN};
    border-color: {GOLD};
    color: {CREAM} !important;
}}
</style>
"""


def apply_theme() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)


def banner(title: str, subtitle: str = "") -> None:
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(
        f'<div class="garland">🎄 ⭐ 🎁 ⭐ 🎄</div>'
        f'<div class="santa-banner"><h1>🎅 {title}</h1>{sub}</div>',
        unsafe_allow_html=True,
    )


def card(title: str, body: str, closed: bool = False) -> None:
    cls = "card closed" if closed else "card"
    st.markdown(f'<div class="{cls}"><h4>{title}</h4>{body}</div>', unsafe_allow_html=True)
