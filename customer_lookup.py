import streamlit as st
import pandas as pd
import altair as alt
from datetime import date, timedelta

st.set_page_config(
    page_title="Customer Intelligence",
    page_icon="🔍",
    layout="wide",
)

# ── Styling ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* ── Lookup tab ── */
    .customer-card {
        background: #f8f9fa;
        border-radius: 12px;
        padding: 24px 28px;
        border-left: 5px solid #1f77b4;
        margin-bottom: 20px;
    }
    .card-title  { font-size: 22px; font-weight: 700; margin-bottom: 4px; }
    .card-id     { color: #6c757d; font-size: 14px; margin-bottom: 16px; }
    .tier-gold   { background:#ffd700; color:#333; padding:3px 10px; border-radius:12px; font-weight:600; font-size:13px; }
    .tier-silver { background:#c0c0c0; color:#333; padding:3px 10px; border-radius:12px; font-weight:600; font-size:13px; }
    .tier-bronze { background:#cd7f32; color:#fff; padding:3px 10px; border-radius:12px; font-weight:600; font-size:13px; }
    .health-high { color: #28a745; font-weight: 700; }
    .health-mid  { color: #fd7e14; font-weight: 700; }
    .health-low  { color: #dc3545; font-weight: 700; }
    .metric-label   { color: #6c757d; font-size: 12px; text-transform: uppercase; letter-spacing: .05em; }
    .metric-value   { font-size: 16px; font-weight: 600; margin-top: 2px; }
    .section-divider{ border-top: 1px solid #dee2e6; margin: 16px 0; }
    .expiring-soon  { color: #dc3545; font-weight: 600; }

    /* ── Dashboard tab ── */
    .kpi-card {
        background: #0d1117;
        border-radius: 14px;
        padding: 22px 24px;
        border: 1px solid #21262d;
        text-align: center;
    }
    .kpi-label { color: #8b949e; font-size: 12px; text-transform: uppercase; letter-spacing: .08em; margin-bottom: 8px; }
    .kpi-value { color: #f0f6fc; font-size: 32px; font-weight: 700; line-height: 1; }
    .kpi-sub   { color: #8b949e; font-size: 12px; margin-top: 6px; }
    .kpi-red   { color: #f85149; }
    .kpi-green { color: #3fb950; }

    .section-header {
        font-size: 16px;
        font-weight: 600;
        color: #1a1a2e;
        letter-spacing: .02em;
        margin-bottom: 4px;
        margin-top: 8px;
    }

    .health-band {
        border-radius: 10px;
        padding: 16px 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 10px;
    }
    .hb-label { font-weight: 600; font-size: 15px; }
    .hb-count { font-size: 28px; font-weight: 800; }
    .hb-pct   { font-size: 12px; opacity: .8; }

    .expiry-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 10px 0;
        border-bottom: 1px solid #f0f0f0;
    }
    .expiry-company { font-weight: 600; font-size: 14px; }
    .expiry-meta    { color: #6c757d; font-size: 12px; }
    .expiry-days    { font-size: 13px; font-weight: 700; border-radius: 8px; padding: 3px 10px; }
    .days-critical  { background: #fde8e8; color: #c0392b; }
    .days-warning   { background: #fef3cd; color: #856404; }
</style>
""", unsafe_allow_html=True)


# ── Data ─────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("customer_data.csv")
    df["Contract End Date"] = pd.to_datetime(df["Contract End Date"])
    df["Last Activity Date"] = pd.to_datetime(df["Last Activity Date"])
    df["Contract Value"] = pd.to_numeric(df["Contract Value"])
    return df

df = load_data()
today = date.today()


# ── Helpers ───────────────────────────────────────────────────────────────────
def tier_badge(tier):
    return f'<span class="tier-{tier.lower()}">{tier}</span>'

def health_color(score):
    if score >= 8:   return "health-high"
    elif score >= 6: return "health-mid"
    return "health-low"

def days_until(dt):
    return (dt.date() - today).days

def render_customer_card(row):
    days_left = days_until(row["Contract End Date"])
    expiry_class = "expiring-soon" if days_left <= 90 else ""
    expiry_label = f" ⚠ {days_left}d left" if days_left <= 90 else f"  ({days_left}d)"
    h_class = health_color(row["Health Score"])

    st.markdown(f"""
    <div class="customer-card">
        <div class="card-title">{row['Company Name']} &nbsp; {tier_badge(row['Tier'])}</div>
        <div class="card-id">{row['Customer ID']} &middot; {row['Industry']} &middot; {row['Region']}</div>
        <div class="section-divider"></div>
        <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:16px;">
            <div><div class="metric-label">Account Owner</div><div class="metric-value">{row['Account Owner']}</div></div>
            <div><div class="metric-label">Contract Value</div><div class="metric-value">${row['Contract Value']:,.0f}</div></div>
            <div><div class="metric-label">Contract End</div><div class="metric-value {expiry_class}">{row['Contract End Date'].strftime('%b %d, %Y')}{expiry_label}</div></div>
            <div><div class="metric-label">Last Activity</div><div class="metric-value">{row['Last Activity Date'].strftime('%b %d, %Y')}</div></div>
        </div>
        <div style="display:grid; grid-template-columns: repeat(3, 1fr); gap:16px; margin-top:14px;">
            <div><div class="metric-label">Health Score</div><div class="metric-value"><span class="{h_class}">{row['Health Score']} / 10</span></div></div>
            <div><div class="metric-label">Open Tickets</div><div class="metric-value">{row['Open Tickets']}</div></div>
            <div><div class="metric-label">NPS Score</div><div class="metric-value">{row['NPS Score']}</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Tabs ──────────────────────────────────────────────────────────────────────
tab_dash, tab_lookup = st.tabs(["📊  Dashboard", "🔍  Customer Lookup"])


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 — DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
with tab_dash:
    st.markdown("## Portfolio Overview")
    st.caption(f"As of {today.strftime('%B %d, %Y')}  ·  {len(df)} accounts")
    st.markdown("<br>", unsafe_allow_html=True)

    # ── KPI row ──────────────────────────────────────────────────────────────
    total_customers   = len(df)
    total_aum         = df["Contract Value"].sum()
    avg_health        = df["Health Score"].mean()
    at_risk           = (df["Health Score"] < 6).sum()
    at_risk_pct       = at_risk / total_customers * 100

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Total Customers</div>
            <div class="kpi-value">{total_customers}</div>
            <div class="kpi-sub">Active accounts</div>
        </div>""", unsafe_allow_html=True)
    with k2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Total AUM</div>
            <div class="kpi-value">${total_aum/1_000_000:.1f}M</div>
            <div class="kpi-sub">Total contract value</div>
        </div>""", unsafe_allow_html=True)
    with k3:
        health_cls = "kpi-green" if avg_health >= 7 else "kpi-red"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Avg Health Score</div>
            <div class="kpi-value <span class='{health_cls}'>{avg_health:.1f}<span class='kpi-sub' style='font-size:18px'>/10</span></div>
            <div class="kpi-sub">Portfolio average</div>
        </div>""", unsafe_allow_html=True)
    with k4:
        risk_cls = "kpi-red" if at_risk > 0 else "kpi-green"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Customers at Risk</div>
            <div class="kpi-value <span class='{risk_cls}'>{at_risk}</div>
            <div class="kpi-sub">{at_risk_pct:.0f}% of portfolio · Health &lt; 6</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts row ───────────────────────────────────────────────────────────
    col_pie, col_bar = st.columns(2)

    with col_pie:
        st.markdown('<div class="section-header">Customers by Tier</div>', unsafe_allow_html=True)
        tier_counts = df.groupby("Tier").size().reset_index(name="Count")
        tier_order  = ["Gold", "Silver", "Bronze"]
        tier_colors = {"Gold": "#F5C518", "Silver": "#A8A9AD", "Bronze": "#CD7F32"}

        donut = (
            alt.Chart(tier_counts)
            .mark_arc(innerRadius=70, outerRadius=130, stroke="#fff", strokeWidth=2)
            .encode(
                theta=alt.Theta("Count:Q"),
                color=alt.Color(
                    "Tier:N",
                    scale=alt.Scale(domain=tier_order, range=[tier_colors[t] for t in tier_order]),
                    legend=alt.Legend(orient="bottom", direction="horizontal", titleFontSize=12),
                ),
                tooltip=["Tier:N", "Count:Q"],
            )
        )
        labels = (
            alt.Chart(tier_counts)
            .mark_text(radius=105, fontSize=14, fontWeight="bold", color="white")
            .encode(
                theta=alt.Theta("Count:Q", stack=True),
                text=alt.Text("Count:Q"),
            )
        )
        st.altair_chart((donut + labels).properties(height=320), width="stretch")

    with col_bar:
        st.markdown('<div class="section-header">Avg Health Score by Region</div>', unsafe_allow_html=True)
        region_health = (
            df.groupby("Region")["Health Score"]
            .mean()
            .reset_index()
            .rename(columns={"Health Score": "Avg Health"})
            .sort_values("Avg Health", ascending=False)
        )
        region_health["Color"] = region_health["Avg Health"].apply(
            lambda x: "#3fb950" if x >= 7.5 else ("#fd7e14" if x >= 6 else "#f85149")
        )

        bar = (
            alt.Chart(region_health)
            .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
            .encode(
                x=alt.X("Region:N", sort="-y", axis=alt.Axis(labelAngle=-20)),
                y=alt.Y("Avg Health:Q", scale=alt.Scale(domain=[0, 10]), title="Avg Health Score"),
                color=alt.Color("Color:N", scale=None, legend=None),
                tooltip=[
                    alt.Tooltip("Region:N"),
                    alt.Tooltip("Avg Health:Q", format=".1f", title="Avg Health"),
                ],
            )
        )
        rule = alt.Chart(pd.DataFrame({"y": [7]})).mark_rule(
            color="#adb5bd", strokeDash=[4, 4], strokeWidth=1.5
        ).encode(y="y:Q")
        text_rule = alt.Chart(pd.DataFrame({"y": [7.15], "label": ["Target: 7.0"]})).mark_text(
            align="right", color="#adb5bd", fontSize=11
        ).encode(y="y:Q", text="label:N", x=alt.value(380))

        st.altair_chart((bar + rule + text_rule).properties(height=320), width="stretch")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Bottom row: Health bands + Expiring contracts ─────────────────────────
    col_health, col_expiry = st.columns([1, 2])

    with col_health:
        st.markdown('<div class="section-header">Health Score Distribution</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        green  = df[df["Health Score"] >= 8]
        yellow = df[(df["Health Score"] >= 5) & (df["Health Score"] < 8)]
        red    = df[df["Health Score"] < 5]

        for label, subset, bg, fg, icon in [
            ("Healthy · 8–10",  green,  "#d1fae5", "#065f46", "✅"),
            ("Moderate · 5–7",  yellow, "#fef3c7", "#78350f", "⚠️"),
            ("At Risk · 1–4",   red,    "#fee2e2", "#991b1b", "🔴"),
        ]:
            pct = len(subset) / total_customers * 100
            aum = subset["Contract Value"].sum()
            st.markdown(f"""
            <div class="health-band" style="background:{bg};">
                <div>
                    <div class="hb-label" style="color:{fg};">{icon} {label}</div>
                    <div class="hb-pct" style="color:{fg};">${aum/1_000_000:.1f}M AUM · {pct:.0f}% of accounts</div>
                </div>
                <div class="hb-count" style="color:{fg};">{len(subset)}</div>
            </div>
            """, unsafe_allow_html=True)

    with col_expiry:
        st.markdown('<div class="section-header">Contracts Expiring in Next 90 Days</div>', unsafe_allow_html=True)

        cutoff = today + timedelta(days=90)
        expiring = df[
            (df["Contract End Date"].dt.date >= today) &
            (df["Contract End Date"].dt.date <= cutoff)
        ].copy()
        expiring["Days Left"] = expiring["Contract End Date"].apply(lambda x: days_until(x))
        expiring = expiring.sort_values("Days Left")

        if expiring.empty:
            st.info("No contracts expiring in the next 90 days.")
        else:
            # Bar chart
            exp_chart_df = expiring[["Company Name", "Days Left", "Contract Value", "Tier"]].copy()
            exp_chart_df["Color"] = exp_chart_df["Days Left"].apply(
                lambda d: "#f85149" if d <= 30 else "#fd7e14"
            )
            exp_bar = (
                alt.Chart(exp_chart_df)
                .mark_bar(cornerRadiusTopRight=5, cornerRadiusBottomRight=5)
                .encode(
                    y=alt.Y("Company Name:N", sort=alt.SortField("Days Left", order="ascending"),
                            axis=alt.Axis(labelLimit=200)),
                    x=alt.X("Days Left:Q", title="Days Remaining", scale=alt.Scale(domain=[0, 90])),
                    color=alt.Color("Color:N", scale=None, legend=None),
                    tooltip=[
                        alt.Tooltip("Company Name:N"),
                        alt.Tooltip("Days Left:Q", title="Days Left"),
                        alt.Tooltip("Contract Value:Q", format="$,.0f"),
                        alt.Tooltip("Tier:N"),
                    ],
                )
            )
            st.altair_chart(exp_bar.properties(height=max(180, len(expiring) * 38)), width="stretch")


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 — CUSTOMER LOOKUP
# ═══════════════════════════════════════════════════════════════════════════════
with tab_lookup:
    st.title("🔍 Customer Lookup")
    st.markdown("Search for a customer or browse the full list using the filters below.")
    st.divider()

    # ── Search ────────────────────────────────────────────────────────────────
    search_query = st.text_input(
        "Search by Company Name or Customer ID",
        placeholder="e.g.  Acme  or  C007",
        help="Case-insensitive, partial match supported",
    )

    if search_query.strip():
        q = search_query.strip().lower()
        matches = df[
            df["Company Name"].str.lower().str.contains(q, na=False) |
            df["Customer ID"].str.lower().str.contains(q, na=False)
        ]
        if matches.empty:
            st.warning(f"No customers found matching **{search_query}**.")
        else:
            st.success(f"Found **{len(matches)}** customer(s) matching '{search_query}'")
            for _, row in matches.iterrows():
                render_customer_card(row)
        st.divider()

    # ── Sidebar Filters ───────────────────────────────────────────────────────
    with st.sidebar:
        st.header("Filters")
        tier_options = sorted(df["Tier"].unique().tolist())
        selected_tiers = st.multiselect("Tier", tier_options, default=tier_options)
        region_options = sorted(df["Region"].unique().tolist())
        selected_regions = st.multiselect("Region", region_options, default=region_options)
        st.divider()
        st.caption(f"Total customers: **{len(df)}**")

    # ── Filtered Table ────────────────────────────────────────────────────────
    filtered = df[
        df["Tier"].isin(selected_tiers) &
        df["Region"].isin(selected_regions)
    ].copy()

    st.subheader(f"All Customers ({len(filtered)} shown)")

    display_df = filtered[[
        "Customer ID", "Company Name", "Industry", "Tier", "Region",
        "Account Owner", "Contract Value", "Contract End Date",
        "Health Score", "Open Tickets", "NPS Score", "Last Activity Date",
    ]].copy()
    display_df["Contract Value"]    = display_df["Contract Value"].apply(lambda x: f"${x:,.0f}")
    display_df["Contract End Date"] = display_df["Contract End Date"].dt.strftime("%Y-%m-%d")
    display_df["Last Activity Date"]= display_df["Last Activity Date"].dt.strftime("%Y-%m-%d")
    display_df = display_df.sort_values("Customer ID").reset_index(drop=True)

    st.dataframe(
        display_df,
        width="stretch",
        hide_index=True,
        column_config={
            "Health Score": st.column_config.ProgressColumn("Health Score", min_value=0, max_value=10, format="%d"),
            "NPS Score":    st.column_config.NumberColumn("NPS Score"),
            "Open Tickets": st.column_config.NumberColumn("Open Tickets"),
            "Contract Value": st.column_config.TextColumn("Contract Value"),
        },
    )
