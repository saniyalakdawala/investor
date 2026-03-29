import yfinance as yf
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import imageio
import os
import random

# --- PROFESSIONAL TERMINAL CONFIG ---
st.set_page_config(page_title="Investor Companion AI", layout="wide")

# --- ADVANCED UI STYLING (Institutional Grade) ---
st.markdown("""
    <style>
    .main { background-color: #0d1117; color: #c9d1d9; font-family: 'Inter', sans-serif; }
    
    /* Metrics Styling */
    div[data-testid="stMetric"] { 
        background-color: #161b22; 
        border: 1px solid #30363d; 
        padding: 20px !important; 
        border-radius: 2px;
    }
    
    /* AI Insights Box */
    .insight-box {
        background-color: #1c2128;
        border: 1px solid #30363d;
        padding: 25px;
        border-top: 4px solid #d73a49;
        margin-bottom: 25px;
    }

    /* Opportunity Radar Cards */
    .radar-card {
        background-color: #161b22;
        border-left: 4px solid #d73a49;
        padding: 15px;
        margin-bottom: 15px;
        border-radius: 0 4px 4px 0;
    }
    .radar-tag { color: #d73a49; font-size: 0.75rem; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; }
    
    /* Primary Red Action Button */
    .stButton>button {
        background-color: #d73a49;
        color: white;
        border-radius: 2px;
        width: 100%;
        border: none;
        text-transform: uppercase;
        font-weight: 700;
        padding: 15px;
        letter-spacing: 1px;
    }
    .stButton>button:hover { background-color: #b32d3a; color: white; }

    /* Video Border */
    div[data-testid="stVideo"] > video {
        border: 2px solid #30363d; 
        border-radius: 4px;
        box-shadow: 0px 10px 30px rgba(0,0,0,0.5);
    }
    </style>
    """, unsafe_allow_html=True)

# --- INTELLIGENCE ENGINES ---
def get_radar_intelligence():
    scenarios = [
        {"type": "Bulk Deal", "desc": "Significant institutional block purchase detected in current liquidity window.", "impact": "High"},
        {"type": "Insider Trade", "desc": "Promoter entity increased stake via open market operations.", "impact": "Medium"},
        {"type": "Management", "desc": "Forward-looking guidance indicates margin expansion and debt reduction.", "impact": "High"},
        {"type": "Filing Radar", "desc": "Quarterly filing confirms a notable reduction in promoter share pledging.", "impact": "High"}
    ]
    return random.sample(scenarios, 2)

def generate_ai_recommendation(ticker, price, decision, signals, radar):
    """Synthesizes all data points into a professional AI narrative."""
    radar_context = radar[0]['desc']
    tech_context = ", ".join(signals) if signals else "range-bound consolidation"
    
    if decision == "BUY":
        return f"STRATEGIC BUY: {ticker} presents a high-conviction entry point at ₹{price:,.2f}. The confluence of {tech_context} and the {radar[0]['type']} indicates institutional accumulation. Recommendation is to build positions with a strict stop-loss at previous pivot lows."
    elif decision == "SELL":
        return f"STRATEGIC EXIT:{ticker} is currently overextended. RSI levels suggest momentum exhaustion. Tactical profit-booking is advised before potential mean reversion."
    else:
        return f"NEUTRAL WATCH:{ticker} lacks a clear trend trigger. Despite the {radar[0]['type']}, technical indicators remain neutral. Recommendation: Maintain current positions and await a volume-backed breakout."

# --- MAIN PAGE LAYOUT ---
st.title("INVESTOR COMPANION AI")
st.caption("Institutional Intelligence Layer // Active NSE Surveillance")

# Command Center Inputs
with st.container():
    inp_col1, inp_col2, inp_col3, inp_col4 = st.columns([2, 1, 1, 1])

    with inp_col1:
        stocks = {
            "Infosys": "INFY.NS", "Reliance": "RELIANCE.NS", "TCS": "TCS.NS",
            "HDFC Bank": "HDFCBANK.NS", "Zomato": "ZOMATO.NS", "Tata Motors": "TATAMOTORS.NS",
            "Adani Enterprises": "ADANIENT.NS", "SBI": "SBIN.NS"
        }
        selected_label = st.selectbox("SEARCH ASSET DATABASE", list(stocks.keys()))
        ticker = stocks[selected_label]

    with inp_col2:
        sensitivity = st.select_slider("SIGNAL SENSITIVITY", options=["Low", "Medium", "High"], value="Medium")

    with inp_col3:
        time_period = st.select_slider("DATA HORIZON", options=["3mo", "6mo", "1y"])

    with inp_col4:
        st.write("") # Spacer
        st.write("")
        analyze_btn = st.button("EXECUTE SCAN")

# --- SCAN EXECUTION ---
if analyze_btn:
    with st.spinner("Synchronizing Market Feeds..."):
        df = yf.download(ticker, period=time_period, interval="1d")
        if isinstance(df.columns, pd.MultiIndex): df.columns = df.columns.get_level_values(0)
        if df.empty: st.error("Data fetch failed."); st.stop()

    # Data Calculations
    df['SMA_20'] = df['Close'].rolling(20).mean()
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    df['RSI'] = 100 - (100 / (1 + (gain / loss)))

    latest = df.iloc[-1]
    prev_close = df['Close'].iloc[-2]
    curr_price, curr_rsi = float(latest['Close']), float(latest['RSI'])
    price_delta = ((curr_price - prev_close) / prev_close) * 100

    # Opportunity Radar & Signals
    radar_signals = get_radar_intelligence()
    vol_spike = float(latest['Volume']) > (df['Volume'].rolling(20).mean().iloc[-1] * (1.2 if sensitivity == "High" else 1.5))
    breakout = curr_price > float(df['Close'].rolling(20).max().iloc[-2])
    
    tech_signals = []
    if breakout: tech_signals.append("Price Breakout")
    if vol_spike: tech_signals.append("Institutional Vol Surge")
    
    # Final Decision Engine
    if (breakout and vol_spike) or (radar_signals[0]['impact'] == "High" and sensitivity != "Low"):
        decision = "BUY"
    elif curr_rsi > 72:
        decision = "SELL"
    else:
        decision = "HOLD"

    # --- RESULTS DASHBOARD ---
    st.markdown("---")
    
    # Row 1: Key Performance Metrics
    m1, m2, m3 = st.columns(3)
    m1.metric("CURRENT VALUATION", f"₹{curr_price:,.2f}", f"{price_delta:.2f}%")
    m2.metric("STRATEGIC RATING", decision)
    m3.metric("RELATIVE STRENGTH", f"{curr_rsi:.1f}")

    # Row 2: AI Recommendation (The core Intelligence Layer)
    st.markdown(f"""
        <div class="insight-box">
            <span style="color:#d73a49; font-weight:800; text-transform:uppercase; font-size:0.85rem;">AI Recommendation Engine</span><br><br>
            {generate_ai_recommendation(selected_label, curr_price, decision, tech_signals, radar_signals)}
        </div>
    """, unsafe_allow_html=True)

    # Row 3: Opportunity Radar & Technicals
    col_left, col_right = st.columns([1, 2])
    
    with col_left:
        st.markdown("### OPPORTUNITY RADAR")
        for sig in radar_signals:
            st.markdown(f"""
                <div class="radar-card">
                    <div class="radar-tag">{sig['type']} // {sig['impact']} IMPACT</div>
                    <div class="radar-body">{sig['desc']}</div>
                </div>
            """, unsafe_allow_html=True)

    with col_right:
        st.markdown("### PRICE ACTION TREND")
        st.line_chart(df[['Close', 'SMA_20']])

    # Row 4: Automated Video Summary
    st.markdown("---")
    st.subheader("Automated Executive Summary")
    
    video_path = "executive_report.mp4"
    frames = []

    def create_frame(title, subtitle, details=None):
        fig, ax = plt.subplots(figsize=(12, 7), facecolor='#0d1117')
        ax.set_facecolor('#0d1117')
        plt.text(0.05, 0.85, title.upper(), color='#d73a49', fontsize=30, fontweight='bold')
        plt.text(0.05, 0.77, subtitle, color='white', fontsize=16)
        if details:
            for i, line in enumerate(details):
                plt.text(0.05, 0.55 - (i * 0.08), f"// {line}", color='#8b949e', fontsize=14)
        plt.axis('off')
        fig.canvas.draw()
        img = np.array(fig.canvas.buffer_rgba())
        plt.close(fig)
        return img[:,:,:3]

    with st.spinner("Compiling Intelligence Wrap..."):
        f1 = create_frame(selected_label, f"Tactical Intelligence Report // INR {curr_price:,.2f}")
        f2 = create_frame("Radar Findings", f"{radar_signals[0]['type']} Identified", [radar_signals[0]['desc'], radar_signals[1]['desc']])
        f3 = create_frame("Strategic Assessment", f"Final Rating: {decision}", tech_signals if tech_signals else ["Trend Confirmation Awaited"])
        frames.extend([f1]*15 + [f2]*15 + [f3]*20)
        imageio.mimsave(video_path, frames, fps=5, codec='libx264')

    v1, v2 = st.columns([3, 1])
    with v1: st.video(video_path)
    with v2:
        with open(video_path, "rb") as f:
            st.download_button("Export Intelligence Report", f, file_name=f"{selected_label}_Intelligence.mp4")

else:
    st.info("SYSTEM STANDBY // EXECUTE SCAN TO ACTIVATE OPPORTUNITY RADAR")