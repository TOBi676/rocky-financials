import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- PAGE CONFIG ---
st.set_page_config(page_title="Rocky Sporting Club - Financials", layout="wide", page_icon="⚽")

# --- DATA PREPARATION ---
years = [2022, 2023, 2024, 2025]

pl_data = {
    "Revenue": [7350564565, 4809693470, 7231668519, 9139230174],
    "Cost_of_Sales": [6028267221, 3500067198, 5933346199, 6714395255],
    "Gross_Profit": [1322297344, 1309626272, 1298322320, 2424834919],
    "Profit_After_Tax": [115508885, 86271485, 120629797, 144265757],
    "Depreciation": [264203587, 305718547, 220423277, 649282094],
    "Total_Operating_Expenses": [1156991122, 1186381294, 1287809701, 2285801306]
}

bs_data = {
    "Total_PPE": [1899951764, 1824079160, 2791442969, 3162797125],
    "Trade_Receivables": [709898148, 847829525, 592511441, 946268593],
    "Cash_Equivalents": [53631194, 70446790, 126804222, 171161443],
    "Total_Current_Assets": [763529342, 918276315, 719315663, 1117430036],
    "Total_Assets": [2663481106, 2742355475, 3510758632, 4280227161],
    "Total_Equity": [490589652, 576861137, 697490934, 841756691],
    "Trade_Payables": [653711206, 658762743, 1026016646, 864719789],
    "Total_Current_Liabilities": [1827903018, 2358369352, 3074374158, 2941033210],
    "Director_Current_Account": [344988436, 383986123, 436384474, 497437260]
}

cf_data = {
    "Net_Cash_Inflow_Outflow": [86375655, 726556573, -455047258, -181699485]
}

master_pl = pd.DataFrame(pl_data, index=years).T
master_bs = pd.DataFrame(bs_data, index=years).T
master_cf = pd.DataFrame(cf_data, index=years).T

# --- RATIO CALCULATIONS ---
ratios = pd.DataFrame(index=years)
ratios['Current_Ratio'] = master_bs.loc['Total_Current_Assets'] / master_bs.loc['Total_Current_Liabilities']
ratios['Debt_to_Equity'] = (master_bs.loc['Total_Current_Liabilities'] + master_bs.loc['Director_Current_Account']) / master_bs.loc['Total_Equity']
ratios['Net_Profit_Margin'] = (master_pl.loc['Profit_After_Tax'] / master_pl.loc['Revenue']) * 100
ratios['Gross_Margin'] = (master_pl.loc['Gross_Profit'] / master_pl.loc['Revenue']) * 100
ratios['ROE'] = (master_pl.loc['Profit_After_Tax'] / master_bs.loc['Total_Equity']) * 100

# --- FORMATTING FUNCTIONS ---
def format_naira(x):
    return f"₦{x:,.0f}"

def format_naira_short(x):
    if abs(x) >= 1_000_000_000:
        return f"₦{x/1_000_000_000:,.2f} B"
    elif abs(x) >= 1_000_000:
        return f"₦{x/1_000_000:,.2f} M"
    else:
        return f"₦{x:,.0f}"

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("⚽ Rocky Sporting Club")
st.sidebar.markdown("---")
page = st.sidebar.radio("Navigation", ["📊 Executive Dashboard", "📝 Management Report", "📈 Trend Analysis", "🧮 Data & Ratios"])

st.sidebar.markdown("---")
st.sidebar.write("**Global Year Filter:**")
selected_year = st.sidebar.selectbox("Select Focus Year", [2025, 2024, 2023, 2022])
# ==========================================
# PAGE 1: EXECUTIVE DASHBOARD
# ==========================================
if page == "📊 Executive Dashboard":
    st.title(f"📊 Executive Dashboard - {selected_year}")
    
    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Revenue", format_naira_short(master_pl.loc['Revenue', selected_year]))
    col2.metric("Net Profit", format_naira_short(master_pl.loc['Profit_After_Tax', selected_year]))
    col3.metric("Total Assets", format_naira_short(master_bs.loc['Total_Assets', selected_year]))
    col4.metric("Current Ratio", f"{ratios.loc[selected_year, 'Current_Ratio']:.2f}x")
    
    # Shareholder Structure Callout
    st.info("**Shareholder Structure:** Jeans Salma Atrib (94%) | Elias Joseph Atrib (3%) | KarineBouri Atrib (3%)")
    
    st.divider()
    
    # Charts
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        fig1 = go.Figure()
        fig1.add_trace(go.Bar(x=years, y=master_pl.loc['Revenue'], name='Revenue', marker_color='#1f77b4'))
        fig1.add_trace(go.Bar(x=years, y=master_pl.loc['Profit_After_Tax'], name='Net Profit', marker_color='#2ca02c'))
        fig1.update_layout(title="Revenue vs Net Profit (4 Years)", barmode='group', yaxis_title="Amount (₦)")
        fig1.update_yaxes(tickformat=",.0f")
        st.plotly_chart(fig1, use_container_width=True)
        
    with col_chart2:
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=years, y=ratios['Current_Ratio'], mode='lines+markers', name='Current Ratio', line=dict(color='red', width=3)))
        fig2.add_hline(y=1.0, line_dash="dash", line_color="green", annotation_text="Healthy (1.0x)")
        fig2.update_layout(title="Liquidity Trend (Current Ratio)", yaxis_title="Ratio (x)")
        st.plotly_chart(fig2, use_container_width=True)
        
    # Full Width Risk Chart
    fig_risk = go.Figure()
    fig_risk.add_trace(go.Bar(x=years, y=master_bs.loc['Total_Current_Assets'], name='Current Assets', marker_color='#2ca02c'))
    fig_risk.add_trace(go.Bar(x=years, y=master_bs.loc['Total_Current_Liabilities'], name='Current Liabilities', marker_color='#d62728'))
    fig_risk.update_layout(title="Liquidity Risk: Current Assets vs Current Liabilities", barmode='group', yaxis_title="Amount (₦)")
    fig_risk.update_yaxes(tickformat=",.0f")
    st.plotly_chart(fig_risk, use_container_width=True)

# ==========================================
# PAGE 2: MANAGEMENT REPORT
# ==========================================
elif page == "📝 Management Report":
    st.title("📝 Financial Analysis Report")
    st.markdown("**To:** Management | **From:** Finance Team")
    st.markdown("---")
    
    # 1. Executive Summary
    st.subheader("1. Executive Summary")
    st.write("""
    Rocky Sporting Club Limited demonstrates strong top-line growth, with Revenue increasing from ₦7.23 billion in 2024 to ₦9.14 billion in 2025 (a 26.4% increase). However, the company operates on a highly leveraged capital structure and maintains a narrow bottom-line margin. While the club remains profitable on paper, its liquidity position is constrained, and it is heavily reliant on short-term liabilities and director funding to sustain operations.
    """)
    # Quick Visual: Revenue Growth
    fig_rev = px.line(x=years, y=master_pl.loc['Revenue'], markers=True, title="Revenue Growth (2022-2025)", labels={'x': 'Year', 'y': 'Revenue (₦)'})
    fig_rev.update_traces(line_color='#1f77b4', line_width=3)
    fig_rev.update_yaxes(tickformat=",.0f")
    st.plotly_chart(fig_rev, use_container_width=True)
    st.divider()

    # 2. Profitability & Margin Analysis
    st.subheader("2. Profitability & Margin Analysis")
    st.write("""
    The company maintains a thin net profit margin, averaging approximately 1.6% over the four-year period (2022–2025). In 2025, despite the significant revenue increase, Net Profit Margin slightly declined from 1.67% to 1.58%.
    
    *   **Cost Structure:** Cost of Sales remains the largest expense, consuming 73% of revenue in 2025. The Gross Profit Margin improved from 17.95% in 2024 to 26.53% in 2025.
    *   **Operating Leverage:** The gains in Gross Profit were largely offset by a 77% increase in Operating Expenses (from ₦1.28 billion to ₦2.28 billion), driven by a ₦649 million depreciation charge and higher administrative costs.
    """)
    # Visual: Where does the money go? (2025 Pie Chart)
    labels = ['Cost of Sales', 'Operating Expenses', 'Net Profit']
    values = [master_pl.loc['Cost_of_Sales', 2025], master_pl.loc['Total_Operating_Expenses', 2025], master_pl.loc['Profit_After_Tax', 2025]]
    fig_pie = px.pie(names=labels, values=values, title="2025 Revenue Breakdown", hole=0.4, color_discrete_sequence=['#d62728', '#ff7f0e', '#2ca02c'])
    st.plotly_chart(fig_pie, use_container_width=True)
    st.divider()

    # 3. Liquidity & Working Capital
    st.subheader("3. Liquidity & Working Capital")
    st.write("""
    The club’s liquidity profile presents a material risk. The Current Ratio stands at 0.38x in 2025 and 0.23x in 2024, well below the standard 1.0x threshold.
    
    *   **Short-term Obligations:** The company has ₦2.94 billion in Total Current Liabilities against ₦1.12 billion in Total Current Assets.
    *   **The Payables Burden:** This liquidity gap is primarily driven by a ₦2.01 billion "Bills Payable" balance. The club is effectively relying on supplier credit and short-term debt to finance its day-to-day operations. Should these payables be called in, the club would face immediate cash flow distress.
    """)
    # Visual: Assets vs Liabilities Risk
    fig_liq = go.Figure()
    fig_liq.add_trace(go.Bar(x=years, y=master_bs.loc['Total_Current_Assets'], name='Current Assets', marker_color='#2ca02c'))
    fig_liq.add_trace(go.Bar(x=years, y=master_bs.loc['Total_Current_Liabilities'], name='Current Liabilities', marker_color='#d62728'))
    fig_liq.update_layout(title="Short-Term Assets vs Short-Term Liabilities", barmode='group', yaxis_title="Amount (₦)")
    fig_liq.update_yaxes(tickformat=",.0f")
    st.plotly_chart(fig_liq, use_container_width=True)
    st.divider()

    # 4. Solvency & Leverage
    st.subheader("4. Solvency & Leverage")
    st.write("""
    Rocky Sporting Club operates with a high degree of financial leverage. The Debt-to-Equity (D/E) ratio was 4.08x in 2025, having peaked at 5.03x in 2024.
    
    *   Total Assets (₦4.28 billion) are heavily financed by liabilities (₦3.43 billion) rather than equity (₦841 million).
    *   The company also maintains a "Director Current Account" (a loan from the directors) which increased from ₦436 million in 2024 to ₦497 million in 2025. This indicates that the owners are continually required to inject capital to support the club's working capital requirements.
    """)
    # Visual: Debt to Equity Trend
    fig_de = go.Figure()
    fig_de.add_trace(go.Scatter(x=years, y=ratios['Debt_to_Equity'], mode='lines+markers', name='D/E Ratio', line=dict(color='orange', width=3)))
    fig_de.update_layout(title="Debt-to-Equity Trend (Solvency Risk)", yaxis_title="Ratio (x)")
    st.plotly_chart(fig_de, use_container_width=True)
    st.divider()

    # 5. Cash Flow & Efficiency
    st.subheader("5. Cash Flow & Efficiency")
    st.write("""
    Despite generating an accounting profit of ₦144 million in 2025, the club recorded a Net Cash Outflow of ₦181 million.
    
    *   **Capital Expenditure (Capex):** The club invested ₦1.06 billion in Property, Plant, and Equipment (PPE) in 2025, indicating ongoing infrastructure or asset investment.
    *   **Receivables Days:** The company takes approximately 37.8 days to collect its receivables. While not excessively long, combined with the high payables, it highlights a tight working capital cycle.
    """)
    st.divider()

    # 6. Conclusion & Outlook
    st.subheader("6. Conclusion & Outlook")
    st.write("""
    Rocky Sporting Club Limited is a viable going concern with a strong revenue base and a clear market presence. However, the current capital structure is highly unsustainable for day-to-day operations. The club is effectively using short-term liabilities (specifically the ₦2.01 billion Bills Payable) to finance its operations, while simultaneously tying up over ₦1 billion annually in capital expenditure.

    If the club can successfully restructure its payables and improve its collection cycles, its strong top-line growth can be converted into sustainable, long-term cash flow.
    """)
    # Visual: Cash Flow Trend
    fig_cf = px.bar(x=years, y=master_cf.loc['Net_Cash_Inflow_Outflow'], title="Net Cash Flow Trend (Negative = Cash Burn)", labels={'x': 'Year', 'y': 'Net Cash Flow (₦)'})
    fig_cf.update_traces(marker_color=['#2ca02c', '#2ca02c', '#d62728', '#d62728'])
    fig_cf.update_yaxes(tickformat=",.0f")
    st.plotly_chart(fig_cf, use_container_width=True)
# ==========================================
# PAGE 3: TREND ANALYSIS
# ==========================================
elif page == "📈 Trend Analysis":
    st.title("📈 Deep Dive Trend Analysis")
    st.write("Select a metric below to explore its 4-year historical trend.")
    
    metric_option = st.selectbox("Choose a metric to visualize:", 
                                 ["Revenue", "Profit_After_Tax", "Cost_of_Sales", "Depreciation", "Total_Operating_Expenses", "Total_Assets", "Trade_Receivables"])
    
    fig_trend = px.line(x=years, y=master_pl.loc[metric_option] if metric_option in master_pl.index else master_bs.loc[metric_option], 
                        markers=True, title=f"{metric_option.replace('_', ' ')} Trend (2022-2025)", labels={'x': 'Year', 'y': 'Amount (₦)'})
    fig_trend.update_traces(line_color='#1f77b4', line_width=4)
    fig_trend.update_yaxes(tickformat=",.0f") 
    st.plotly_chart(fig_trend, use_container_width=True)

    st.divider()
    
    st.subheader("Capital Expenditure (Capex) vs Depreciation")
    st.write("This chart shows if the club is reinvesting in its assets faster than they are wearing out.")
    capex = [467004451, 229845943, 1197249586, 1064292750] 
    fig_capex = go.Figure()
    fig_capex.add_trace(go.Bar(x=years, y=capex, name='Capex (Asset Purchases)', marker_color='#1f77b4'))
    fig_capex.add_trace(go.Bar(x=years, y=master_pl.loc['Depreciation'], name='Depreciation (Wear & Tear)', marker_color='#ff7f0e'))
    fig_capex.update_layout(barmode='group', yaxis_title="Amount (₦)")
    fig_capex.update_yaxes(tickformat=",.0f")
    st.plotly_chart(fig_capex, use_container_width=True)

# ==========================================
# PAGE 4: DATA & RATIOS
# ==========================================
elif page == "🧮 Data & Ratios":
    st.title("🧮 Comprehensive Financial Data")
    
    st.subheader("Calculated Financial Ratios")
    
    # 1. Calculate the FULL list of ratios (matching Jupyter)
    full_ratios = pd.DataFrame(index=years)
    
    # Profitability
    full_ratios['Gross_Margin_%'] = (master_pl.loc['Gross_Profit'] / master_pl.loc['Revenue']) * 100
    full_ratios['Net_Profit_Margin_%'] = (master_pl.loc['Profit_After_Tax'] / master_pl.loc['Revenue']) * 100
    full_ratios['ROA_%'] = (master_pl.loc['Profit_After_Tax'] / master_bs.loc['Total_Assets']) * 100
    full_ratios['ROE_%'] = (master_pl.loc['Profit_After_Tax'] / master_bs.loc['Total_Equity']) * 100
    
    # Liquidity
    full_ratios['Current_Ratio_x'] = master_bs.loc['Total_Current_Assets'] / master_bs.loc['Total_Current_Liabilities']
    quick_assets = master_bs.loc['Cash_Equivalents'] + master_bs.loc['Trade_Receivables']
    full_ratios['Quick_Ratio_x'] = quick_assets / master_bs.loc['Total_Current_Liabilities']
    
    # Solvency
    total_liabilities = master_bs.loc['Total_Current_Liabilities'] + master_bs.loc['Director_Current_Account']
    full_ratios['Debt_to_Equity_x'] = total_liabilities / master_bs.loc['Total_Equity']
    
    # Efficiency
    full_ratios['Asset_Turnover_x'] = master_pl.loc['Revenue'] / master_bs.loc['Total_Assets']
    receivables_turnover = master_pl.loc['Revenue'] / master_bs.loc['Trade_Receivables']
    full_ratios['Receivables_Days'] = 365 / receivables_turnover
    payables_turnover = master_pl.loc['Cost_of_Sales'] / master_bs.loc['Trade_Payables']
    full_ratios['Payables_Days'] = 365 / payables_turnover
    
    # Growth
    full_ratios['Revenue_Growth_%'] = master_pl.loc['Revenue'].pct_change() * 100
    full_ratios['Profit_Growth_%'] = master_pl.loc['Profit_After_Tax'].pct_change() * 100
    
    # 2. Format the ratios for display (Transposed so years are columns)
    ratios_display = full_ratios.T
    formatted_df = pd.DataFrame(index=ratios_display.index, columns=ratios_display.columns)
    
    for idx in ratios_display.index:
        for col in ratios_display.columns:
            val = ratios_display.loc[idx, col]
            if pd.isna(val):
                formatted_df.loc[idx, col] = "-"
            elif '_x' in idx:
                formatted_df.loc[idx, col] = f"{val:.2f}x"
            elif '_Days' in idx:
                formatted_df.loc[idx, col] = f"{val:.1f} days"
            else:
                formatted_df.loc[idx, col] = f"{val:.2f}%"
                
    st.dataframe(formatted_df, use_container_width=True)
    
    st.divider()
    
    # 3. Export to Excel Function & Button
    st.subheader("Download Financial Data")
    st.write("Export the full 4-year financial statements and ratio analysis to an Excel file.")
    
    # We use a BytesIO buffer to hold the Excel file in memory
    import io
    buffer = io.BytesIO()
    
    # Create the Excel file
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        full_ratios.T.to_excel(writer, sheet_name='Ratio Analysis')
        master_pl.to_excel(writer, sheet_name='Income Statement')
        master_bs.to_excel(writer, sheet_name='Balance Sheet')
        master_cf.to_excel(writer, sheet_name='Cash Flow')
        
    # Create the download button
    st.download_button(
        label="📥 Download Excel Report",
        data=buffer.getvalue(),
        file_name="Rocky_Sporting_Club_Financials.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        type="primary"
    )
    
    st.divider()
    
    # 4. Raw Financial Statements Display
    col_t1, col_t2 = st.columns(2)
    with col_t1:
        st.subheader("Income Statement (₦)")
        st.dataframe(master_pl.style.format("{:,.0f}"), use_container_width=True)
    with col_t2:
        st.subheader("Balance Sheet (₦)")
        st.dataframe(master_bs.style.format("{:,.0f}"), use_container_width=True)
        
    st.subheader("Cash Flow Extracts (₦)")
    st.dataframe(master_cf.style.format("{:,.0f}"), use_container_width=True)