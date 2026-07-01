import streamlit as st
import numpy as np
import pandas as pd

# Set page configurations with an eco-friendly title and cute favicon
st.set_page_config(
    page_title="ID-BDM Eco-Calculator",
    page_icon="🌱",
    layout="centered"
)

# Custom CSS to make the interface cute, pastel, and user-friendly
st.markdown("""
    <style>
    .main {
        background-color: #F7FAF7;
    }
    h1 {
        color: #2E5A44;
        font-family: 'Comic Sans MS', cursive, sans-serif;
        text-align: center;
    }
    .subtitle {
        color: #5A8F76;
        text-align: center;
        font-size: 16px;
        margin-bottom: 25px;
    }
    .stButton>button {
        background-color: #4CAF50 !important;
        color: white !important;
        border-radius: 20px !important;
        border: none !important;
        padding: 10px 25px !important;
        font-weight: bold !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    .result-box {
        background-color: #FFF3CD;
        border-left: 6px solid #FFC107;
        padding: 15px;
        border-radius: 5px;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Application Header
st.markdown("<h1>🌱 Invasion-Driven Biodiversity Decline Model (ID-BDM)</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>A cute mathematical calculator to forecast urbanization & bio-invasion impact on ecosystems! 🐾</p>", unsafe_allow_html=True)

st.write("---")

# Section 1: Presets or Custom Inputs
st.subheader("🤖 Step 1: Select or Customize Your Scenario")
mode = st.radio("Choose Mode:", ["Use Macao Historical Presets 🇲🇴", "Enter My Own Custom Data 📝"])

# Default model presets from historical script data
presets = {
    "Guia Hill — Species Richness (S)": {"beta": 26.15, "current_val": 423.0},
    "Guia Hill — Shannon-Wiener (H')": {"beta": 3.49, "current_val": 5.279},
    "Lou Lim Ieoc Garden — Species Richness (S)": {"beta": 17.63, "current_val": 100.0},
    "Wetland — Species Richness (S)": {"beta": 20.31, "current_val": 194.0}
}

if mode == "Use Macao Historical Presets 🇲🇴":
    selected_preset = st.selectbox("Pick a historical hotspot indicator:", list(presets.keys()))
    beta = presets[selected_preset]["beta"]
    current_val = presets[selected_preset]["current_val"]
    st.info(f"✨ Loaded historical sensitivity coefficient (Beta, $\\beta$): **{beta}**")
else:
    col1, col2 = st.columns(2)
    with col1:
        current_val = st.number_input("Current Biodiversity Index Value ($X_{2026}$):", min_value=0.0, value=100.0, step=1.0)
    with col2:
        beta = st.number_input("Invasion Sensitivity Coefficient (Beta, $\\beta$):", min_value=0.0, value=20.0, step=0.1)

# Section 2: Future Urban Expansion Parameter Slide
st.subheader("🏙️ Step 2: Simulate Future Urbanization & Bio-Invasion")
st.write("Drag the slider to simulate the projected net increase of invasive species percentage ($\Delta I$) driven by city expansion over the next year:")

delta_I_percent = st.slider("Future Invasive Species Expansion Rate ($\Delta I$):", min_value=0, max_value=20, value=3, step=1, format="%d%%")
delta_I = delta_I_percent / 100.0

# Section 3: One-click Calculation Trigger
st.write("---")
if st.button("🚀 Calculate Future Decline Rate!"):
    # Core Math Formula: X_predicted = X_current * e^(-beta * delta_I)
    predicted_val = current_val * np.exp(-beta * delta_I)
    decline_rate = (predicted_val - current_val) / current_val
    
    st.subheader("📊 Simulation Forecast Results")
    
    # Display Key Performance Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric(label="Current Value", value=f"{current_val:.2f}")
    c2.metric(label="Predicted Future Value", value=f"{predicted_val:.2f}", delta=f"{predicted_val - current_val:.2f}", delta_color="inverse")
    c3.metric(label="Expected Decline Rate", value=f"{decline_rate * 100:.1f}%", delta="-Collapse Risk", delta_color="off")
    
    # Interactive cute conditional messages
    st.markdown("<div class='result-box'>", unsafe_allow_html=True)
    st.markdown("### 📢 Eco-Guardian Warning Alert!")
    if abs(decline_rate) > 0.40:
        st.error(f"🚨 **Critical Danger!** An expansion of **{delta_I_percent}%** in invasive species will wipe out **{abs(decline_rate)*100:.1f}%** of native diversity! The ecosystem is facing an immediate cliff-edge structural collapse. **Urgent habitat restoration is required!** 🌲💔")
    elif abs(decline_rate) > 0.15:
        st.warning(f"⚠️ **Moderate Alert!** Biodiversity is projected to drop by **{abs(decline_rate)*100:.1f}%**. Rare and vulnerable native species will experience localized extinctions. Let's take preventative measures! 🛑🌿")
    else:
        st.success(f"🍃 **Stable Status:** Expected decline is minor (**{abs(decline_rate)*100:.1f}%**). However, keep up the monitoring to maintain ecological equilibrium! 🪷🦊")
    st.markdown("</div>", unsafe_allow_html=True)

# Educational Footer Sidebar
st.sidebar.markdown("### 📚 How it works?")
st.sidebar.markdown("""
The calculations use the **Invasion-Driven Biodiversity Decline Model (ID-BDM)** negative exponential law:
$$X_{predicted} = X_{current} \cdot e^{-\\beta \cdot \Delta I}$$

- **$X$** = Biodiversity Metrics (e.g. Richness)[cite: 3]
- **$\Delta I$** = Net increase of invasive species ratio[cite: 3]
- **$\\beta$** = Sensitivity Parameter[cite: 3]
""")
st.sidebar.write("---")
st.sidebar.markdown("🐾 *Save our urban green spaces, protect our local flora and fauna!*")

#pip install streamlit numpy pandas
#streamlit run python calculator.py