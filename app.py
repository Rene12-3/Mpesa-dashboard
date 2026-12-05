"""Monday Brand Analysis 01 - M-PESA FY22-FY25 Revenue Intelligence."""
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="M-PESA | Where is the Growth Coming From?", page_icon="💚", layout="wide")

CATS = ["Consumer Transfers", "Withdrawals", "Business Payments", "Global Payments", "Financial Services"]
WF = ["Consumer Transfers", "Business Payments", "Withdrawals", "Global Payments", "Financial Services"]
COL = {"Consumer Transfers": "#0B5D32", "Business Payments": "#C9A24B", "Withdrawals": "#8FBF8A",
       "Global Payments": "#5A5A55", "Financial Services": "#BFDCB8"}
GREEN, DEEP, GOLD, CORAL = "#12803F", "#0B4B2C", "#C9A24B", "#D9685B"
REPORTED_FY25_GROWTH = {"Consumer Transfers": 19.7, "Withdrawals": -1.3,
                        "Business Payments": 27.4, "Global Payments": 12.1,
                        "Financial Services": 5.7}
DEFAULTS = {"fy": "All Years", "cat": "All Categories", "per": "4Y", "pres": False}


@st.cache_data
def load() -> pd.DataFrame:
    df = pd.read_csv(Path(__file__).parent / "data" / "mpesa_revenue.csv")
    df["Computed Total"] = df[CATS].sum(axis=1).round(2)
    return df


df = load()
YEARS = df["Year"].tolist()
for k, v in DEFAULTS.items():
    st.session_state.setdefault(k, v)


def reset():
    for k, v in DEFAULTS.items():
        st.session_state[k] = v


def val(year, cols):
    return float(df.loc[df.Year == year, cols].sum(axis=1).iloc[0])


def pct(a, b):
    return (a / b - 1) * 100


hide_sb = "[data-testid=stSidebar],[data-testid=stSidebarCollapsedControl]{display:none}" if st.session_state.pres else ""
st.markdown(f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,700&family=Inter:wght@400;500;600&display=swap');
html,body,.stApp{{font-family:Inter,sans-serif;color:#2B2B2B}}
.stApp{{background:linear-gradient(135deg,#FBF6EA,#F2E9D0)}}
header[data-testid=stHeader]{{display:none}}
.block-container{{padding:1rem 2rem 0;max-width:1600px}}
[data-testid=stSidebar]{{background:linear-gradient(180deg,#0B4B2C,#062b1a)}}
[data-testid=stSidebar] *{{color:#F5EBCB}}
[data-testid=stSidebar] [data-testid=stSelectbox] div{{background:#0f5c36!important}}[data-testid=stSidebar] [data-testid=stSelectbox] div div div{{border-radius:10px}}[data-testid=stSidebar] [data-testid=stSelectbox] input,[data-testid=stSidebar] [data-testid=stSelectbox] div{{color:#F5EBCB!important}}[data-testid=stSidebar] [data-testid=stSelectbox] svg{{fill:#F4DC94!important}}
[data-testid=stRadio] [role=radio][aria-checked=true]>div:first-child{{background:#C9A24B!important;border-color:#C9A24B!important}}
[data-testid=stSidebar] .stButton button{{background:linear-gradient(135deg,#F4DC94,#C9A24B);border:0;border-radius:12px;font-weight:700}}
[data-testid=stSidebar] .stButton button p{{color:#3a2a05!important}}
{hide_sb}
div[data-testid=stVerticalBlockBorderWrapper]{{background:#FFFCF4;border:1px solid rgba(201,162,75,.45)!important;border-radius:16px;box-shadow:0 4px 14px rgba(70,50,10,.08)}}
.brand{{font-family:'Playfair Display',serif;font-size:27px;font-weight:700;letter-spacing:.3px}}
.brand b{{color:#7ED492}}.pill{{display:inline-block;background:linear-gradient(135deg,#F4DC94,#C9A24B);color:#3a2a05!important;font-weight:700;font-size:11px;letter-spacing:1px;padding:5px 14px;border-radius:999px;margin:8px 0 14px}}
.gl{{height:1px;background:rgba(201,162,75,.6);margin:6px 0 14px}}
.phone{{width:92px;height:150px;margin:26px auto 6px;border:3px solid #E7D49A;border-radius:20px;background:radial-gradient(circle at 50% 30%,#1fa65a,#0B4B2C);display:grid;place-items:center;box-shadow:0 0 28px rgba(80,200,120,.35)}}
.phone span{{font-weight:700;font-size:13px}}.cap{{text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-size:13px}}
.hero{{position:relative;padding:6px 0 4px;overflow:hidden;min-height:170px}}.hero>div{{position:relative;z-index:1}}
.hero svg{{position:absolute;right:0;bottom:0;height:100%;width:55%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 45%);mask-image:linear-gradient(90deg,transparent,#000 45%)}}
.eye{{color:#B28A2E;font-weight:600;font-size:13px;letter-spacing:1.5px}}
.h1{{font-family:'Playfair Display',serif;font-size:50px;font-weight:700;line-height:1;margin:4px 0;color:#1d1d1b}}
.h2{{font-family:'Playfair Display',serif;font-style:italic;font-size:32px;font-weight:700;color:#0B4B2C;margin:0}}
.sub{{font-size:15px;margin:4px 0 8px}}
.kpi{{display:flex;gap:14px;align-items:center;background:#FFFCF4;border:1px solid rgba(201,162,75,.5);border-radius:16px;padding:16px 18px;min-height:112px;box-shadow:0 4px 14px rgba(70,50,10,.08)}}
.kpi.hero{{background:linear-gradient(135deg,#0B4B2C,#12633a);color:#fff;border:1px solid #C9A24B;box-shadow:0 8px 22px rgba(11,75,44,.35)}}
.ic{{font-size:30px}}.kl{{font-size:13px;opacity:.8}}.kv{{font-family:'Playfair Display',serif;font-size:27px;font-weight:700;line-height:1.15}}
.kpi.hero .kv{{font-size:36px;color:#F4DC94}}.ks{{font-size:13px;font-weight:600}}.kpi.hero .ks{{color:#F4DC94}}
.ch{{background:linear-gradient(90deg,#0B4B2C,#12633a);color:#fff;font-family:'Playfair Display',serif;font-weight:700;font-size:17px;padding:9px 16px;border-radius:12px;margin-bottom:4px}}
.lg div{{display:flex;align-items:center;gap:8px;font-size:13px;margin:7px 0}}.lg i{{width:11px;height:11px;border-radius:50%;flex:none}}.lg b{{margin-left:auto}}
.ins{{display:flex;gap:12px;padding:11px;margin-bottom:9px;border-radius:12px;background:#F6EFDB}}.ins .ic{{font-size:22px}}
.ins b{{font-size:14px}}.ins .n{{color:#B28A2E;font-weight:700;font-size:13px}}.ins small{{display:block;color:#555}}
.summary-grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:10px 0 14px}}
.summary-card{{background:#FFFCF4;border:1px solid rgba(201,162,75,.45);border-radius:14px;padding:13px 16px;min-height:95px}}
.summary-card b{{display:block;color:#0B4B2C;margin-bottom:5px;font-size:14px}}.summary-card small{{color:#555;line-height:1.45}}
.note{{font-size:12px;color:#69675f;margin:-4px 0 12px}}
.implications{{padding:12px 14px;border-radius:12px;background:#F6EFDB;margin:8px 0;font-size:13px;line-height:1.5}}
table.t{{width:100%;border-collapse:collapse;font-size:12.5px}}table.t th{{color:#0B4B2C;border-bottom:2px solid #C9A24B;padding:6px 4px;text-align:right}}
table.t td{{padding:6px 4px;text-align:right;border-bottom:1px solid #E9DFC3}}table.t tr:nth-child(even) td{{background:#F6EFDB}}
table.t th:first-child,table.t td:first-child{{text-align:left;font-weight:600}}table.t tr.sel td{{background:#EBDCA5}}
.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:14px;font-size:12px;font-style:italic}}
.foot div:last-child{{background:linear-gradient(90deg,transparent,#0B4B2C 25%);color:#F4DC94;padding:9px 22px 9px 70px;font-family:'Playfair Display',serif;font-size:14px}}
</style>""", unsafe_allow_html=True)

# ---------------- sidebar ----------------
sb = st.sidebar
sb.markdown('<svg viewBox="0 0 220 44" width="100%"><path d="M8 30 Q50 -6 120 10" fill="none" stroke="#E4262B" stroke-width="4" stroke-linecap="round"/><text x="22" y="36" font-family="Playfair Display,serif" font-style="italic" font-weight="700" font-size="30" fill="#fff">Safaricom</text></svg><div class="brand" style="font-family:Inter;font-weight:800;letter-spacing:1px">M<span style="color:#E4262B">-</span><b>PESA</b></div><span class="pill">BRAND ANALYSIS 01</span><div class="gl"></div>', unsafe_allow_html=True)
sb.markdown("**Filters**")
if not st.session_state.pres:
    sb.selectbox("Financial Year", ["All Years"] + YEARS, key="fy")
    sb.selectbox("Revenue Category", ["All Categories"] + CATS, key="cat")
    sb.button("↺  Reset Filters", on_click=reset, width="stretch")
sb.markdown('<div style="margin-top:18px"><svg viewBox="0 0 200 250" width="100%"><defs><radialGradient id="pg" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#2fbf6c"/><stop offset="1" stop-color="#0B4B2C"/></radialGradient></defs><ellipse cx="100" cy="150" rx="95" ry="38" fill="none" stroke="#7ED492" stroke-width="3" opacity=".6" transform="rotate(-18 100 150)"/><ellipse cx="100" cy="160" rx="80" ry="28" fill="none" stroke="#C9A24B" stroke-width="2" opacity=".7" transform="rotate(-18 100 160)"/><rect x="55" y="20" width="90" height="190" rx="16" fill="#0c1a12" stroke="#E7D49A" stroke-width="3"/><rect x="61" y="30" width="78" height="170" rx="11" fill="url(#pg)"/><text x="100" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">M-PESA</text><circle cx="100" cy="112" r="22" fill="#fff" opacity=".95"/><path d="M89 112l8 8 15-17" stroke="#12803F" stroke-width="5" fill="none" stroke-linecap="round"/><text x="100" y="156" text-anchor="middle" font-size="10" fill="#F4DC94">Transaction</text><text x="100" y="170" text-anchor="middle" font-size="10" fill="#F4DC94">Successful!</text></svg></div><div class="cap">Connecting Kenya,<br>Empowering Lives</div>', unsafe_allow_html=True)

# ---------------- state & calculations ----------------
fy, cat = st.session_state.fy, st.session_state.cat
y = YEARS[-1] if fy == "All Years" else fy
i = YEARS.index(y)
prev = YEARS[i - 1] if i else None
sel = CATS if cat == "All Categories" else [cat]
all_cats = len(sel) == len(CATS)
cur = val(y, sel)
rep = df.loc[df.Year == y, "reported_total"].iloc[0]
is_reported = all_cats and pd.notna(rep)
rev = float(rep) if is_reported else cur
yoy_calc = pct(cur, val(prev, sel)) if prev else None
reported_yoy = df.loc[df.Year == y, "reported_yoy"].iloc[0]
yoy = float(reported_yoy) if all_cats and pd.notna(reported_yoy) else yoy_calc
growth_base = float(df.loc[df.Year == "FY22", "reported_total"].iloc[0]) if all_cats else val("FY22", sel)
growth_end = rev if all_cats else cur
g3 = pct(growth_end, growth_base) if prev else None
cagr = ((growth_end / growth_base) ** (1 / i) - 1) * 100 if i > 0 else None
row = df[df.Year == y][CATS].iloc[0]
big = row.idxmax()
share = row[big] / row.sum() * 100
if prev:
    gr = (row / df[df.Year == prev][CATS].iloc[0] - 1) * 100
    fast = gr.idxmax()
    if all_cats and y == "FY25":
        fast = max(REPORTED_FY25_GROWTH, key=REPORTED_FY25_GROWTH.get)
    fast_growth = REPORTED_FY25_GROWTH[fast] if all_cats and y == "FY25" else gr[fast]
else:
    fast, fast_growth = None, None

# ---------------- header ----------------
bl = "".join(f'<rect x="{x}" y="{150 - h}" width="{w}" height="{h}" fill="url(#g)" opacity=".9"/>' for x, w, h in
             [(250, 22, 60), (276, 18, 85), (298, 26, 70), (328, 16, 105), (348, 22, 80), (440, 20, 90), (464, 26, 64), (494, 22, 78)])
sky = ('<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a9660"/><stop offset="1" stop-color="#0B4B2C"/></linearGradient>'
       '<radialGradient id="s" cx=".72" cy=".4" r=".45"><stop offset="0" stop-color="#F4DC94" stop-opacity=".9"/><stop offset="1" stop-color="#F4DC94" stop-opacity="0"/></radialGradient></defs>'
       '<rect width="520" height="170" fill="url(#s)"/><path d="M60 160 C200 160 300 90 430 6" fill="none" stroke="#C9A24B" stroke-width="3"/>' + bl +
       '<rect x="396" y="40" width="13" height="110" fill="url(#g)"/><ellipse cx="402" cy="38" rx="17" ry="10" fill="url(#g)"/><rect x="401" y="10" width="2.5" height="28" fill="#0B4B2C"/>'
       '<path d="M0 170V152Q60 132 130 150T270 148T420 150T520 142V170Z" fill="#0B4B2C"/><ellipse cx="80" cy="150" rx="40" ry="14" fill="#1d7a46"/><ellipse cx="150" cy="154" rx="30" ry="10" fill="#146b3b"/>')
c1, c2 = st.columns([6, 1])
c1.markdown(f"""<div class="hero"><svg viewBox="0 0 520 170" preserveAspectRatio="xMaxYMax meet">{sky}</svg>
<div class="eye">MONDAY BRAND ANALYSIS &nbsp;·&nbsp; EPISODE 01</div><div class="h1">M-PESA</div>
<div class="h2">Where is the Growth Coming From?</div><div class="sub">FY22 – FY25 Revenue Intelligence</div></div>""", unsafe_allow_html=True)
c2.toggle("Presentation mode", key="pres")
if st.session_state.pres:
    p1, p2, p3 = st.columns([1, 1, 5])
    p1.selectbox("Financial Year", ["All Years"] + YEARS, key="fy")
    p2.selectbox("Revenue Category", ["All Categories"] + CATS, key="cat")
    p3.caption("Presentation mode · Use these controls before or during recording; switch Presentation mode off to restore the sidebar.")

# ---------------- KPI cards ----------------
def kpi(label, value, sub, icon, hero=False):
    return f'<div class="kpi {"hero" if hero else ""}"><div class="ic">{icon}</div><div><div class="kl">{label}</div><div class="kv">{value}</div><div class="ks">{sub}</div></div></div>'


k = st.columns([1.3, 1, 1, 1])
k[0].markdown(kpi(f"{y} Revenue" + (" (reported)" if is_reported else " (category sum)" if all_cats else f" · {cat}"), f"KSh {rev:.2f}B",
                  f"▲ {yoy:+.1f}% YoY" if yoy is not None else "Base year", "📊", True), unsafe_allow_html=True)
k[1].markdown(kpi("Cumulative Growth", f"{g3:+.1f}%" if g3 is not None else "n/a",
                  f"FY22 to {y} · CAGR {cagr:+.1f}%" if cagr is not None else "FY22 base year", "📈"), unsafe_allow_html=True)
k[2].markdown(kpi("Largest Category", big, f"KSh {row[big]:.2f}B ({share:.1f}%)", "👥"), unsafe_allow_html=True)
k[3].markdown(kpi("Fastest-Growing Category", fast if prev else "n/a", f"{fast_growth:+.1f}% reported YoY" if all_cats and y == "FY25" else f"{fast_growth:+.1f}% calculated YoY" if prev else "Base year", "🚀"), unsafe_allow_html=True)
if is_reported:
    st.caption(f"FY25 published Kenya M-PESA revenue is KSh {rev:.2f}B (+{yoy:.1f}% reported YoY). The rounded category values sum to KSh {cur:.2f}B (+{yoy_calc:.1f}% calculated YoY).")

st.markdown('<div class="summary-grid"><div class="summary-card"><b>1 · Growth accelerated through FY24</b><small>Published revenue rose from KSh 107.69B in FY22 to KSh 161.12B in FY25: +49.6% cumulative, about +14.4% CAGR.</small></div><div class="summary-card"><b>2 · Two categories led the FY25 increase</b><small>Consumer Transfers and Business Payments contributed KSh 10.36B and KSh 10.44B of the KSh 21.18B category-sum increase (98.2%).</small></div><div class="summary-card"><b>3 · Growth was uneven</b><small>Withdrawals declined KSh 0.49B (−1.3%); the other listed categories grew. The dataset shows what changed, not why.</small></div></div>', unsafe_allow_html=True)
st.markdown('<div class="note">Published totals and category-sum calculations are shown separately because source categories are rounded to KSh 0.01B.</div>', unsafe_allow_html=True)

# ---------------- trend + composition ----------------
def card_head(t):
    st.markdown(f'<div class="ch">{t}</div>', unsafe_allow_html=True)


LAY = dict(template="plotly_white", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(family="Inter", size=12, color="#2B2B2B"),
           margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", y=1.12, x=0.5, xanchor="center"))
left, right = st.columns([1.35, 1])
with left, st.container(border=True):
    card_head("M-PESA Revenue Trend" + ("" if all_cats else f" · {cat}"))
    st.radio("Period", ["1Y", "2Y", "3Y", "4Y"], key="per", horizontal=True, label_visibility="collapsed")
    n = int(st.session_state.per[0])
    yrs = YEARS[-n:]
    tot = pd.Series({v: val(v, sel) for v in YEARS})
    yo = tot.pct_change() * 100
    fig = go.Figure()
    fig.add_bar(x=yrs, y=[tot[v] for v in yrs], name="Revenue (KSh B)", marker_color=[GREEN if v == y else DEEP for v in yrs],
                text=[f"{tot[v]:.2f}" for v in yrs], textposition="inside", insidetextanchor="end", textfont=dict(color="#FBF6EA", size=13), hovertemplate="%{x}: KSh %{y:.2f}B<extra></extra>")
    fig.add_scatter(x=yrs, y=[yo[v] for v in yrs], yaxis="y2", name="YoY growth", mode="lines+markers+text", line=dict(color=GOLD, width=3),
                    text=[f"{yo[v]:.1f}%" if pd.notna(yo[v]) else "" for v in yrs], textposition="top center",
                    hovertemplate="%{x}: %{y:.1f}% YoY<extra></extra>")
    fig.update_layout(**LAY, height=390 if st.session_state.pres else 340, yaxis=dict(range=[0, tot.max() * 1.3], gridcolor="#EFE6CC", title="KSh billions", tickfont=dict(color="#555"), title_font=dict(color="#555")),
                      yaxis2=dict(overlaying="y", side="right", range=[-40, 32], showgrid=False, tickvals=[0, 10, 20, 30], ticksuffix="%", tickfont=dict(color="#555")))
    st.plotly_chart(fig, width="stretch")

with right, st.container(border=True):
    card_head(f"Revenue Composition ({y})")
    vals = [val(y, [c]) for c in CATS]
    fig = go.Figure(go.Pie(labels=CATS, values=vals, hole=0.62, sort=False, marker=dict(colors=[COL[c] for c in CATS], line=dict(color="#FFFCF4", width=2)),
                           pull=[0.07 if c == cat else 0 for c in CATS], textinfo="percent", textposition="outside", hovertemplate="%{label}<br>KSh %{value:.2f}B (%{percent})<extra></extra>"))
    fig.update_layout(**{**LAY, "margin": dict(l=40, r=50, t=20, b=20)}, height=390 if st.session_state.pres else 340, showlegend=False,
                      annotations=[dict(text=f"<b>KSh {sum(vals):.2f}B</b><br>Category sum", showarrow=False, font=dict(size=15))])
    d1, d2 = st.columns([1.2, 1])
    d1.plotly_chart(fig, width="stretch")
    d2.markdown('<div class="lg" style="padding-top:60px">' + "".join(
        f'<div><i style="background:{COL[c]}"></i>{c}<b>{v:.2f}B</b></div>' for c, v in zip(CATS, vals)) + "</div>", unsafe_allow_html=True)

# ---------------- waterfall + insights + table ----------------
deltas = {c: val(y, [c]) - val(prev, [c]) for c in WF if c in sel} if prev else {}
total_d = sum(deltas.values())
ranked = sorted(deltas.items(), key=lambda kv: kv[1], reverse=True)
top2 = sum(d for _, d in ranked[:2])
wf_title = ("Two Categories Drove Most of the Increase" if len(deltas) > 2 and total_d > 0 and top2 / total_d >= 0.5
            else "Category Contributions to the Change in Revenue")
wl, wr = st.columns([1.5, 1])
with wl, st.container(border=True):
    card_head(wf_title + (f" ({prev} → {y})" if prev else ""))
    if not prev:
        st.info("FY22 is the base year, so there is no prior-year change to show. Pick FY23, FY24 or FY25.")
    else:
        xs, base, ys, cols, cum = list(deltas) + ["Net category change"], [], list(deltas.values()) + [total_d], [], 0.0
        for d in deltas.values():
            base.append(cum); cols.append(GREEN if d >= 0 else CORAL); cum += d
        base.append(0); cols.append(GOLD)
        fig = go.Figure(go.Bar(x=xs, y=ys, base=base, marker_color=cols, text=[f"{v:+.2f}" if v >= 0 else f"({abs(v):.2f})" for v in ys],
                               textposition="outside", cliponaxis=False, hovertemplate="%{x}: %{y:+.2f}B<extra></extra>"))
        fig.update_layout(**LAY, height=300, yaxis=dict(gridcolor="#EFE6CC", title="Change (KSh B)", range=[min(0, min(base)) - 1, max(max(b + v for b, v in zip(base, ys)), total_d) * 1.2 + 1]))
        st.plotly_chart(fig, width="stretch")
        st.caption("Contributions are calculated from rounded category values; the net category change can differ slightly from the change in published totals.")

with wr, st.container(border=True):
    st.markdown('<div class="ch">★ MANAGEMENT FOLLOW-UP</div>', unsafe_allow_html=True)
    ins = []
    if prev:
        ins.append(("📈", f"Revenue grew {g3:+.1f}% from FY22 to {y}", f"KSh {val('FY22', sel):.2f}B → KSh {cur:.2f}B",
                    "Sum of the selected categories; shows what changed, not why."))
        if len(deltas) > 1 and total_d > 0:
            (a, da), (b, db) = ranked[0], ranked[1]
            ins.append(("💼", f"{a} and {b} added {top2 / total_d * 100:.0f}% of the {prev}→{y} increase",
                        f"+{da:.2f}B and +{db:.2f}B of +{total_d:.2f}B", "Concentration of growth; the drivers need further investigation."))
        dec = [(c, d) for c, d in deltas.items() if d < 0]
        ins.append(("📉", f"{dec[0][0]} declined by {abs(dec[0][1]):.2f}B ({pct(val(y, [dec[0][0]]), val(prev, [dec[0][0]])):.1f}%)" if dec else f"No selected category declined in {y}",
                    f"{prev}→{y}" if dec else "All changes positive", "Revenue fell while the total grew; causes are not in this dataset." if dec else "Based on the selected categories."))
    else:
        ins.append(("📊", "FY22 is the base year", f"KSh {cur:.2f}B", "Choose a later year to see growth insights."))
    st.markdown("".join(f'<div class="ins"><div class="ic">{a}</div><div><b>{b}</b><div class="n">{c}</div><small>{d}</small></div></div>' for a, b, c, d in ins), unsafe_allow_html=True)
    st.markdown('<div class="implications"><b>Questions for management</b><br>What usage, pricing, or customer mix explains the gains in transfers and business payments? What explains the withdrawals decline? This revenue-only dataset cannot answer those questions.</div>', unsafe_allow_html=True)

with st.container(border=True):
    card_head("Data Preview (KSh billions)")
    hdr = "<tr><th>Financial Year</th>" + "".join(f"<th>{c}</th>" for c in CATS) + "<th>Category sum</th><th>Published total</th></tr>"
    body = "".join(f'<tr class="{"sel" if r.Year == y else ""}"><td>{r.Year}</td>' + "".join(f"<td>{getattr(r, c.replace(' ', '_')):,.2f}</td>" for c in CATS)
                   + f"<td>{r.Computed_Total:,.2f}</td><td>{r.reported_total:,.2f}</td></tr>" for r in df.rename(columns=lambda c: c.replace(" ", "_")).itertuples())
    st.markdown(f'<table class="t">{hdr}{body}</table>', unsafe_allow_html=True)

with st.expander("Methodology & data notes"):
    st.markdown("- Published Kenya M-PESA totals (KSh billions): FY22 107.69, FY23 117.19, FY24 139.91, FY25 161.12. FY25 published growth was +15.2%.\n"
                "- Rounded category values sum to 107.70, 117.19, 139.92 and 161.10; calculated growth from these sums is +15.1% in FY25. Category-level reported FY25 growth includes Business Payments +27.4%; rounded-value calculation is +27.3%.\n"
                "- Cumulative growth/CAGR uses published totals when all categories are selected, and category sums when filtered. Chart contributions use rounded category values. Reported totals may differ slightly due to rounding and reporting scope.")
st.markdown('<div class="foot"><div>Sources: <a href="https://www.safaricom.co.ke/images/Downloads/FY24-Results-Booklet-9-May-2024.pdf" target="_blank">FY24 Results Booklet</a> · <a href="https://www.safaricom.co.ke/images/Downloads/FY25-Press-Release_May-9-2025.pdf" target="_blank">FY25 Results</a>. Figures in KSh billions.</div><div>Turning Data into Business Insight</div></div>', unsafe_allow_html=True)

