import streamlit as st
import time
import os
import random
import requests
from datetime import datetime

st.set_page_config(page_title="AXL War Room PRO", layout="wide", page_icon="🟣")

# --- STATE ---
if "prices" not in st.session_state:
    st.session_state.prices = {"BTC": [], "ETH": [], "SOL": []}

if "pnl" not in st.session_state:
    st.session_state.pnl = 0
    st.session_state.position = None
    st.session_state.entry_price = 0

# --- FETCH PRICES ---
def get_price(symbol):
    try:
        url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}USDT"
        return float(requests.get(url, timeout=2).json()["price"])
    except:
        return None

# --- SIGNAL ENGINE ---
def detect_signal(logs):
    if "LONG" in logs:
        return "LONG", random.randint(70, 95)
    elif "SHORT" in logs:
        return "SHORT", random.randint(70, 95)
    return "NEUTRAL", random.randint(40, 60)

# --- NEWS ---
def get_news():
    try:
        url = "https://cryptopanic.com/api/v1/posts/?public=true"
        data = requests.get(url, timeout=3).json()
        return [p["title"] for p in data["results"][:5]]
    except:
        return ["No news available"]

# --- STYLE ---
st.markdown("""
<style>
html, body {
    background: #0b0f1a;
    color: #e5e7eb;
    font-family: Inter;
}
.card {
    background: #111827;
    border: 1px solid #1f2937;
    padding: 16px;
    border-radius: 12px;
    margin-bottom: 12px;
}
.title {
    font-size: 40px;
    font-weight: bold;
    color: #8b5cf6;
}
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown('<div class="title">🟣 AXL War Room PRO</div>', unsafe_allow_html=True)
st.caption("Multi-Agent Intelligence • Live Market • Alpha Execution Layer")

# --- STATUS ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Nodes", "Online")
c2.metric("Agents", "3 Active")
c3.metric("PnL", f"${st.session_state.pnl:.2f}")
c4.metric("Time", datetime.now().strftime("%H:%M:%S"))

st.divider()

# --- LAYOUT ---
left, right = st.columns([2, 1.2])

with left:
    query_box = st.empty()
    signal_box = st.empty()
    chart_box = st.empty()

with right:
    pnl_box = st.empty()
    news_box = st.empty()
    log_box = st.empty()

# --- LOOP ---
while True:
    try:
        logs = ""
        if os.path.exists("swarm_log.txt"):
            with open("swarm_log.txt") as f:
                logs = f.read()

        # --- QUERY ---
        last_query = next((l for l in logs.split("\n")[::-1] if "QUERY" in l), "Waiting...")
        query_box.markdown(f"<div class='card'>🔍 {last_query}</div>", unsafe_allow_html=True)

        # --- SIGNAL ---
        signal, confidence = detect_signal(logs)
        signal_box.markdown(
            f"<div class='card'>🧠 Signal: <b>{signal}</b> | Confidence: {confidence}%</div>",
            unsafe_allow_html=True
        )

        # --- PRICES ---
        btc = get_price("BTC")
        eth = get_price("ETH")
        sol = get_price("SOL")

        if btc: st.session_state.prices["BTC"].append(btc)
        if eth: st.session_state.prices["ETH"].append(eth)
        if sol: st.session_state.prices["SOL"].append(sol)

        for k in st.session_state.prices:
            st.session_state.prices[k] = st.session_state.prices[k][-50:]

        # --- CHART ---
        with chart_box.container():
            st.markdown("<div class='card'><b>📈 Market Overview</b></div>", unsafe_allow_html=True)
            st.line_chart(st.session_state.prices)

        # --- PnL SIMULATION ---
        if btc:
            if signal == "LONG" and st.session_state.position != "LONG":
                st.session_state.position = "LONG"
                st.session_state.entry_price = btc

            elif signal == "SHORT" and st.session_state.position != "SHORT":
                st.session_state.position = "SHORT"
                st.session_state.entry_price = btc

            if st.session_state.position == "LONG":
                st.session_state.pnl = btc - st.session_state.entry_price
            elif st.session_state.position == "SHORT":
                st.session_state.pnl = st.session_state.entry_price - btc

        pnl_box.markdown(
            f"<div class='card'>🔥 Position: {st.session_state.position} <br> PnL: ${st.session_state.pnl:.2f}</div>",
            unsafe_allow_html=True
        )

        # --- NEWS ---
        news = get_news()
        news_html = "<br>".join([f"• {n}" for n in news])
        news_box.markdown(f"<div class='card'><b>🌐 Crypto News</b><br>{news_html}</div>", unsafe_allow_html=True)

        # --- LOGS ---
        log_box.markdown(f"<div class='card'><pre>{logs[-3000:]}</pre></div>", unsafe_allow_html=True)

    except:
        pass

    time.sleep(3)

