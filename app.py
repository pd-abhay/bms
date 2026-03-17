"""
Financial Monitoring System - Government of India
Budget Classification & Expenditure Tracking
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re
import io
from pathlib import Path

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Financial Monitoring System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# GLOBAL STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Base reset ───────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

/* ── Hide default streamlit chrome ───────── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── Top Header Bar ───────────────────────── */
.top-header {
    background: linear-gradient(135deg, #0f1b4c 0%, #1a3080 60%, #2341a8 100%);
    padding: 14px 32px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.25);
}
.header-icon {
    background: rgba(255,255,255,0.15);
    border-radius: 10px;
    padding: 8px 10px;
    font-size: 20px;
}
.header-title { color: #ffffff; font-size: 22px; font-weight: 800; letter-spacing: 0.3px; }
.header-subtitle { color: #a8bfff; font-size: 12px; font-weight: 400; }

/* ── Navigation ───────────────────────────── */
.nav-bar {
    background: #ffffff;
    border-bottom: 1px solid #e8ecf4;
    padding: 0 32px;
    display: flex;
    gap: 4px;
}
.nav-btn {
    padding: 12px 20px;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    border: none;
    background: transparent;
    cursor: pointer;
    border-bottom: 3px solid transparent;
    color: #7a8aab;
    transition: all .2s;
}
.nav-btn.active { color: #2341a8; border-bottom: 3px solid #2341a8; }
.nav-btn:hover { color: #2341a8; }

/* ── Main content area ───────────────────── */
.main-content { padding: 32px; background: #f3f5fb; min-height: 100vh; }

/* ── KPI Cards ───────────────────────────── */
.kpi-card {
    border-radius: 14px;
    padding: 22px 24px;
    color: white;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 4px 18px rgba(0,0,0,0.12);
}
.kpi-label { font-size: 11px; font-weight: 600; letter-spacing: 0.8px; text-transform: uppercase; opacity: 0.85; }
.kpi-value { font-size: 28px; font-weight: 800; margin-top: 6px; }
.kpi-icon { font-size: 32px; opacity: 0.7; }

/* ── Chart cards ─────────────────────────── */
.chart-card {
    background: white;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}
.chart-title {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    color: #4a5568;
    margin-bottom: 4px;
}
.chart-dot {
    width: 8px; height: 8px; border-radius: 50%; display: inline-block; margin-right: 6px;
}

/* ── Upload page ─────────────────────────── */
.upload-center {
    display: flex; flex-direction: column; align-items: center;
    padding: 40px 20px;
}
.upload-icon-wrap {
    background: linear-gradient(135deg, #6c63ff, #9b59b6);
    border-radius: 20px;
    padding: 18px 22px;
    font-size: 32px;
    margin-bottom: 16px;
}
.upload-heading { font-size: 20px; font-weight: 800; color: #1a1a2e; letter-spacing: 1px; text-transform: uppercase; }
.upload-sub { color: #2341a8; font-size: 13px; margin-top: 4px; }

.file-card {
    background: white;
    border-radius: 14px;
    padding: 24px 28px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    margin-bottom: 16px;
    width: 100%;
    max-width: 640px;
}
.file-card-title { font-size: 13px; font-weight: 700; color: #1a1a2e; letter-spacing: 0.5px; text-transform: uppercase; }
.file-card-sub { font-size: 12px; color: #2341a8; margin-top: 2px; }

/* ── Ledger table ─────────────────────────── */
.ledger-header { font-size: 28px; font-weight: 800; color: #1a1a2e; padding: 16px 0 4px; }
.ledger-sub { font-size: 13px; color: #7a8aab; margin-bottom: 20px; }

/* ── Segment filter bar ───────────────────── */
.filter-row {
    background: white;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 20px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

/* ── Execute button ──────────────────────── */
.stButton > button {
    background: linear-gradient(135deg, #6c63ff 0%, #9b59b6 100%) !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    letter-spacing: 1px !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 0 !important;
    width: 100% !important;
    max-width: 640px !important;
    text-transform: uppercase !important;
    box-shadow: 0 4px 18px rgba(108,99,255,0.35) !important;
    transition: all .2s !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 24px rgba(108,99,255,0.45) !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# CONSTANTS – column indices (0-based)
# ─────────────────────────────────────────────
# Agriculture file
COL_CONCAT       = 8          # pre-built 15-digit code
COL_OBJ_DESC     = 9          # object-head description (used as chart label fallback)
ADMIN_CODES      = [10,11,12,13]
ADMIN_DESC       = 14
PROG_CODES       = [15,16,17,18]
PROG_DESC        = 19
FUND_CODES       = [24,25,26]
FUND_DESC        = 27
ECON_CODES       = [28,29,30]
ECON_DESC        = 31
TARGET_CODES     = [32,33]
TARGET_DESC      = 34
RECIP_CODES      = [35,36]
RECIP_DESC       = 37


# ─────────────────────────────────────────────
# DATA PROCESSING
# ─────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def parse_function_head(fh: str) -> str:
    """Convert 3451000908201-24-5 → 345100090820124 (15 chars)."""
    if pd.isna(fh):
        return None
    fh = str(fh).strip()
    fh = re.sub(r'-\d+$', '', fh)   # remove trailing -N
    fh = fh.replace('-', '')          # remove remaining hyphens
    return fh if len(fh) == 15 else None


@st.cache_data(show_spinner=False)
def load_xlsb(file_bytes: bytes) -> pd.DataFrame:
    """Load PAY01 xlsb, return raw Sheet1 dataframe."""
    from pyxlsb import open_workbook
    rows = []
    with open_workbook(io.BytesIO(file_bytes)) as wb:
        with wb.get_sheet(1) as sheet:
            for row in sheet.rows():
                rows.append([item.v for item in row])
    df = pd.DataFrame(rows[1:], columns=rows[0])
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce').fillna(0)
    return df


@st.cache_data(show_spinner=False)
def build_pivot_sanction(df_pay: pd.DataFrame) -> pd.DataFrame:
    """Build Pivot_Sanction: FH_clean → aggregated Amount + count."""
    df_pay = df_pay.copy()
    df_pay['FH_clean'] = df_pay['FunctionHead'].apply(parse_function_head)
    df_pay = df_pay[df_pay['FH_clean'].notna()]
    pivot = (
        df_pay.groupby(['FH_clean','FunctionHead'], as_index=False)
        .agg(ExpenditureAmount=('Amount','sum'),
             CountFunctionHead=('Amount','count'))
    )
    # Keep the first original FunctionHead per clean code
    pivot = pivot.sort_values('CountFunctionHead', ascending=False)
    pivot = pivot.drop_duplicates(subset='FH_clean', keep='first')
    return pivot.reset_index(drop=True)


@st.cache_data(show_spinner=False)
def load_agriculture(file_bytes: bytes) -> pd.DataFrame:
    """Load Agriculture xlsx and return rows with valid 15-digit codes."""
    df = pd.read_excel(io.BytesIO(file_bytes), sheet_name=0, header=None, dtype=str)
    df = df[df[COL_CONCAT].notna() & df[COL_CONCAT].str.match(r'^\d{15}$')].copy()
    return df.reset_index(drop=True)


def codes_str(row: pd.Series, cols: list) -> str:
    """Join code values (non-null) with spaces."""
    vals = [str(row[c]).strip() for c in cols
            if c < len(row) and pd.notna(row[c]) and str(row[c]).strip() not in ('', 'nan')]
    return ' '.join(vals) if vals else ''


@st.cache_data(show_spinner=False)
def build_ledger(ag_bytes: bytes, pay_bytes: bytes) -> pd.DataFrame:
    """Merge agriculture + pivot_sanction into final ledger dataframe."""
    df_ag     = load_agriculture(ag_bytes)
    df_pay    = load_xlsb(pay_bytes)
    pivot     = build_pivot_sanction(df_pay)

    # Map expenditure + original FH onto agriculture rows
    fh_map  = pivot.set_index('FH_clean')['FunctionHead'].to_dict()
    exp_map = pivot.set_index('FH_clean')['ExpenditureAmount'].to_dict()

    df_ag['AccountHead']       = df_ag[COL_CONCAT].map(fh_map)
    df_ag['TotalExpenditure']  = df_ag[COL_CONCAT].map(exp_map)

    # Segment code columns
    df_ag['Admin']    = df_ag.apply(lambda r: codes_str(r, ADMIN_CODES),  axis=1)
    df_ag['Programme']= df_ag.apply(lambda r: codes_str(r, PROG_CODES),   axis=1)
    df_ag['Fund']     = df_ag.apply(lambda r: codes_str(r, FUND_CODES),   axis=1)
    df_ag['Economic'] = df_ag.apply(lambda r: codes_str(r, ECON_CODES),   axis=1)
    df_ag['Target']   = df_ag.apply(lambda r: codes_str(r, TARGET_CODES), axis=1)
    df_ag['Recipient']= df_ag.apply(lambda r: codes_str(r, RECIP_CODES),  axis=1)

    # Description columns for charts
    df_ag['AdminDesc']  = df_ag[ADMIN_DESC].fillna('').astype(str).str.strip()
    df_ag['ProgDesc']   = df_ag[PROG_DESC].fillna('').astype(str).str.strip()
    df_ag['FundDesc']   = df_ag[FUND_DESC].fillna('').astype(str).str.strip()
    df_ag['EconDesc']   = df_ag[ECON_DESC].fillna('').astype(str).str.strip()
    df_ag['TargetDesc'] = df_ag[TARGET_DESC].fillna('').astype(str).str.strip()
    df_ag['RecipDesc']  = df_ag[RECIP_DESC].fillna('').astype(str).str.strip()

    # Code columns for filters
    df_ag['AdminCode']  = df_ag[ADMIN_CODES[0]].fillna('').astype(str).str.strip()
    df_ag['ProgCode']   = df_ag[PROG_CODES[1]].fillna('').astype(str).str.strip()
    df_ag['FundCode']   = df_ag[FUND_CODES[0]].fillna('').astype(str).str.strip()
    df_ag['EconCode']   = df_ag[ECON_CODES[2]].fillna('').astype(str).str.strip()

    keep = ['AccountHead','Admin','Programme','Fund','Economic',
            'Target','Recipient','TotalExpenditure',
            'AdminDesc','ProgDesc','FundDesc','EconDesc',
            'TargetDesc','RecipDesc','AdminCode','ProgCode','FundCode','EconCode']
    return df_ag[keep].copy()


# ─────────────────────────────────────────────
# HEADER COMPONENT
# ─────────────────────────────────────────────
def render_header():
    st.markdown("""
    <div class="top-header">
        <div class="header-icon">📊</div>
        <div>
            <div class="header-title">FINANCIAL MONITORING SYSTEM</div>
            <div class="header-subtitle">Government of India — Budget Classification &amp; Expenditure Tracking</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# NAV BAR
# ─────────────────────────────────────────────
def render_nav(active: str):
    pages = {
        "upload":      ("⬆ UPLOAD",      "upload"),
        "expenditure": ("⊞ EXPENDITURE",  "expenditure"),
        "dashboard":   ("📈 DASHBOARD",   "dashboard"),
    }
    cols = st.columns([1, 1, 1, 6])
    labels = list(pages.keys())
    icons  = [v[0] for v in pages.values()]
    for i, (key, (label, _)) in enumerate(pages.items()):
        is_active = (key == active)
        style = ("background:#eef1ff; color:#2341a8; font-weight:700; border-bottom:3px solid #2341a8;"
                 if is_active else
                 "background:white; color:#7a8aab; border-bottom:3px solid transparent;")
        with cols[i]:
            if st.button(label, key=f"nav_{key}",
                         help=f"Go to {key}",
                         use_container_width=True):
                st.session_state['page'] = key
                st.rerun()


# ─────────────────────────────────────────────
# PAGE 1 – UPLOAD
# ─────────────────────────────────────────────
def page_upload():
    st.markdown('<div class="main-content">', unsafe_allow_html=True)

    # Centered heading
    col = st.columns([1,3,1])[1]
    with col:
        st.markdown("""
        <div style="text-align:center; padding: 16px 0 24px;">
            <div style="display:inline-block; background:linear-gradient(135deg,#6c63ff,#9b59b6);
                        border-radius:18px; padding:16px 20px; font-size:30px; margin-bottom:12px;">⬆️</div>
            <div style="font-size:20px;font-weight:800;color:#1a1a2e;letter-spacing:1px;text-transform:uppercase;">
                UPLOAD FINANCIAL DATA</div>
            <div style="color:#2341a8;font-size:13px;margin-top:4px;">
                Upload both data files to process and merge financial records by Function Head.</div>
        </div>
        """, unsafe_allow_html=True)

        # File 1
        st.markdown("""<div class="file-card">
            <div style="display:flex;align-items:center;gap:12px;margin-bottom:12px;">
                <span style="font-size:22px;">📄</span>
                <div>
                    <div class="file-card-title">FILE 1 — SANCTION STATUS DATA</div>
                    <div class="file-card-sub">Contains Function Head, segments, and expenditure amounts</div>
                </div>
            </div>""", unsafe_allow_html=True)
        f1 = st.file_uploader("", type=['xlsb'], key='file1',
                              label_visibility='collapsed')
        if f1:
            st.success(f"✓ {f1.name}")
        st.markdown("</div>", unsafe_allow_html=True)

        # File 2
        st.markdown("""<div class="file-card">
            <div style="display:flex;align-items:center;gap:12px;margin-bottom:12px;">
                <span style="font-size:22px;">📋</span>
                <div>
                    <div class="file-card-title">FILE 2 — BIFURCATION DETAILS</div>
                    <div class="file-card-sub">Contains Function Head bifurcation and segment name mapping</div>
                </div>
            </div>""", unsafe_allow_html=True)
        f2 = st.file_uploader("", type=['xlsx','xls'], key='file2',
                              label_visibility='collapsed')
        if f2:
            st.success(f"✓ {f2.name}")
        st.markdown("</div>", unsafe_allow_html=True)

        # Execute
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("⚡  EXECUTE", key="execute_btn"):
            if not f1 or not f2:
                st.error("Please upload both files before executing.")
            else:
                with st.spinner("Processing data…"):
                    try:
                        pay_bytes = f1.read()
                        ag_bytes  = f2.read()
                        ledger = build_ledger(ag_bytes, pay_bytes)
                        st.session_state['ledger']   = ledger
                        st.session_state['ag_bytes'] = ag_bytes
                        st.session_state['pay_bytes']= pay_bytes
                        st.session_state['page']     = 'expenditure'
                        st.success("✓ Data processed successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error processing files: {e}")

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# PAGE 2 – EXPENDITURE LEDGER
# ─────────────────────────────────────────────
def page_expenditure():
    df = st.session_state.get('ledger')
    if df is None:
        st.warning("No data loaded. Please upload files first.")
        return

    st.markdown('<div class="main-content">', unsafe_allow_html=True)

    # Stats
    n_heads = df['AccountHead'].nunique()
    n_recs  = len(df)

    st.markdown(f"""
    <div class="ledger-header">LEDGER</div>
    <div class="ledger-sub">22: {n_recs} expenditure records across {n_heads} Account Heads</div>
    """, unsafe_allow_html=True)

    # Build display dataframe
    display = df[['AccountHead','Admin','Programme','Fund','Economic',
                  'Target','Recipient','TotalExpenditure']].copy()

    # Format expenditure
    def fmt_inr(v):
        if pd.isna(v) or v == 0:
            return ''
        return f"₹{int(v):,}"

    display['TotalExpenditure'] = display['TotalExpenditure'].apply(fmt_inr)
    display.columns = ['ACCOUNT HEAD','ADMIN','PROGRAMME','FUND','ECONOMIC',
                       'TARGET','RECIPIENT','TOTAL EXPENDITURE']

    # Color-styled HTML table
    def style_table(df_in):
        col_colors = {
            'ACCOUNT HEAD':     '#2341a8',
            'ADMIN':            '#1a73e8',
            'PROGRAMME':        '#9b59b6',
            'FUND':             '#e67e22',
            'ECONOMIC':         '#27ae60',
            'TARGET':           '#1a1a2e',
            'RECIPIENT':        '#1a1a2e',
            'TOTAL EXPENDITURE':'#e67e22',
        }
        hdr_bg = "background:linear-gradient(135deg,#2341a8,#6c63ff);color:white;font-size:11px;font-weight:700;letter-spacing:0.6px;padding:12px 14px;"
        html = f'<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;font-size:12px;">'
        html += '<thead><tr>'
        for c in df_in.columns:
            html += f'<th style="{hdr_bg} text-align:left;">{c}</th>'
        html += '</tr></thead><tbody>'
        for i, row in df_in.iterrows():
            bg = '#fafbff' if i % 2 == 0 else '#ffffff'
            html += f'<tr style="background:{bg}; border-bottom:1px solid #eef0f8;">'
            for c in df_in.columns:
                color = col_colors.get(c, '#1a1a2e')
                html += f'<td style="color:{color};padding:12px 14px;font-weight:{"600" if c=="ACCOUNT HEAD" else "400"};">{row[c]}</td>'
            html += '</tr>'
        html += '</tbody></table></div>'
        return html

    # Search / filter
    search = st.text_input("🔍 Search Account Head", placeholder="Type to filter…", key="ledger_search")
    if search:
        display = display[display['ACCOUNT HEAD'].str.contains(search, case=False, na=False)]

    st.markdown(style_table(display), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# PAGE 3 – SEGMENT DASHBOARD
# ─────────────────────────────────────────────
def page_dashboard():
    df = st.session_state.get('ledger')
    if df is None:
        st.warning("No data loaded. Please upload files first.")
        return

    st.markdown('<div class="main-content">', unsafe_allow_html=True)

    # ── Section title ──────────────────────────
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:18px;">
        <span style="background:linear-gradient(135deg,#6c63ff,#9b59b6);border-radius:8px;
                     padding:6px 10px;font-size:16px;">📊</span>
        <span style="font-size:16px;font-weight:800;color:#1a1a2e;letter-spacing:0.5px;text-transform:uppercase;">
            SEGMENT DASHBOARD</span>
    </div>
    """, unsafe_allow_html=True)

    # ── Filters ────────────────────────────────
    with st.expander("🎛 FILTERS — Select segments to refine charts", expanded=False):
        fc1, fc2, fc3, fc4 = st.columns(4)
        with fc1:
            admin_opts = sorted(df['AdminCode'].dropna().unique().tolist())
            sel_admin  = st.multiselect("Administrative Segment", admin_opts, key="f_admin")
        with fc2:
            prog_opts  = sorted(df['ProgCode'].dropna().unique().tolist())
            sel_prog   = st.multiselect("Programme Segment", prog_opts, key="f_prog")
        with fc3:
            fund_opts  = sorted(df['FundCode'].dropna().unique().tolist())
            sel_fund   = st.multiselect("Fund Segment", fund_opts, key="f_fund")
        with fc4:
            econ_opts  = sorted(df['EconCode'].dropna().unique().tolist())
            sel_econ   = st.multiselect("Economic Segment", econ_opts, key="f_econ")

    # Apply filters
    filtered = df.copy()
    if sel_admin: filtered = filtered[filtered['AdminCode'].isin(sel_admin)]
    if sel_prog:  filtered = filtered[filtered['ProgCode'].isin(sel_prog)]
    if sel_fund:  filtered = filtered[filtered['FundCode'].isin(sel_fund)]
    if sel_econ:  filtered = filtered[filtered['EconCode'].isin(sel_econ)]

    valid_exp = filtered[filtered['TotalExpenditure'].notna() & (filtered['TotalExpenditure'] > 0)]

    # ── KPI cards ──────────────────────────────
    total_exp    = valid_exp['TotalExpenditure'].sum()
    total_fh     = filtered['AccountHead'].nunique()
    avg_exp      = valid_exp['TotalExpenditure'].mean() if len(valid_exp) > 0 else 0

    def fmt_inr_short(v):
        if v >= 1e7:
            return f"₹{v/1e7:.2f} Cr"
        elif v >= 1e5:
            return f"₹{v/1e5:.2f} L"
        return f"₹{int(v):,}"

    k1, k2, k3, k4 = st.columns(4)
    cards = [
        (k1, "TOTAL EXPENDITURE",   fmt_inr_short(total_exp),          "#2341a8", "#3d59d4", "📈"),
        (k2, "TOTAL FUNCTION HEADS",str(total_fh),                     "#7b2ff7", "#9b59b6", "🗂"),
        (k3, "TOTAL SEGMENT RECORDS",str(len(filtered)),               "#1a9654", "#27ae60", "📋"),
        (k4, "AVERAGE EXPENDITURE", fmt_inr_short(avg_exp),            "#c0392b", "#e67e22", "💰"),
    ]
    for col, label, value, c1, c2, icon in cards:
        with col:
            st.markdown(f"""
            <div class="kpi-card" style="background:linear-gradient(135deg,{c1},{c2});">
                <div>
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{value}</div>
                </div>
                <div class="kpi-icon">{icon}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Helper: aggregate by description ───────
    def agg_segment(df_in, desc_col, exp_col='TotalExpenditure', top_n=10):
        sub = df_in[[desc_col, exp_col]].copy()
        sub = sub[sub[exp_col].notna() & (sub[exp_col] > 0) & (sub[desc_col] != '')]
        agg = sub.groupby(desc_col, as_index=False)[exp_col].sum()
        agg = agg.sort_values(exp_col, ascending=False).head(top_n)
        return agg

    # ── Chart palette ──────────────────────────
    PALETTE = px.colors.qualitative.Bold

    def bar_chart(data, x_col, y_col, title, color_seq, orientation='v'):
        if data.empty:
            return go.Figure().add_annotation(text="No data", showarrow=False)
        if orientation == 'h':
            fig = px.bar(data, x=y_col, y=x_col, orientation='h',
                         color=x_col, color_discrete_sequence=color_seq,
                         labels={y_col:'Expenditure (₹)', x_col:''})
            fig.update_layout(showlegend=False, yaxis_categoryorder='total ascending')
        else:
            fig = px.bar(data, x=x_col, y=y_col,
                         color=x_col, color_discrete_sequence=color_seq,
                         labels={y_col:'Expenditure (₹)', x_col:''})
            fig.update_layout(showlegend=False,
                              xaxis_tickangle=-30)
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=10, r=10, t=10, b=50),
            height=300,
            font=dict(family='Inter', size=11),
            yaxis=dict(gridcolor='#f0f2f8', zeroline=False),
            xaxis=dict(gridcolor='#f0f2f8'),
        )
        fig.update_traces(marker_line_width=0)
        return fig

    def donut_chart(data, names_col, values_col, color_seq):
        if data.empty:
            return go.Figure()
        fig = px.pie(data, names=names_col, values=values_col,
                     hole=0.55, color_discrete_sequence=color_seq)
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=0, r=0, t=0, b=0),
            height=300,
            font=dict(family='Inter', size=11),
            legend=dict(orientation='h', yanchor='bottom', y=-0.3,
                        font=dict(size=10)),
        )
        return fig

    # ── Row 1: Admin | Programme ────────────────
    r1c1, r1c2 = st.columns(2)

    with r1c1:
        with st.container():
            st.markdown("""<div class="chart-card">
            <div class="chart-title">
                <span class="chart-dot" style="background:#2341a8;"></span>
                BY ADMINISTRATIVE SEGMENT
            </div>""", unsafe_allow_html=True)
            ag_admin = agg_segment(filtered, 'AdminDesc')
            fig_admin = bar_chart(ag_admin, 'AdminDesc', 'TotalExpenditure', '',
                                  ['#2341a8','#3d59d4','#6c63ff','#8a80ff','#a99ef8','#c4beff'])
            st.plotly_chart(fig_admin, use_container_width=True, config={'displayModeBar': False})
            st.markdown("</div>", unsafe_allow_html=True)

    with r1c2:
        with st.container():
            st.markdown("""<div class="chart-card">
            <div class="chart-title">
                <span class="chart-dot" style="background:#9b59b6;"></span>
                BY PROGRAMME SEGMENT
            </div>""", unsafe_allow_html=True)
            ag_prog = agg_segment(filtered, 'ProgDesc')
            # Use donut if few items, bar otherwise
            if len(ag_prog) <= 5:
                fig_prog = donut_chart(ag_prog, 'ProgDesc', 'TotalExpenditure',
                                       ['#9b59b6','#2341a8','#27ae60','#e67e22','#e74c3c'])
            else:
                fig_prog = bar_chart(ag_prog, 'ProgDesc', 'TotalExpenditure', '',
                                     ['#9b59b6','#a569bd','#c39bd3','#d2b4de'])
            st.plotly_chart(fig_prog, use_container_width=True, config={'displayModeBar': False})
            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Row 2: Fund | Economic ──────────────────
    r2c1, r2c2 = st.columns(2)

    with r2c1:
        with st.container():
            st.markdown("""<div class="chart-card">
            <div class="chart-title">
                <span class="chart-dot" style="background:#27ae60;"></span>
                BY FUND SEGMENT
            </div>""", unsafe_allow_html=True)
            ag_fund = agg_segment(filtered, 'FundDesc')
            fig_fund = bar_chart(ag_fund, 'FundDesc', 'TotalExpenditure', '',
                                 ['#27ae60','#1e8449','#2ecc71','#82e0aa','#e67e22','#f39c12'])
            st.plotly_chart(fig_fund, use_container_width=True, config={'displayModeBar': False})
            st.markdown("</div>", unsafe_allow_html=True)

    with r2c2:
        with st.container():
            st.markdown("""<div class="chart-card">
            <div class="chart-title">
                <span class="chart-dot" style="background:#e67e22;"></span>
                BY ECONOMIC SEGMENT
            </div>""", unsafe_allow_html=True)
            ag_econ = agg_segment(filtered, 'EconDesc', top_n=12)
            fig_econ = bar_chart(ag_econ, 'EconDesc', 'TotalExpenditure', '',
                                 ['#e67e22','#f39c12','#f8c471','#1a73e8','#2ecc71','#e74c3c',
                                  '#9b59b6','#1abc9c','#34495e','#e91e63','#00bcd4','#8bc34a'],
                                 orientation='h')
            st.plotly_chart(fig_econ, use_container_width=True, config={'displayModeBar': False})
            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MAIN ROUTER
# ─────────────────────────────────────────────
def main():
    if 'page' not in st.session_state:
        st.session_state['page'] = 'upload'

    render_header()

    # Horizontal nav
    st.markdown('<div style="background:white;border-bottom:1px solid #e8ecf4;">', unsafe_allow_html=True)
    render_nav(st.session_state['page'])
    st.markdown('</div>', unsafe_allow_html=True)

    # Route
    p = st.session_state['page']
    if   p == 'upload':      page_upload()
    elif p == 'expenditure': page_expenditure()
    elif p == 'dashboard':   page_dashboard()


if __name__ == '__main__':
    main()
