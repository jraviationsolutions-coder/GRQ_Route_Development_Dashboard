import io
import os
import re
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==============================================================================
# PAGE CONFIGURATION & GRQ BRANDING
# ==============================================================================
st.set_page_config(
    page_title="Groningen Airport Eelde (GRQ) | Route Development Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

GRQ_ORANGE = "#F37021"
GRQ_ORANGE_LIGHT = "#FF9E5E"
GRQ_TEAL = "#0D9488"
GRQ_SLATE = "#64748B"
GRQ_PALETTE = [GRQ_ORANGE, "#334155", GRQ_TEAL, GRQ_ORANGE_LIGHT, "#94A3B8", "#D95D13"]

GRQ_LOGO_SVG = """
<svg width="36" height="44" viewBox="0 0 80 100" fill="none" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="14" cy="60" rx="7" ry="15" transform="rotate(24 14 60)" fill="#F37021"/>
  <ellipse cx="32" cy="33" rx="5.5" ry="11.5" transform="rotate(38 32 33)" fill="#F37021"/>
  <ellipse cx="52" cy="15" rx="3.8" ry="8.5" transform="rotate(50 52 15)" fill="#F37021"/>
  <ellipse cx="26" cy="80" rx="10.5" ry="19" transform="rotate(22 26 80)" fill="#F37021"/>
  <ellipse cx="48" cy="40" rx="8.5" ry="16.5" transform="rotate(36 48 40)" fill="#F37021"/>
  <ellipse cx="68" cy="11" rx="6" ry="13.5" transform="rotate(48 68 11)" fill="#F37021"/>
</svg>
"""

AIRLINE_ICAO_TO_IATA = {
    "SAS": "SK", "SK": "SK",
    "TRA": "HV", "HV": "HV",
    "VLG": "VY", "VY": "VY",
    "KLM": "KL", "KL": "KL", "KLC": "KL",
    "RYR": "FR", "FR": "FR",
    "EZY": "U2", "U2": "U2",
    "DLH": "LH", "LH": "LH",
    "EWG": "EW", "EW": "EW",
    "TFL": "OR", "OR": "OR",
    "CND": "CD", "CD": "CD",
    "BAW": "BA", "BA": "BA",
    "WZZ": "W6", "W6": "W6",
}

AIRPORT_COORDS = {
    "GRQ": (53.1197, 6.5794, "Groningen Airport Eelde (GRQ)"),
    "EHGG": (53.1197, 6.5794, "Groningen Airport Eelde (GRQ)"),
    "AMS": (52.3105, 4.7683, "Amsterdam Schiphol (AMS)"),
    "EIN": (51.4501, 5.3745, "Eindhoven Airport (EIN)"),
    "RTM": (51.9569, 4.4372, "Rotterdam The Hague (RTM)"),
    "MST": (50.9117, 5.7701, "Maastricht Aachen (MST)"),
    "BRE": (53.0475, 8.7867, "Bremen Airport (BRE)"),
    "FMO": (52.1346, 7.6848, "Münster Osnabrück (FMO)"),
    "DUS": (51.2895, 6.7668, "Düsseldorf Airport (DUS)"),
    "CGN": (50.8659, 7.1427, "Cologne Bonn Airport (CGN)"),
    "DTM": (51.5183, 7.6122, "Dortmund Airport (DTM)"),
    "NRN": (51.6024, 6.1422, "Weeze Airport (NRN)"),
    "HAM": (53.6304, 9.9882, "Hamburg Airport (HAM)"),
    "HAJ": (52.4611, 9.6850, "Hannover Airport (HAJ)"),
    "BRU": (50.9010, 4.4856, "Brussels Airport (BRU)"),
    "CRL": (50.4592, 4.4538, "Brussels South Charleroi (CRL)"),
    "STN": (51.8860, 0.2389, "London Stansted (STN)"),
    "LHR": (51.4700, -0.4543, "London Heathrow (LHR)"),
    "LGW": (51.1537, -0.1821, "London Gatwick (LGW)"),
    "LCY": (51.5048, 0.0495, "London City (LCY)"),
    "AGP": (36.6749, -4.4991, "Málaga (AGP)"),
    "ALC": (38.2822, -0.5582, "Alicante (ALC)"),
    "VLC": (39.4893, -0.4816, "Valencia (VLC)"),
    "SVQ": (37.4180, -5.8931, "Sevilla (SVQ)"),
    "PMI": (39.5517, 2.7388, "Palma de Mallorca (PMI)"),
    "BCN": (41.2974, 2.0833, "Barcelona (BCN)"),
    "MAD": (40.4983, -3.5676, "Madrid (MAD)"),
    "FAO": (37.0144, -7.9659, "Faro (FAO)"),
    "LIS": (38.7756, -9.1354, "Lisbon (LIS)"),
    "CPH": (55.6180, 12.6508, "Copenhagen (CPH)"),
    "AAL": (57.0928, 9.8492, "Aalborg (AAL)"),
    "OSL": (60.1976, 11.1004, "Oslo (OSL)"),
    "BGO": (60.2934, 5.2181, "Bergen (BGO)"),
    "ARN": (59.6498, 17.9238, "Stockholm (ARN)"),
    "MUC": (48.3537, 11.7750, "Munich (MUC)"),
    "FRA": (50.0379, 8.5622, "Frankfurt (FRA)"),
    "BER": (52.3667, 13.5033, "Berlin (BER)"),
    "INN": (47.2602, 11.3440, "Innsbruck (INN)"),
    "VIE": (48.1103, 16.5697, "Vienna (VIE)"),
    "ZRH": (47.4582, 8.5555, "Zurich (ZRH)"),
    "GDN": (54.3776, 18.4662, "Gdańsk (GDN)"),
    "WAW": (52.1672, 20.9679, "Warsaw (WAW)"),
    "KRK": (50.0777, 19.7848, "Kraków (KRK)"),
    "SPU": (43.5389, 16.2980, "Split (SPU)"),
    "FCO": (41.8003, 12.2389, "Rome (FCO)"),
    "MXP": (45.6301, 8.7255, "Milan (MXP)"),
    "CDG": (49.0097, 2.5479, "Paris (CDG)"),
    "DUB": (53.4264, -6.2499, "Dublin (DUB)"),
    "EDI": (55.9508, -3.3615, "Edinburgh (EDI)"),
    "MAN": (53.3588, -2.2727, "Manchester (MAN)"),
    "ACE": (28.9455, -13.6052, "Lanzarote (ACE)"),
    "FUE": (28.4527, -13.8638, "Fuerteventura (FUE)"),
    "TFS": (28.0445, -16.5725, "Tenerife (TFS)"),
    "LPA": (27.9319, -15.3866, "Gran Canaria (LPA)"),
    "HER": (35.3397, 25.1803, "Heraklion (HER)"),
    "AYT": (36.8987, 30.8005, "Antalya (AYT)"),
}

# ==============================================================================
# SIDEBAR & 14-INCH COMPACT VIEW TOGGLE
# ==============================================================================
with st.sidebar:
    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:10px; padding-bottom:10px; border-bottom:1px solid rgba(128,128,128,0.22); margin-bottom:12px;">
            {GRQ_LOGO_SVG}
            <div>
                <div style="font-weight:700; font-size:0.86rem; letter-spacing:0.08em; line-height:1.2;">GRONINGEN<br>AIRPORT EELDE</div>
                <div style="font-size:0.72rem; color:{GRQ_ORANGE}; font-weight:600; margin-top:2px;">Route Development Suite</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    compact_14 = st.toggle(
        "14-inch Laptop Optimalisatie",
        value=True,
        help="Compactere marges, grafieken en tabellen voor 14-inch laptopschermen.",
    )
    st.markdown("---")
    st.markdown("### Data Ingestion")
    uploaded_files = st.file_uploader(
        "Upload MK-Metric Workbook (.xlsx / .csv)",
        type=["xlsx", "xls", "csv"],
        accept_multiple_files=True,
    )

# ==============================================================================
# ADAPTIVE CSS
# ==============================================================================
PAD_TOP = "0.75rem" if compact_14 else "1.4rem"
PAD_SIDE = "1.15rem" if compact_14 else "2.0rem"
HEADER_PAD = "10px 16px" if compact_14 else "18px 24px"
HEADER_MB = "12px" if compact_14 else "20px"
TITLE_SIZE = "1.08rem" if compact_14 else "1.32rem"
METRIC_PAD = "9px 12px" if compact_14 else "14px 18px"
METRIC_VAL_SIZE = "1.28rem" if compact_14 else "1.62rem"
TAB_PAD = "6px 11px" if compact_14 else "9px 16px"
TAB_FONT = "0.78rem" if compact_14 else "0.86rem"
CHART_H = 290 if compact_14 else 400
TABLE_H = 250 if compact_14 else 350

st.markdown(
    f"""
    <style>
    .block-container {{
        padding-top: {PAD_TOP};
        padding-bottom: 1.5rem;
        padding-left: {PAD_SIDE};
        padding-right: {PAD_SIDE};
        max-width: 100%;
    }}
    .grq-brand-header {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-left: 5px solid {GRQ_ORANGE};
        border-radius: 8px;
        padding: {HEADER_PAD};
        margin-bottom: {HEADER_MB};
        flex-wrap: wrap;
        gap: 8px;
    }}
    .grq-brand-left {{
        display: flex;
        align-items: center;
        gap: 12px;
    }}
    .grq-title {{
        color: var(--text-color);
        font-size: {TITLE_SIZE};
        font-weight: 700;
        letter-spacing: 0.07em;
        margin: 0;
        text-transform: uppercase;
    }}
    .grq-subtitle {{
        color: var(--text-color);
        opacity: 0.72;
        font-size: 0.78rem;
        margin: 1px 0 0 0;
    }}
    .grq-badge {{
        background-color: rgba(243, 112, 33, 0.14);
        color: {GRQ_ORANGE};
        border: 1px solid {GRQ_ORANGE};
        padding: 3px 9px;
        border-radius: 4px;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.07em;
    }}
    .grq-badge-muted {{
        background-color: rgba(128, 128, 128, 0.12);
        color: var(--text-color);
        border: 1px solid rgba(128, 128, 128, 0.25);
        padding: 3px 9px;
        border-radius: 4px;
        font-size: 0.68rem;
        font-weight: 600;
        letter-spacing: 0.05em;
    }}
    div[data-testid="stMetric"] {{
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-top: 3px solid {GRQ_ORANGE};
        border-radius: 6px;
        padding: {METRIC_PAD};
    }}
    div[data-testid="stMetricLabel"] p {{
        font-size: 0.74rem !important;
        opacity: 0.82;
    }}
    div[data-testid="stMetricValue"] {{
        font-size: {METRIC_VAL_SIZE} !important;
        font-weight: 700;
    }}
    .stTabs [data-baseweb="tab-list"] {{
        gap: 3px;
        border-bottom: 1px solid rgba(128, 128, 128, 0.22);
        flex-wrap: wrap;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-bottom: none;
        border-radius: 5px 5px 0 0;
        padding: {TAB_PAD};
        color: var(--text-color);
        font-weight: 500;
        font-size: {TAB_FONT};
        opacity: 0.82;
    }}
    .stTabs [aria-selected="true"] {{
        background-color: {GRQ_ORANGE} !important;
        color: #FFFFFF !important;
        border-color: {GRQ_ORANGE} !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }}
    .signal-card {{
        background-color: var(--secondary-background-color);
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-left: 3px solid {GRQ_ORANGE};
        border-radius: 6px;
        padding: 8px 12px;
        margin-bottom: 8px;
    }}
    .signal-label {{
        font-size: 0.68rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        opacity: 0.70;
    }}
    .signal-value {{
        font-size: 0.94rem;
        font-weight: 700;
        color: var(--text-color);
        margin-top: 2px;
    }}
    .grq-footer {{
        margin-top: 22px;
        padding-top: 10px;
        border-top: 1px solid rgba(128, 128, 128, 0.22);
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: var(--text-color);
        opacity: 0.72;
        font-size: 0.74rem;
        flex-wrap: wrap;
        gap: 8px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# HELPER FUNCTIONS (SAFE PARSING & EU NUMBER FORMAT FIXES)
# ==============================================================================
def fix_eu_int(series: pd.Series) -> pd.Series:
    s = pd.to_numeric(series.astype(str).str.replace(",", ".", regex=False), errors="coerce").fillna(0)
    is_k = (s > 0) & (s < 1000) & (np.round(s * 1000) != np.round(s) * 1000)
    return np.where(is_k, np.round(s * 1000), np.round(s)).astype(int)


def fix_eu_prob(series: pd.Series) -> pd.Series:
    s = pd.to_numeric(series.astype(str).str.replace(",", ".", regex=False), errors="coerce").fillna(0)
    return np.where(s > 100, s / 1000.0, s)


def parse_routing_endpoints(routing_val) -> tuple[str, str]:
    """Safely extracts origin and destination IATA codes even if value is NaN/float."""
    if pd.isna(routing_val):
        return "", ""
    s = str(routing_val).strip()
    if not s or s.lower() == "nan":
        return "", ""
    tokens = [t.strip().upper() for t in re.split(r"[\s\-–>/]+", s) if t.strip()]
    if not tokens:
        return "", ""
    return tokens[0], tokens[-1]


def expand_airlines(airline_list: list[str]) -> set[str]:
    expanded = set()
    for code in airline_list:
        c = code.strip().upper()
        if not c:
            continue
        expanded.add(c)
        if c in AIRLINE_ICAO_TO_IATA:
            expanded.add(AIRLINE_ICAO_TO_IATA[c])
        for icao, iata in AIRLINE_ICAO_TO_IATA.items():
            if iata == c:
                expanded.add(icao)
    return expanded


def route_matches_iata(series: pd.Series, target_iatas: set[str]) -> pd.Series:
    if not target_iatas:
        return pd.Series(True, index=series.index)
    pattern = r" (?:" + "|".join(re.escape(i) for i in target_iatas) + r") "
    return series.fillna("").astype(str).str.upper().str.contains(pattern, regex=True)


def clean_sheet(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = df.columns.astype(str).str.strip()
    df = df.dropna(how="all")
    return df


def style_fig(fig: go.Figure, height: int = CHART_H) -> go.Figure:
    title_size = 13 if compact_14 else 15
    font_size = 11 if compact_14 else 12
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=height,
        font=dict(size=font_size),
        title=dict(font=dict(size=title_size)),
        xaxis=dict(gridcolor="rgba(128,128,128,0.16)", zerolinecolor="rgba(128,128,128,0.2)"),
        yaxis=dict(gridcolor="rgba(128,128,128,0.16)", zerolinecolor="rgba(128,128,128,0.2)"),
        margin=dict(t=38 if compact_14 else 48, b=26 if compact_14 else 36, l=36, r=16),
        legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1),
    )
    return fig


@st.cache_data(show_spinner=False)
def load_workbooks(files_payload: list[tuple[str, bytes]]) -> dict[str, pd.DataFrame]:
    sheets: dict[str, pd.DataFrame] = {}
    for fname, raw_bytes in files_payload:
        lower = fname.lower()
        if lower.endswith(".csv"):
            df = clean_sheet(pd.read_csv(io.BytesIO(raw_bytes)))
            sheets[fname.rsplit(".", 1)[0]] = df
        else:
            xls = pd.ExcelFile(io.BytesIO(raw_bytes))
            for sname in xls.sheet_names:
                sheets[sname.strip()] = clean_sheet(pd.read_excel(xls, sheet_name=sname))
    return sheets


def load_local_default() -> dict[str, pd.DataFrame]:
    for candidate in ["test-grq.xlsx", "Test data MK Metric 1.1.xlsx"]:
        if os.path.exists(candidate):
            with open(candidate, "rb") as f:
                return load_workbooks([(candidate, f.read())])
    return {}


# ==============================================================================
# LOAD DATA (UPLOAD OR AUTO-DETECT LOCAL WORKBOOK)
# ==============================================================================
if uploaded_files:
    payload = [(f.name, f.getvalue()) for f in uploaded_files]
    raw_sheets = load_workbooks(payload)
else:
    raw_sheets = load_local_default()

# Header Banner
mode_badge = "14&quot; COMPACT VIEW" if compact_14 else "WIDE DESKTOP VIEW"
st.markdown(
    f"""
    <div class="grq-brand-header">
        <div class="grq-brand-left">
            {GRQ_LOGO_SVG}
            <div>
                <div class="grq-title">Groningen Airport Eelde</div>
                <div class="grq-subtitle">Route Development &amp; Market Intelligence Platform</div>
            </div>
        </div>
        <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap;">
            <span class="grq-badge-muted">{mode_badge}</span>
            <span class="grq-badge-muted">MK-METRIC O&amp;D ENGINE</span>
            <span class="grq-badge">GRQ / EHGG</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if not raw_sheets:
    st.info("Upload het MK-Metric Excel-bestand (`test-grq.xlsx`) in de zijbalk om de analyse te starten.")
    st.stop()

df_proposals = raw_sheets.get("Proposal Investigation", pd.DataFrame())
df_choice = raw_sheets.get("Airport Choice", pd.DataFrame())
df_competitors = raw_sheets.get("Route Competitors", pd.DataFrame())
df_leakage = raw_sheets.get("Surface Leakage", pd.DataFrame())
df_connectivity = raw_sheets.get("Weighted Connectivity", pd.DataFrame())
df_loadfactors = raw_sheets.get("Estimated Loadfactors%", pd.DataFrame())

if not df_competitors.empty and "Routing" in df_competitors.columns:
    df_competitors = df_competitors[
        df_competitors["Routing"].notna() & (df_competitors["Routing"].astype(str).str.strip() != "")
    ].copy()

# ==============================================================================
# BUILD ROUTE PROPOSALS & GLOBAL FILTERS
# ==============================================================================
proposals: list[dict] = []
if not df_proposals.empty and "Arrival" in df_proposals.columns:
    for _, r in df_proposals.iterrows():
        iata = str(r.get("Arrival", "")).strip().upper()
        if not iata or iata == "NAN":
            continue
        city = str(r.get("City", "")).strip()
        pax_type = str(r.get("PAX Type", "Unclassified")).strip()
        acft = str(r.get("ACFT Propsal", r.get("ACFT Proposal", "E190 / B738"))).strip()
        airline_raw = str(r.get("Airline ICAO Propsal", r.get("Airline ICAO Proposal", "")))
        airlines = [a.strip().upper() for a in airline_raw.split(",") if a.strip() and a.strip().upper() != "NAN"]
        proposals.append(
            {
                "iata": iata,
                "city": city,
                "label": f"{iata} — {city}" if city else iata,
                "pax_type": pax_type,
                "acft": acft,
                "airlines": airlines,
            }
        )

if not proposals:
    proposals = [
        {"iata": "CPH", "city": "Copenhagen", "label": "CPH — Copenhagen", "pax_type": "Business", "acft": "AT76,E195", "airlines": ["SAS"]},
        {"iata": "AGP", "city": "Malaga", "label": "AGP — Malaga", "pax_type": "Non-Business", "acft": "A20N, A21N", "airlines": ["TRA", "VLG"]},
        {"iata": "ALC", "city": "Alicante", "label": "ALC — Alicante", "pax_type": "Non-Business", "acft": "A20N, A21N", "airlines": ["TRA", "VLG"]},
    ]

with st.sidebar:
    st.markdown("---")
    st.markdown("### Global Parameters")
    all_labels = [p["label"] for p in proposals]
    sel_labels = st.multiselect("Proposed Routes", options=all_labels, default=all_labels)

    pax_types = sorted({p["pax_type"] for p in proposals})
    sel_pax = st.multiselect("Passenger Segment", options=pax_types, default=pax_types)

    if not df_leakage.empty and "Pax leakage" in df_leakage.columns:
        df_leakage = df_leakage.copy()
        df_leakage["_leak_clean"] = fix_eu_int(df_leakage["Pax leakage"])
        max_leak = int(df_leakage["_leak_clean"].max()) if len(df_leakage) else 1000
        min_leak = st.slider("Min. Surface Leakage (PAX)", 0, max(max_leak, 10), 0)
    else:
        min_leak = 0

active_proposals = [p for p in proposals if p["label"] in sel_labels and p["pax_type"] in sel_pax]
active_iatas = {p["iata"] for p in active_proposals}

# ==============================================================================
# ROUTE POTENTIAL SCORING ENGINE
# ==============================================================================
if not df_competitors.empty and "PAX from catchment" in df_competitors.columns:
    df_competitors = df_competitors.copy()
    df_competitors["_catchment_pax"] = fix_eu_int(df_competitors["PAX from catchment"])

if not df_choice.empty:
    df_choice = df_choice.copy()
    if "Probability% Business" in df_choice.columns:
        df_choice["_prob_bus"] = fix_eu_prob(df_choice["Probability% Business"])
    if "Probability% Non-Business" in df_choice.columns:
        df_choice["_prob_nonbus"] = fix_eu_prob(df_choice["Probability% Non-Business"])

demand_totals = {}
for p in proposals:
    if not df_competitors.empty and "Routing" in df_competitors.columns:
        sub = df_competitors[route_matches_iata(df_competitors["Routing"], {p["iata"]})]
        demand_totals[p["iata"]] = int(sub["_catchment_pax"].sum()) if "_catchment_pax" in sub else 0
    else:
        demand_totals[p["iata"]] = 0
max_demand_ref = max(demand_totals.values()) if demand_totals and max(demand_totals.values()) > 0 else 1

matrix_rows = []
for p in active_proposals:
    iata = p["iata"]
    iata_set = {iata}

    s_comp = df_competitors[route_matches_iata(df_competitors["Routing"], iata_set)] if not df_competitors.empty else pd.DataFrame()
    s_choice = df_choice[route_matches_iata(df_choice["Route"], iata_set)] if not df_choice.empty else pd.DataFrame()
    s_leak = df_leakage[route_matches_iata(df_leakage["Destination"], iata_set)] if not df_leakage.empty else pd.DataFrame()
    s_slf = df_loadfactors[route_matches_iata(df_loadfactors["Route"], iata_set)] if not df_loadfactors.empty and "Route" in df_loadfactors.columns else pd.DataFrame()

    expanded_air = expand_airlines(p["airlines"])
    if not df_connectivity.empty and "Airline" in df_connectivity.columns and expanded_air:
        s_conn = df_connectivity[df_connectivity["Airline"].astype(str).str.strip().str.upper().isin(expanded_air)]
        if s_conn.empty:
            s_conn = df_connectivity
    else:
        s_conn = df_connectivity

    catch_pax = int(s_comp["_catchment_pax"].sum()) if not s_comp.empty and "_catchment_pax" in s_comp else 0
    leak_pax = int(s_leak["_leak_clean"].sum()) if not s_leak.empty and "_leak_clean" in s_leak else 0
    demand_v = catch_pax if catch_pax > 0 else leak_pax
    demand_sc = min((demand_v / max_demand_ref) * 100.0, 100.0)

    if not s_choice.empty:
        p_bus = float(s_choice["_prob_bus"].max()) if "_prob_bus" in s_choice else 0.0
        p_non = float(s_choice["_prob_nonbus"].max()) if "_prob_nonbus" in s_choice else 0.0
        max_prob = p_bus if p["pax_type"] == "Business" else p_non
        alt_capture = max(0.0, 100.0 - max_prob)
        headroom_sc = min(alt_capture * 2.5, 100.0)
    else:
        alt_capture = 50.0
        headroom_sc = 50.0

    if not s_conn.empty and "Transfer Potential" in s_conn.columns:
        c_days = s_conn[s_conn["Day outbound"].astype(str).str.strip() != "AverageDay"] if "Day outbound" in s_conn.columns else s_conn
        avg_tr = float(pd.to_numeric(c_days["Transfer Potential"], errors="coerce").mean()) if not c_days.empty else 0.0
        best_day = (
            c_days.groupby("Day outbound")["Transfer Potential"].mean().idxmax()
            if "Day outbound" in c_days.columns and not c_days.empty
            else "-"
        )
    else:
        avg_tr = 0.0
        best_day = "-"

    comp_freq = int(pd.to_numeric(s_comp["Frequency per Week"], errors="coerce").sum()) if not s_comp.empty and "Frequency per Week" in s_comp else 0
    est_pax = int(pd.to_numeric(s_slf["All pax"], errors="coerce").sum()) if not s_slf.empty and "All pax" in s_slf else 0
    est_slf = float(pd.to_numeric(s_slf["SLF %"], errors="coerce").mean()) if not s_slf.empty and "SLF %" in s_slf else 0.0

    score = round((0.45 * demand_sc) + (0.35 * min(avg_tr, 100.0)) + (0.20 * headroom_sc), 1)
    matrix_rows.append(
        {
            "Proposed Route": p["label"],
            "IATA": iata,
            "Potential Score": score,
            "Segment": p["pax_type"],
            "Catchment PAX": demand_v,
            "Forecast PAX": est_pax,
            "Est. SLF %": round(est_slf, 1),
            "Transfer Potential %": round(avg_tr, 1),
            "Alt. Airport Share %": round(alt_capture, 1),
            "Competitor Freq/wk": comp_freq,
            "Peak Day": best_day,
            "Proposed Fleet": p["acft"],
            "Carrier": ", ".join(p["airlines"]) if p["airlines"] else "-",
            "_demand_sc": demand_sc,
            "_headroom_sc": headroom_sc,
        }
    )

df_matrix = (
    pd.DataFrame(matrix_rows).sort_values("Potential Score", ascending=False).reset_index(drop=True)
    if matrix_rows
    else pd.DataFrame()
)

# ==============================================================================
# DASHBOARD TABS
# ==============================================================================
tabs = st.tabs(
    [
        "Executive Matrix",
        "Route Deep-Dive",
        "Loadfactors & Capacity",
        "Proposals (Sheet 1)",
        "Airport Choice",
        "Competitor Map",
        "Surface Leakage",
        "Connectivity & Fleet",
    ]
)

# --- TAB 0: EXECUTIVE MATRIX ---
with tabs[0]:
    h_col1, h_col2 = st.columns([4, 1])
    with h_col1:
        st.subheader("Executive Decision Matrix — Proposed Routes")
    with h_col2:
        with st.popover("Scoring Methodology"):
            st.markdown(
                """
                **Route Potential Score (0 – 100 pts)**  
                `Score = (0.45 × Demand) + (0.35 × Connectivity) + (0.20 × Market Headroom)`
                - **Catchment Demand (45%):** Genormaliseerd volume uit *Route Competitors* (`PAX from catchment`) t.o.v. het hoogste voorstel.
                - **Transfer Connectivity (35%):** Gemiddelde `Transfer Potential %` over losse weekdagen (`Mo`–`Su`, excl. `AverageDay`) voor de voorgestelde carrier(s).
                - **Market Headroom (20%):** Niet-captief marktaandeel buiten de dominante concurrerende luchthaven: `min((100% − Max Choice Prob) × 2.5, 100)`.
                """
            )

    if df_matrix.empty:
        st.warning("Selecteer minimaal één route in de zijbalk.")
    else:
        top = df_matrix.iloc[0]
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Top-Ranked Proposal", top["Proposed Route"], f"{top['Potential Score']} / 100 pts")
        k2.metric("Total Catchment PAX", f"{int(df_matrix['Catchment PAX'].sum()):,}")
        tot_forecast = int(df_matrix["Forecast PAX"].sum())
        if tot_forecast > 0:
            avg_slf = df_matrix.loc[df_matrix["Est. SLF %"] > 0, "Est. SLF %"].mean()
            k3.metric("Forecast PAX / Avg SLF%", f"{tot_forecast:,}", f"Gem. SLF: {avg_slf:.1f}%")
        else:
            k3.metric("Mean Transfer Potential", f"{df_matrix['Transfer Potential %'].mean():.1f}%")
        k4.metric("Evaluated Proposals", f"{len(df_matrix)}")

        c_rank, c_comp = st.columns(2)
        with c_rank:
            fig_rank = px.bar(
                df_matrix.sort_values("Potential Score", ascending=True),
                x="Potential Score",
                y="Proposed Route",
                orientation="h",
                color="Segment",
                text="Potential Score",
                title="Route Ranking (Composite Potential Score)",
                color_discrete_map={"Business": GRQ_ORANGE, "Non-Business": GRQ_TEAL},
            )
            fig_rank.update_traces(texttemplate="%{text:.1f}", textposition="outside")
            fig_rank.update_layout(xaxis_range=[0, 112], yaxis_title=None)
            st.plotly_chart(style_fig(fig_rank), use_container_width=True)

        with c_comp:
            if tot_forecast > 0:
                df_melt = df_matrix.melt(
                    id_vars=["Proposed Route"],
                    value_vars=["Catchment PAX", "Forecast PAX"],
                    var_name="Metric",
                    value_name="Passengers",
                )
                fig_dem = px.bar(
                    df_melt,
                    x="Proposed Route",
                    y="Passengers",
                    color="Metric",
                    barmode="group",
                    title="Catchment PAX vs. Estimated Forecast PAX",
                    color_discrete_map={"Catchment PAX": GRQ_SLATE, "Forecast PAX": GRQ_ORANGE},
                )
                fig_dem.update_layout(xaxis_title=None)
                st.plotly_chart(style_fig(fig_dem), use_container_width=True)
            else:
                fig_bub = px.scatter(
                    df_matrix,
                    x="Catchment PAX",
                    y="Transfer Potential %",
                    size="Potential Score",
                    color="Segment",
                    text="Proposed Route",
                    title="Catchment Demand vs. Transfer Connectivity",
                    color_discrete_map={"Business": GRQ_ORANGE, "Non-Business": GRQ_TEAL},
                    size_max=40,
                )
                fig_bub.update_traces(textposition="top center")
                st.plotly_chart(style_fig(fig_bub), use_container_width=True)

        display_cols = [c for c in df_matrix.columns if not c.startswith("_") and c != "IATA"]
        st.dataframe(
            df_matrix[display_cols],
            use_container_width=True,
            hide_index=True,
            height=155 if compact_14 else 190,
            column_config={
                "Potential Score": st.column_config.ProgressColumn("Potential Score", format="%.1f", min_value=0, max_value=100),
                "Catchment PAX": st.column_config.NumberColumn(format="%d"),
                "Forecast PAX": st.column_config.NumberColumn(format="%d"),
                "Est. SLF %": st.column_config.NumberColumn(format="%.1f%%"),
                "Transfer Potential %": st.column_config.NumberColumn(format="%.1f%%"),
                "Alt. Airport Share %": st.column_config.NumberColumn(format="%.1f%%"),
            },
        )

# --- TAB 1: ROUTE DEEP-DIVE ---
with tabs[1]:
    st.subheader("Route Deep-Dive Assessment")
    if df_matrix.empty:
        st.info("Geen routevoorstellen beschikbaar.")
    else:
        sel_route = st.selectbox("Select Proposed Route", options=df_matrix["Proposed Route"].tolist())
        row = df_matrix[df_matrix["Proposed Route"] == sel_route].iloc[0]
        sel_iata = row["IATA"]

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Composite Potential Score", f"{row['Potential Score']} / 100")
        m2.metric("Catchment PAX", f"{int(row['Catchment PAX']):,}")
        if row["Forecast PAX"] > 0:
            m3.metric("Forecast PAX / SLF", f"{int(row['Forecast PAX']):,}", f"SLF: {row['Est. SLF %']:.1f}%")
        else:
            m3.metric("Transfer Potential", f"{row['Transfer Potential %']}%")
        m4.metric("Competitor Frequency", f"{int(row['Competitor Freq/wk'])} flt/wk")

        s1, s2, s3, s4 = st.columns(4)
        s1.markdown(f'<div class="signal-card"><div class="signal-label">Primary Segment</div><div class="signal-value">{row["Segment"]}</div></div>', unsafe_allow_html=True)
        s2.markdown(f'<div class="signal-card"><div class="signal-label">Peak Connectivity Day</div><div class="signal-value">{row["Peak Day"]}</div></div>', unsafe_allow_html=True)
        s3.markdown(f'<div class="signal-card"><div class="signal-label">Proposed Carrier</div><div class="signal-value">{row["Carrier"]}</div></div>', unsafe_allow_html=True)
        s4.markdown(f'<div class="signal-card"><div class="signal-label">Proposed Aircraft</div><div class="signal-value">{row["Proposed Fleet"]}</div></div>', unsafe_allow_html=True)

        col_rad, col_day = st.columns(2)
        with col_rad:
            categories = ["Catchment Demand", "Transfer Connectivity", "Market Headroom", "Composite Score"]
            vals = [row["_demand_sc"], row["Transfer Potential %"], row["_headroom_sc"], row["Potential Score"]]
            fig_rad = go.Figure(
                data=go.Scatterpolar(
                    r=vals + [vals[0]],
                    theta=categories + [categories[0]],
                    fill="toself",
                    line_color=GRQ_ORANGE,
                    fillcolor="rgba(243, 112, 33, 0.25)",
                )
            )
            fig_rad.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                showlegend=False,
                title=f"Multi-Dimensional Profile: {sel_route}",
            )
            st.plotly_chart(style_fig(fig_rad), use_container_width=True)

        with col_day:
            prop_obj = next((x for x in active_proposals if x["iata"] == sel_iata), None)
            exp_air = expand_airlines(prop_obj["airlines"]) if prop_obj else set()
            if not df_connectivity.empty and "Airline" in df_connectivity.columns:
                c_sub = df_connectivity[df_connectivity["Airline"].astype(str).str.strip().str.upper().isin(exp_air)]
                if c_sub.empty:
                    c_sub = df_connectivity
                c_days = c_sub[c_sub["Day outbound"].astype(str).str.strip() != "AverageDay"].copy()
                c_days["Series"] = c_days["Airline"].astype(str) + " (" + c_days["Fleet"].astype(str).str.strip() + ")"
                day_order = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
                fig_d = px.bar(
                    c_days,
                    x="Day outbound",
                    y="Transfer Potential",
                    color="Series",
                    barmode="group",
                    category_orders={"Day outbound": day_order},
                    title=f"Weekly Connectivity Schedule ({sel_route})",
                    color_discrete_sequence=GRQ_PALETTE,
                )
                st.plotly_chart(style_fig(fig_d), use_container_width=True)

# --- TAB 2: LOADFACTORS & CAPACITY ---
with tabs[2]:
    st.subheader("Estimated Loadfactors % & Capacity Forecast")
    if df_loadfactors.empty:
        st.info("Geen `Estimated Loadfactors%` tabblad gevonden in het werkboek.")
    else:
        slf_df = df_loadfactors.copy()
        if "Route" in slf_df.columns and active_iatas:
            slf_df = slf_df[route_matches_iata(slf_df["Route"], active_iatas)]

        tot_all = int(pd.to_numeric(slf_df["All pax"], errors="coerce").sum())
        tot_loc = int(pd.to_numeric(slf_df["Local pax"], errors="coerce").sum())
        tot_tr = int(pd.to_numeric(slf_df["Transfer pax"], errors="coerce").sum())
        tot_cap = int(pd.to_numeric(slf_df["Capacity"], errors="coerce").sum())
        w_slf = (tot_all / tot_cap * 100.0) if tot_cap > 0 else 0.0

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Forecast PAX", f"{tot_all:,}")
        c2.metric("Local vs. Transfer PAX", f"{tot_loc:,} / {tot_tr:,}")
        c3.metric("Total Seat Capacity", f"{tot_cap:,}")
        c4.metric("Weighted Seat Loadfactor", f"{w_slf:.1f}%")

        col_s1, col_s2 = st.columns(2)
        with col_s1:
            fig_pax = px.bar(
                slf_df,
                x="Route",
                y=["Local pax", "Transfer pax"],
                title="Forecast PAX Breakdown (Local vs. Transfer)",
                barmode="stack",
                color_discrete_map={"Local pax": GRQ_ORANGE, "Transfer pax": GRQ_TEAL},
            )
            fig_pax.update_layout(xaxis_title=None, yaxis_title="Passengers")
            st.plotly_chart(style_fig(fig_pax), use_container_width=True)

        with col_s2:
            fig_slf = px.bar(
                slf_df,
                x="Route",
                y="SLF %",
                color="Route",
                text="SLF %",
                title="Estimated Seat Loadfactor (SLF %) per Route",
                color_discrete_sequence=GRQ_PALETTE,
            )
            fig_slf.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig_slf.update_layout(showlegend=False, xaxis_title=None)
            st.plotly_chart(style_fig(fig_slf), use_container_width=True)

        st.dataframe(slf_df, use_container_width=True, hide_index=True, height=TABLE_H)

# --- TAB 3: PROPOSALS ---
with tabs[3]:
    st.subheader("Route Proposals — Baseline Input (Sheet 1)")
    if df_proposals.empty:
        st.info("Geen `Proposal Investigation` tabblad gevonden.")
    else:
        prop_view = df_proposals[df_proposals["Arrival"].astype(str).str.strip().str.upper().isin(active_iatas)]
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Proposed Routes", len(prop_view))
        c2.metric("Business-Oriented Routes", int((prop_view["PAX Type"] == "Business").sum()) if "PAX Type" in prop_view else 0)
        c3.metric("Leisure / Non-Business Routes", int((prop_view["PAX Type"] == "Non-Business").sum()) if "PAX Type" in prop_view else 0)
        st.dataframe(prop_view, use_container_width=True, hide_index=True, height=TABLE_H)

# --- TAB 4: AIRPORT CHOICE ---
with tabs[4]:
    st.subheader("Airport Choice Model — Competing Routing Share")
    if df_choice.empty:
        st.info("Geen `Airport Choice` tabblad gevonden.")
    else:
        choice_view = df_choice[route_matches_iata(df_choice["Route"], active_iatas)].copy()
        c1, c2 = st.columns(2)
        with c1:
            fig_b = px.bar(
                choice_view,
                x="Route",
                y="_prob_bus",
                title="Business Choice Probability (%)",
                color_discrete_sequence=[GRQ_ORANGE],
            )
            fig_b.update_layout(yaxis_title="Probability %", xaxis_title=None)
            st.plotly_chart(style_fig(fig_b), use_container_width=True)
        with c2:
            fig_nb = px.bar(
                choice_view,
                x="Route",
                y="_prob_nonbus",
                title="Non-Business Choice Probability (%)",
                color_discrete_sequence=[GRQ_TEAL],
            )
            fig_nb.update_layout(yaxis_title="Probability %", xaxis_title=None)
            st.plotly_chart(style_fig(fig_nb), use_container_width=True)

        disp_choice = choice_view.drop(columns=["_prob_bus", "_prob_nonbus"], errors="ignore").copy()
        if "Probability% Business" in disp_choice:
            disp_choice["Probability% Business"] = choice_view["_prob_bus"].round(2)
        if "Probability% Non-Business" in disp_choice:
            disp_choice["Probability% Non-Business"] = choice_view["_prob_nonbus"].round(2)
        st.dataframe(disp_choice, use_container_width=True, hide_index=True, height=TABLE_H)

# --- TAB 5: COMPETITOR MAP ---
with tabs[5]:
    st.subheader("Competitor Network Analysis — Catchment Leakage & Geospatial Routing")
    if df_competitors.empty:
        st.info("Geen `Route Competitors` tabblad gevonden.")
    else:
        mc1, mc2 = st.columns([2, 1])
        with mc1:
            map_opts = ["All Proposed Routes (Sheet 1)"] + [p["label"] for p in active_proposals]
            sel_map = st.selectbox("Filter Network Map by Proposed Route", options=map_opts)
        with mc2:
            default_map_idx = 0 if compact_14 else 1
            map_height = st.selectbox(
                "Map Viewport Height",
                options=[420, 560, 740],
                index=default_map_idx,
                format_func=lambda x: f"{x} px ({'14-inch Optimal' if x == 420 else 'Standard' if x == 560 else 'Large'})",
            )

        if sel_map == "All Proposed Routes (Sheet 1)":
            map_iatas = active_iatas
            forced_dest = None
        else:
            forced_dest = sel_map.split("—")[0].strip()
            map_iatas = {forced_dest}

        comp_view = df_competitors[route_matches_iata(df_competitors["Routing"], map_iatas)].copy()
        endpoints = comp_view["Routing"].apply(parse_routing_endpoints)
        comp_view["_orig"] = [e[0] for e in endpoints]
        comp_view["_dest"] = [e[1] for e in endpoints]

        k1, k2, k3 = st.columns(3)
        k1.metric("Competing Departure Airports", comp_view["_orig"].replace("", np.nan).dropna().nunique())
        k2.metric("Aggregate Competitor Frequency", f"{int(pd.to_numeric(comp_view['Frequency per Week'], errors='coerce').sum())} flt/wk")
        k3.metric("Catchment PAX Leakage", f"{int(comp_view['_catchment_pax'].sum()):,}")

        fig_map = go.Figure()
        grq_lat, grq_lon, grq_name = AIRPORT_COORDS["GRQ"]
        comp_origins: dict[str, dict] = {}
        target_dests: dict[str, dict] = {}

        for _, r in comp_view.iterrows():
            orig = r["_orig"]
            dest = r["_dest"]
            pax = int(r["_catchment_pax"])
            freq = r.get("Frequency per Week", 0)

            o_coord = AIRPORT_COORDS.get(orig)
            d_coord = AIRPORT_COORDS.get(dest) or (AIRPORT_COORDS.get(forced_dest) if forced_dest else None)

            if o_coord and o_coord[2] != grq_name:
                comp_origins.setdefault(o_coord[2], {"lat": o_coord[0], "lon": o_coord[1], "pax": 0})
                comp_origins[o_coord[2]]["pax"] += max(pax, 5)
            if d_coord:
                target_dests[d_coord[2]] = {"lat": d_coord[0], "lon": d_coord[1]}

            if o_coord and d_coord and o_coord[2] != grq_name and o_coord[2] != d_coord[2]:
                fig_map.add_trace(
                    go.Scattergeo(
                        lon=[o_coord[1], d_coord[1]],
                        lat=[o_coord[0], d_coord[0]],
                        mode="lines",
                        line=dict(width=1.5, color="rgba(13, 148, 136, 0.45)"),
                        hoverinfo="text",
                        text=f"{r['Routing']} | {freq} flt/wk | {pax:,} PAX",
                        showlegend=False,
                    )
                )

        for d_name, d_info in target_dests.items():
            fig_map.add_trace(
                go.Scattergeo(
                    lon=[grq_lon, d_info["lon"]],
                    lat=[grq_lat, d_info["lat"]],
                    mode="lines",
                    line=dict(width=2.3, color="rgba(243, 112, 33, 0.90)", dash="dash"),
                    hoverinfo="text",
                    text=f"Proposed GRQ Link: GRQ → {d_name}",
                    showlegend=False,
                )
            )

        fig_map.add_trace(
            go.Scattergeo(
                lon=[grq_lon],
                lat=[grq_lat],
                text=[grq_name],
                mode="markers+text",
                textposition="top center",
                name="GRQ Hub",
                marker=dict(size=15, color=GRQ_ORANGE, symbol="star"),
            )
        )

        if comp_origins:
            max_o = max(v["pax"] for v in comp_origins.values()) or 1
            fig_map.add_trace(
                go.Scattergeo(
                    lon=[v["lon"] for v in comp_origins.values()],
                    lat=[v["lat"] for v in comp_origins.values()],
                    text=list(comp_origins.keys()),
                    mode="markers+text",
                    textposition="bottom center",
                    name="Competing Airport",
                    marker=dict(
                        size=[max(10, min(28, (v["pax"] / max_o) * 28)) for v in comp_origins.values()],
                        color=GRQ_TEAL,
                    ),
                )
            )

        if target_dests:
            fig_map.add_trace(
                go.Scattergeo(
                    lon=[v["lon"] for v in target_dests.values()],
                    lat=[v["lat"] for v in target_dests.values()],
                    text=list(target_dests.keys()),
                    mode="markers+text",
                    textposition="top center",
                    name="Target Destination",
                    marker=dict(size=14, color="#F59E0B", symbol="diamond"),
                )
            )

        fig_map.update_geos(
            scope="europe",
            resolution=50,
            showcountries=True,
            countrycolor="rgba(128,128,128,0.45)",
            showland=True,
            landcolor="rgba(128,128,128,0.12)",
            bgcolor="rgba(0,0,0,0)",
            center=dict(lat=47.5, lon=6.5),
            projection_scale=2.8,
        )
        fig_map.update_layout(
            title="Competitive Catchment & Route Network",
            paper_bgcolor="rgba(0,0,0,0)",
            height=map_height,
            margin=dict(t=38, b=8, l=0, r=0),
            legend=dict(orientation="h", yanchor="bottom", y=1.01, xanchor="right", x=1),
        )
        st.plotly_chart(fig_map, use_container_width=True, config={"scrollZoom": True})

        g1, g2 = st.columns(2)
        with g1:
            fig_f = px.bar(
                comp_view.head(20),
                x="Routing",
                y="Frequency per Week",
                title="Weekly Competitor Frequency (Top 20)",
                color_discrete_sequence=[GRQ_TEAL],
            )
            fig_f.update_layout(xaxis_title=None)
            st.plotly_chart(style_fig(fig_f), use_container_width=True)
        with g2:
            fig_p = px.bar(
                comp_view.head(20),
                x="Routing",
                y="_catchment_pax",
                title="GRQ Catchment PAX by Routing (Top 20)",
                color_discrete_sequence=[GRQ_ORANGE],
            )
            fig_p.update_layout(xaxis_title=None, yaxis_title="Catchment PAX")
            st.plotly_chart(style_fig(fig_p), use_container_width=True)

        disp_comp = comp_view.drop(columns=["_orig", "_dest", "_catchment_pax"], errors="ignore").copy()
        disp_comp["PAX from catchment"] = comp_view["_catchment_pax"]
        st.dataframe(disp_comp, use_container_width=True, hide_index=True, height=TABLE_H)

# --- TAB 6: SURFACE LEAKAGE ---
with tabs[6]:
    st.subheader("Surface Leakage Analysis — Unserved Catchment Demand")
    if df_leakage.empty:
        st.info("Geen `Surface Leakage` tabblad gevonden.")
    else:
        show_all_leak = st.checkbox("Toon alle bestemmingen (ook buiten geselecteerde routevoorstellen)", value=True)
        leak_view = df_leakage[df_leakage["_leak_clean"] >= min_leak].copy()
        if not show_all_leak and active_iatas:
            leak_view = leak_view[leak_view["Destination"].astype(str).str.strip().str.upper().isin(active_iatas)]
        leak_view = leak_view.sort_values("_leak_clean", ascending=False)

        fig_l = px.bar(
            leak_view.head(20),
            x="Destination",
            y="_leak_clean",
            text="_leak_clean",
            title="Top Destinations by Passenger Leakage",
            color_discrete_sequence=[GRQ_ORANGE],
        )
        fig_l.update_traces(textposition="outside")
        fig_l.update_layout(xaxis_title=None, yaxis_title="Pax Leakage")
        st.plotly_chart(style_fig(fig_l), use_container_width=True)

        disp_leak = leak_view.drop(columns=["_leak_clean"], errors="ignore").copy()
        disp_leak["Pax leakage"] = leak_view["_leak_clean"]
        st.dataframe(disp_leak, use_container_width=True, hide_index=True, height=TABLE_H)

# --- TAB 7: CONNECTIVITY & FLEET ---
with tabs[7]:
    st.subheader("Weighted Connectivity, Operating Days & Fleet Allocation")
    if df_connectivity.empty:
        st.info("Geen `Weighted Connectivity` tabblad gevonden.")
    else:
        conn_view = df_connectivity.copy()
        active_airlines = expand_airlines([a for p in active_proposals for a in p["airlines"]])
        if len(sel_labels) < len(all_labels) and active_airlines and "Airline" in conn_view.columns:
            sub_c = conn_view[conn_view["Airline"].astype(str).str.strip().str.upper().isin(active_airlines)]
            if not sub_c.empty:
                conn_view = sub_c

        c_days = conn_view[conn_view["Day outbound"].astype(str).str.strip() != "AverageDay"].copy()
        c_days["Series"] = c_days["Airline"].astype(str) + " (" + c_days["Fleet"].astype(str).str.strip() + ")"
        day_order = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]

        g1, g2 = st.columns(2)
        with g1:
            fig_c = px.line(
                c_days,
                x="Day outbound",
                y="Transfer Potential",
                color="Series",
                markers=True,
                category_orders={"Day outbound": day_order},
                title="Transfer Potential (%) by Day of Week",
                color_discrete_sequence=GRQ_PALETTE,
            )
            fig_c.update_layout(xaxis_title=None, yaxis_title="Transfer Potential %")
            st.plotly_chart(style_fig(fig_c), use_container_width=True)

        with g2:
            fleet_counts = conn_view["Fleet"].astype(str).str.strip().value_counts().reset_index()
            fleet_counts.columns = ["Fleet", "Count"]
            fig_fl = px.pie(
                fleet_counts,
                names="Fleet",
                values="Count",
                hole=0.45,
                title="Fleet Allocation Mix",
                color_discrete_sequence=GRQ_PALETTE,
            )
            st.plotly_chart(style_fig(fig_fl), use_container_width=True)

        st.dataframe(conn_view, use_container_width=True, hide_index=True, height=TABLE_H)

# ==============================================================================
# FOOTER
# ==============================================================================
st.markdown(
    """
    <div class="grq-footer">
        <div><strong>Groningen Airport Eelde (GRQ)</strong> — Route Development &amp; Network Intelligence</div>
        <div><strong>Release [Version 1.1.0]</strong></div>
        <div>Powered by <strong>JR Aviation Solutions</strong></div>
    </div>
    """,
    unsafe_allow_html=True,
)
