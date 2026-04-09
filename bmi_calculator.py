import streamlit as st

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Bebas+Neue&display=swap');

  html, body, [class*="css"] {
    font-family: 'Space Mono', monospace;
    background-color: #f5f0e8;
    color: #1a1a1a;
  }

  .stApp { background-color: #f5f0e8; }

  .block-container { padding: 3rem 2rem; max-width: 600px; }

  h1 {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 4rem;
    letter-spacing: 0.05em;
    color: #1a1a1a;
    line-height: 1;
    margin-bottom: 0;
  }

  .subtitle {
    font-size: 0.75rem;
    color: #888;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 2rem;
  }

  .result-box {
    background: #1a1a1a;
    border-radius: 12px;
    padding: 2.5rem;
    text-align: center;
    margin: 1.5rem 0;
  }

  .bmi-number {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 6rem;
    line-height: 1;
    color: #f5f0e8;
  }

  .bmi-category {
    font-size: 0.85rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-top: 0.5rem;
    font-weight: 700;
  }

  .scale-bar {
    display: flex;
    border-radius: 6px;
    overflow: hidden;
    height: 10px;
    margin: 1.5rem 0 0.4rem 0;
  }

  .scale-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.65rem;
    color: #888;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }

  .info-row {
    display: flex;
    justify-content: space-between;
    background: #ede8df;
    border-radius: 8px;
    padding: 1rem 1.5rem;
    margin-top: 1rem;
    font-size: 0.8rem;
    color: #555;
  }

  div.stButton > button {
    background: #1a1a1a;
    color: #f5f0e8;
    font-family: 'Space Mono', monospace;
    font-weight: 700;
    border: none;
    border-radius: 6px;
    padding: 0.7rem 2rem;
    font-size: 0.9rem;
    width: 100%;
    letter-spacing: 0.05em;
    transition: opacity 0.2s;
    margin-top: 0.5rem;
  }
  div.stButton > button:hover { opacity: 0.75; }

  div[data-testid="stNumberInput"] label {
    font-size: 0.7rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #888;
  }

  hr { border-color: #ddd; margin: 1.5rem 0; }
</style>
""", unsafe_allow_html=True)


# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1>BMI<br>Calculator</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">Body Mass Index</p>', unsafe_allow_html=True)

# ── Inputs ────────────────────────────────────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    weight = st.number_input("Weight (kg)", min_value=1.0, max_value=500.0, value=70.0, step=0.5)
with col2:
    height = st.number_input("Height (m)", min_value=0.5, max_value=3.0, value=1.75, step=0.01)

calculate = st.button("Calculate BMI")

# ── Calculation & result ──────────────────────────────────────────────────────
if calculate or weight or height:

    if height <= 0:
        st.error("Height must be greater than 0.")
        st.stop()

    bmi = weight / (height * height)
    bmi_display = f"{bmi:.1f}"

    # Category and color
    if bmi < 18.5:
        category = "Underweight"
        color = "#5b9bd5"
        bar_pos = max(int((bmi / 18.5) * 25), 2)
    elif bmi < 25.0:
        category = "Normal Weight"
        color = "#4caf82"
        bar_pos = 25 + int(((bmi - 18.5) / 6.5) * 25)
    elif bmi < 30.0:
        category = "Overweight"
        color = "#f0a040"
        bar_pos = 50 + int(((bmi - 25.0) / 5.0) * 25)
    else:
        category = "Obese"
        color = "#e05555"
        bar_pos = min(75 + int(((bmi - 30.0) / 10.0) * 25), 98)

    # Result box
    st.markdown(f"""
    <div class="result-box">
      <div class="bmi-number" style="color:{color};">{bmi_display}</div>
      <div class="bmi-category" style="color:{color};">{category}</div>
    </div>
    """, unsafe_allow_html=True)

    # Scale bar
    st.markdown(f"""
    <div class="scale-bar">
      <div style="flex:2; background:#5b9bd5;"></div>
      <div style="flex:2.6; background:#4caf82;"></div>
      <div style="flex:2; background:#f0a040;"></div>
      <div style="flex:3.4; background:#e05555;"></div>
    </div>
    <div style="position:relative; height:14px; margin-bottom:0.2rem;">
      <div style="position:absolute; left:{bar_pos}%; transform:translateX(-50%); font-size:1.1rem;">▲</div>
    </div>
    <div class="scale-label">
      <span>Underweight &lt;18.5</span>
      <span>Normal 18.5–24.9</span>
      <span>Overweight 25–29.9</span>
      <span>Obese ≥30</span>
    </div>
    """, unsafe_allow_html=True)

    # Input summary
    st.markdown(f"""
    <div class="info-row">
      <span>Weight: <b>{weight} kg</b></span>
      <span>Height: <b>{height} m</b></span>
      <span>BMI = {weight} / ({height} × {height})</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.caption("BMI = Weight (kg) / Height² (m). BMI is a screening tool, not a diagnostic measure.")
