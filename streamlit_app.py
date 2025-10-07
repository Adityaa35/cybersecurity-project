import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import random

# ===== PREMIUM FUTURISTIC SETUP =====
st.set_page_config(
    page_title="AI ThreatShield",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== PREMIUM CYBERPUNK CSS =====
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Exo+2:wght@300;400;600&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        color: #ffffff;
        font-family: 'Exo 2', sans-serif;
    }
    
    .cyber-header {
        background: linear-gradient(90deg, #00ffff, #ff00ff, #00ff80);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Orbitron', monospace;
        font-size: 2.8rem;
        font-weight: 900;
        text-align: center;
        text-shadow: 0 0 30px #00ffff;
        margin-bottom: 0.5rem;
        letter-spacing: 2px;
    }
    
    .cyber-subtitle {
        color: #88ffff;
        font-family: 'Exo 2', sans-serif;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 300;
    }
    
    .premium-card {
        background: rgba(16, 18, 27, 0.8);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(0, 255, 255, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 0.8rem 0;
        box-shadow: 0 8px 32px rgba(0, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .premium-card:hover {
        border-color: rgba(0, 255, 255, 0.6);
        box-shadow: 0 8px 32px rgba(0, 255, 255, 0.2);
        transform: translateY(-2px);
    }
    
    .threat-alert {
        background: rgba(255, 0, 0, 0.1);
        border: 1px solid rgba(255, 0, 0, 0.5);
        animation: pulse-red 2s infinite;
    }
    
    .critical-alert {
        background: rgba(255, 0, 0, 0.2);
        border: 1px solid rgba(255, 0, 0, 0.8);
        animation: pulse-critical 1s infinite;
    }
    
    .sidebar .sidebar-content {
        background: rgba(16, 18, 27, 0.9);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(0, 255, 255, 0.2);
    }
    
    @keyframes pulse-red {
        0% { box-shadow: 0 0 0 0 rgba(255, 0, 0, 0.4); }
        70% { box-shadow: 0 0 0 10px rgba(255, 0, 0, 0); }
        100% { box-shadow: 0 0 0 0 rgba(255, 0, 0, 0); }
    }
    
    @keyframes pulse-critical {
        0% { box-shadow: 0 0 0 0 rgba(255, 0, 0, 0.6); }
        70% { box-shadow: 0 0 0 15px rgba(255, 0, 0, 0); }
        100% { box-shadow: 0 0 0 0 rgba(255, 0, 0, 0); }
    }
    
    .glowing-text {
        color: #00ffff;
        text-shadow: 0 0 10px #00ffff, 0 0 20px #00ffff;
    }
    
    .metric-value {
        font-family: 'Orbitron', monospace;
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00ffff, #ff00ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .stButton button {
        background: linear-gradient(135deg, #00ffff, #ff00ff);
        color: black;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-family: 'Exo 2', sans-serif;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 255, 255, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# ===== SIDEBAR NAVIGATION =====
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1rem;">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">⚡</div>
        <div style="font-family: 'Orbitron', monospace; font-size: 1.2rem; color: #00ffff;">NAVIGATION</div>
    </div>
    """, unsafe_allow_html=True)
    
    nav_options = ["🏠 Dashboard", "🌍 Threat Map", "🚨 Alerts", "📊 Network Logs", "🧠 AI Analysis", "⚙️ Settings"]
    for option in nav_options:
        st.button(option, use_container_width=True, key=f"nav_{option}")

# ===== TOP NAVBAR =====
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    st.markdown('<div class="cyber-header">🛡️ AI THRESHIELD</div>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-subtitle">QUANTUM-SECURED CYBER DEFENSE PLATFORM</div>', unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="premium-card" style="text-align: center;">
        <div>👤 ADMINISTRATOR</div>
        <div style="font-size: 0.8rem; color: #88ffff;">Security Level 5</div>
    </div>
    """, unsafe_allow_html=True)

# ===== MAIN DASHBOARD =====
st.markdown("## 🌐 REAL-TIME THREAT INTELLIGENCE")

# Top Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="premium-card">
        <div style="color: #88ffff;">THREATS BLOCKED</div>
        <div class="metric-value">12,847</div>
        <div style="color: #00ff80; font-size: 0.8rem;">↑ 342 today</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="premium-card">
        <div style="color: #88ffff;">AI CONFIDENCE</div>
        <div class="metric-value">99.3%</div>
        <div style="color: #00ff80; font-size: 0.8rem;">Optimal</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="premium-card">
        <div style="color: #88ffff;">RESPONSE TIME</div>
        <div class="metric-value">47ms</div>
        <div style="color: #00ff80; font-size: 0.8rem;">Ultra-Fast</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="premium-card">
        <div style="color: #88ffff;">SYSTEM HEALTH</div>
        <div class="metric-value">100%</div>
        <div style="color: #00ff80; font-size: 0.8rem;">All Systems Go</div>
    </div>
    """, unsafe_allow_html=True)

# Main Content Area
col1, col2 = st.columns([2, 1])

with col1:
    # Global Threat Map
    st.markdown("#### 🌍 LIVE GLOBAL THREAT MAP")
    
    # Create animated global threat map
    def create_threat_map():
        countries = ['USA', 'China', 'Russia', 'Germany', 'UK', 'India', 'Brazil', 'Japan', 'Australia', 'South Africa']
        threat_levels = np.random.randint(10, 95, len(countries))
        
        fig = px.choropleth(
            locations=countries,
            locationmode='country names',
            color=threat_levels,
            color_continuous_scale='Viridis',
            title="Real-time Global Cyber Attacks"
        )
        
        fig.update_layout(
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            geo=dict(
                bgcolor='rgba(0,0,0,0)',
                lakecolor='rgba(0,0,0,0)',
                landcolor='rgba(20,20,40,0.5)'
            )
        )
        return fig
    
    threat_map = create_threat_map()
    st.plotly_chart(threat_map, use_container_width=True, key="threat_map")

with col2:
    # Threat Level Meter
    st.markdown("#### 🎯 THREAT LEVEL METER")
    
    def create_threat_gauge():
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = 72,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "CURRENT RISK SCORE", 'font': {'color': 'white', 'size': 16}},
            delta = {'reference': 50, 'increasing': {'color': "red"}},
            gauge = {
                'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "white"},
                'bar': {'color': "red"},
                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 2,
                'bordercolor': "#00ffff",
                'steps': [
                    {'range': [0, 33], 'color': 'rgba(0, 255, 0, 0.3)'},
                    {'range': [33, 66], 'color': 'rgba(255, 255, 0, 0.3)'},
                    {'range': [66, 100], 'color': 'rgba(255, 0, 0, 0.3)'}],
                'threshold': {
                    'line': {'color': "white", 'width': 4},
                    'thickness': 0.75,
                    'value': 72}}))
        
        fig.update_layout(
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            font={'color': "white", 'family': "Exo 2"}
        )
        return fig
    
    threat_gauge = create_threat_gauge()
    st.plotly_chart(threat_gauge, use_container_width=True, key="threat_gauge")

# Bottom Panels
col1, col2 = st.columns([1, 1])

with col1:
    # Recent Alerts Table
    st.markdown("#### 🚨 RECENT SECURITY ALERTS")
    
    alerts_data = {
        'Threat ID': ['THRT-8472', 'THRT-9261', 'THRT-7153', 'THRT-6384'],
        'Source IP': ['192.168.1.45', '10.0.2.187', '172.16.254.3', '203.0.113.42'],
        'Severity': ['🔴 Critical', '🟡 High', '🟠 Medium', '🔴 Critical'],
        'Status': ['Blocked', 'Investigating', 'Resolved', 'Blocked'],
        'Time': ['2 min ago', '5 min ago', '12 min ago', '15 min ago']
    }
    
    alerts_df = pd.DataFrame(alerts_data)
    
    # Style the alerts table
    st.markdown("""
    <div class="premium-card">
    """, unsafe_allow_html=True)
    st.dataframe(alerts_df, use_container_width=True, hide_index=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    # AI Insights Panel
    st.markdown("#### 🧠 AI INSIGHTS & PREDICTIONS")
    
    insights = [
        "🚨 Unusual traffic pattern detected from Eastern Europe",
        "📈 47% increase in brute force attempts",
        "🔍 New malware signature identified: Trojan.Generic.58462",
        "⚡ AI model accuracy improved to 99.3%",
        "🌐 DDoS mitigation active on port 443"
    ]
    
    st.markdown("""
    <div class="premium-card">
    """, unsafe_allow_html=True)
    for insight in insights:
        st.markdown(f"<div style='padding: 0.5rem; border-left: 3px solid #00ffff; margin: 0.5rem 0; background: rgba(0,255,255,0.1);'>{insight}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# System Health Monitor
st.markdown("#### 📊 SYSTEM HEALTH MONITOR")

health_cols = st.columns(4)

health_metrics = [
    ("CPU Usage", "23%", "#00ff80"),
    ("Memory", "68%", "#ffaa00"), 
    ("Network Latency", "14ms", "#00ffff"),
    ("AI Model Accuracy", "99.3%", "#ff00ff")
]

for i, (metric, value, color) in enumerate(health_metrics):
    with health_cols[i]:
        st.markdown(f"""
        <div class="premium-card" style="text-align: center;">
            <div style="color: {color}; font-size: 1.2rem;">{metric}</div>
            <div class="metric-value">{value}</div>
            <div style="height: 6px; background: rgba(255,255,255,0.2); border-radius: 3px; margin-top: 0.5rem;">
                <div style="height: 100%; background: {color}; border-radius: 3px; width: {value.replace('%','')}%;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ===== REAL-TIME DEMO BUTTON =====
st.markdown("---")

if st.button("🚀 ACTIVATE LIVE THREAT SIMULATION", use_container_width=True, type="primary"):
    
    progress_bar = st.progress(0)
    simulation_container = st.empty()
    status_container = st.empty()
    
    # Premium simulation scenarios
    scenarios = [
        {"phase": "INITIATING QUANTUM SCAN", "status": "SECURE", "threat": False, "icon": "🟢"},
        {"phase": "DETECTING PORT SCANNING", "status": "THREAT DETECTED", "threat": True, "icon": "🔴"},
        {"phase": "ANALYZING MALWARE SIGNATURES", "status": "CRITICAL ALERT", "threat": True, "icon": "🚨"},
        {"phase": "ACTIVATING COUNTERMEASURES", "status": "NEUTRALIZING", "threat": True, "icon": "⚡"},
        {"phase": "SYSTEM SECURED", "status": "ALL CLEAR", "threat": False, "icon": "✅"}
    ]
    
    for i, scenario in enumerate(scenarios):
        progress = (i + 1) / len(scenarios)
        progress_bar.progress(progress)
        
        with simulation_container.container():
            if scenario["threat"]:
                st.markdown(f"""
                <div class="premium-card critical-alert">
                    <div style="display: flex; align-items: center; gap: 1rem;">
                        <div style="font-size: 2rem;">{scenario['icon']}</div>
                        <div>
                            <div style="font-size: 1.5rem; color: #ff4444;">{scenario['phase']}</div>
                            <div style="color: #ff8888;">{scenario['status']}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="premium-card">
                    <div style="display: flex; align-items: center; gap: 1rem;">
                        <div style="font-size: 2rem;">{scenario['icon']}</div>
                        <div>
                            <div style="font-size: 1.5rem; color: #00ff80;">{scenario['phase']}</div>
                            <div style="color: #88ff88;">{scenario['status']}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        time.sleep(2)

# ===== BOTTOM STATUS BAR =====
st.markdown("---")

current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
status_cols = st.columns([1, 1, 1])

with status_cols[0]:
    st.markdown(f"<div style='text-align: center; color: #00ffff;'>🕒 {current_time}</div>", unsafe_allow_html=True)

with status_cols[1]:
    st.markdown("<div style='text-align: center; color: #00ff80;'>🛡️ SYSTEM STATUS: SECURE</div>", unsafe_allow_html=True)

with status_cols[2]:
    st.markdown("<div style='text-align: center; color: #00ffff;'>🌐 NETWORK: ENCRYPTED</div>", unsafe_allow_html=True)

# ===== FOOTER =====
st.markdown("""
<div style="text-align: center; color: #88ffff; font-size: 0.8rem; margin-top: 2rem;">
    <div>⚡ AI THRESHIELD QUANTUM DEFENSE PLATFORM</div>
    <div style="color: #6666ff;">NEURAL NETWORKS ACTIVE • REAL-TIME PROTECTION • ENTERPRISE GRADE</div>
</div>
""", unsafe_allow_html=True)