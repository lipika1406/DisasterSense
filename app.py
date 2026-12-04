"""DisasterSense: Streamlit front end."""

from html import escape

import streamlit as st

from modules.detector import detect_flood
from modules.disaster_analysis import generate_disaster_summary
from modules.image_processing import process_satellite_image
from modules.wildfire_detector import detect_wildfire

st.set_page_config(page_title="DisasterSense", page_icon="🛰️", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&display=swap');
html, body, .stApp, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp label, .stApp button
  { font-family: 'Manrope', sans-serif; }
.block-container { max-width: 1120px; padding-top: 2.5rem; padding-bottom: 4rem; }
header[data-testid="stHeader"] { background: transparent; }
.nav { display:flex; justify-content:space-between; align-items:center; gap:1rem; }
.logo { font-weight:800; font-size:1.15rem; }
.logo i { color:#2f55ff; font-style:normal; }
.tag { border:1px solid #e3e5ea; border-radius:99px; padding:.35rem .9rem; font-size:.8rem; }
.hero { padding:4.5rem 0 3rem; }
.stApp .hero h1 { font-size:clamp(2.6rem,7vw,5.6rem); line-height:1.02; font-weight:800;
  letter-spacing:-.045em; padding:0; margin:0; }
.hero h1 span { display:inline-block; margin-right:.25em; }
.hero h1 span:last-child { color:#2f55ff; }
.hero p { max-width:560px; margin-top:1.4rem; font-size:1.15rem; color:#5b606c; }
.section { display:flex; gap:1.2rem; align-items:baseline; border-top:1px solid #e3e5ea;
  padding-top:1.6rem; margin:2.2rem 0 1rem; }
.section b { color:#2f55ff; font-size:1rem; }
.section strong { font-size:2rem; font-weight:800; letter-spacing:-.03em; }
.card { background:#f4f5f7; border-radius:24px; padding:1.6rem; margin-bottom:1rem; }
.card small { color:#5b606c; text-transform:uppercase; letter-spacing:.08em; font-size:.72rem; }
.big { font-size:3.2rem; font-weight:800; letter-spacing:-.04em; line-height:1.15; }
.row { display:flex; justify-content:space-between; gap:1rem; font-size:.88rem; margin-top:.8rem; }
.bar { height:6px; background:#e0e3ea; border-radius:9px; margin-top:.3rem; overflow:hidden; }
.bar div { height:100%; background:#2f55ff; border-radius:9px; }
.note { background:#0d0f14; color:#fff; border-radius:24px; padding:1.4rem 1.6rem; }
[data-testid="stFileUploaderDropzone"] { border-radius:24px; padding:2rem; }
.stButton button { border-radius:99px; padding:.8rem 2.2rem; font-weight:700; }
.stImage img { border-radius:24px; }
.foot { border-top:1px solid #e3e5ea; margin-top:3rem; padding-top:1.4rem;
  font-size:.85rem; color:#5b606c; }
</style>
"""


def section(number, title):
    st.html(f'<div class="section"><b>{number}</b><strong>{title}</strong></div>')


def score_card(title, headline, score, predictions):
    rows = ""
    for item in predictions:
        pct = float(item["score"]) * 100
        name = escape(str(item["label"]).replace("_", " "))
        rows += (f'<div class="row"><span>{name}</span><span>{pct:.1f}%</span></div>'
                 f'<div class="bar"><div style="width:{pct:.1f}%"></div></div>')
    st.html(f'<div class="card"><small>{title}</small>'
            f'<div class="big">{score * 100:.1f}%</div>'
            f'<div>{escape(headline)}</div>{rows}</div>')


def note(text):
    st.html(f'<div class="note">{escape(text)}</div>')


def footer():
    st.html('<div class="foot">Model scores are not verified ground truth. '
            'Confirm with official sources before acting.<br>'
            '<b>Developed by @lipika1406</b></div>')


def stop():
    """Show the footer, then end this run."""
    footer()
    st.stop()


DARK_CSS = """
<style>
.stApp { background:#0d0f14; color:#f2f3f5; }
.stApp p, .stApp h1, .stApp label, .stApp .section strong, .stApp .logo { color:#f2f3f5; }
.stApp .hero p, .stApp .card small, .stApp .foot { color:#a4a9b6; }
.stApp .hero h1 span:last-child { color:#6f8bff; }
.stApp .section, .stApp .foot, .stApp .tag { border-color:#2a2e39; }
.stApp .card { background:#171a22; }
.stApp .bar { background:#2a2e39; }
.stApp .note { background:#f2f3f5; color:#0d0f14; }
.stApp [data-testid="stFileUploaderDropzone"], .stApp [data-baseweb="select"] > div,
.stApp [data-testid="stMultiSelect"] [role="group"], .stApp [data-testid="stFileChip"],
.stApp [data-testid="stBaseButton-secondary"]
  { background:#171a22; color:#f2f3f5; border-color:#2a2e39; }
.stApp [data-testid="stFileUploader"] :is(span, small, div),
.stApp [data-testid="stBaseButton-secondary"] p { color:#f2f3f5; }
.stApp [data-testid="stBaseButton-primary"] p { color:#fff; }
.stApp [data-testid="stFileUploader"] svg, .stApp [data-testid="stMultiSelect"] svg
  { color:#f2f3f5; }
</style>
"""


st.html(CSS)
state = st.session_state
state.setdefault("run_id", 0)


def reload_app():
    """Clear the image and results. The chosen theme is kept."""
    state.run_id += 1
    state.pop("results", None)


_, theme_column, reload_column = st.columns([6, 2, 2], vertical_alignment="center")
with theme_column:
    dark = st.toggle("Dark mode", key="dark")
with reload_column:
    st.button("↻ Reload", on_click=reload_app, width="stretch")
if dark:
    st.html(DARK_CSS)

st.html('<div class="nav"><div class="logo">DisasterSense<i>.</i></div>'
        '<div class="tag">Research prototype</div></div>'
        '<div class="hero"><h1><span>Detect.</span><span>Analyze.</span>'
        '<span>Respond.</span></h1><p>Upload aerial or ground imagery and screen it '
        'for flooding, fire and smoke.</p></div>')

section("01", "Upload")
uploaded = st.file_uploader("Image (JPG or PNG)", type=["jpg", "jpeg", "png"],
                            key=f"image_{state.run_id}")
modes = st.multiselect("Analyses", ["Flood", "Wildfire"], default=["Flood", "Wildfire"],
                       key=f"modes_{state.run_id}")

if uploaded is None:
    stop()

try:
    image = process_satellite_image(uploaded)
except Exception as error:
    st.error(f"Could not read this image: {error}")
    stop()

st.image(image, width="stretch")

# Results are stored so that switching the theme does not erase them.
signature = (uploaded.file_id, tuple(modes))

if st.button("Run analysis →", type="primary", disabled=not modes):
    found = {}
    for name, detect in (("Flood", detect_flood), ("Wildfire", detect_wildfire)):
        if name in modes:
            try:
                with st.spinner(f"Running {name.lower()} model (first run downloads it)…"):
                    found[name] = detect(image)
            except Exception as error:
                st.error(f"{name} analysis failed: {error}")
    state.results = (signature, found)

saved_signature, results = state.get("results", (None, {}))
if saved_signature != signature or not results:
    stop()

summary = generate_disaster_summary(results.get("Flood"), results.get("Wildfire"))

section("02", "Results")
for column, name in zip(st.columns(len(results)), results):
    with column:
        info = summary[name.lower()]
        if name == "Flood":
            score_card("Flood", "flooding score", info["flood_score"],
                       results[name]["top_predictions"])
        else:
            score_card("Wildfire", f'top category: {info["category"]}', info["score"],
                       results[name]["top_predictions"])
        note(info["interpretation"])

footer()
