import streamlit as st
import pandas as pd
import pickle

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Flight Fare Prediction",
    page_icon="✈️",
    layout="wide"
)

# =========================================================
# LOAD MODEL
# =========================================================

with open("pipe.pkl", "rb") as f:
    pipe = pickle.load(f)

# =========================================================
# CSS
# =========================================================

st.markdown("""
<style>

/* =========================
   PAGE
========================= */

.stApp {
    background: #f5f9fd;
}

.block-container {
    padding-top: 1.5rem;
}


/* =========================
   SIDEBAR
========================= */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #172033);
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p {
    color: white !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #111827 !important;
}


/* =========================
   MAIN TITLE
========================= */

.main-title {
    font-size: 43px;
    font-weight: 800;
    color: #111827;
}

.title-line {
    width: 70px;
    height: 4px;
    background: #3b82f6;
    border-radius: 10px;
    margin: 18px 0 25px;
}


/* =========================
   GREEN PRICE CARD
========================= */

.fare-card {
    background: linear-gradient(
        135deg,
        #20c997,
        #0f9f8f
    );
    border-radius: 15px;
    padding: 25px;
    margin: 10px 0 20px;
    color: white;
    box-shadow: 0 6px 20px rgba(15,118,110,.18);
}

.fare-title {
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 8px;
}

.fare-price {
    font-size: 45px;
    font-weight: 800;
    margin: 5px 0;
}

.fare-subtitle {
    font-size: 14px;
    color: #e6fffb;
}


/* =========================
   FLIGHT SUMMARY CARDS
========================= */

.info-card {
    background: white;
    border: 1px solid #dbeafe;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(15,23,42,.07);
}

.info-title {
    color: #2563eb;
    font-weight: 700;
}

.info-value {
    font-size: 20px;
    font-weight: 700;
    color: #172033;
}

.info-small {
    font-size: 13px;
    color: #64748b;
}


/* =========================
   SECTION TITLES
========================= */

.dashboard-title {
    font-size: 25px;
    font-weight: 750;
    color: #172033;
    margin-top: 15px;
}


/* =========================
   PREDICT BUTTON
========================= */

.stButton > button {
    background: #2563eb;
    color: white !important;
    border: 0;
    border-radius: 9px;
    height: 48px;
    font-size: 17px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #1d4ed8;
}


/* =========================
   FOOTER
========================= */

.footer {
    text-align: center;
    color: #64748b;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## ✈️ Flight Fare")
    st.caption("Prediction App")
    st.divider()

    st.markdown("### 📝 Enter Flight Details")

    airline = st.selectbox(
        "✈️ Airline",
        [
            "Jet Airways",
            "IndiGo",
            "Air India",
            "Multiple carriers",
            "SpiceJet",
            "Vistara",
            "Air Asia",
            "GoAir",
            "Multiple carriers Premium economy",
            "Jet Airways Business",
            "Vistara Premium economy",
            "Trujet"
        ]
    )

    source = st.selectbox(
        "🛫 From",
        [
            "Delhi",
            "Kolkata",
            "Banglore",
            "Mumbai",
            "Chennai"
        ]
    )

    destination = st.selectbox(
        "🛬 To",
        [
            "Cochin",
            "Banglore",
            "Delhi",
            "New Delhi",
            "Hyderabad",
            "Kolkata"
        ]
    )

    journey_day = st.number_input(
        "📅 Journey Day",
        1, 31, 15
    )

    journey_month = st.number_input(
        "📅 Journey Month",
        1, 12, 5
    )

    total_stops = st.selectbox(
        "🔄 Total Stops",
        [0, 1, 2, 3, 4]
    )

    duration = st.number_input(
        "⏱️ Duration (minutes)",
        5, 3000, 150
    )

    st.markdown("### 🕐 Departure")

    dep_hour = st.number_input(
        "Departure Hour",
        0, 23, 10
    )

    dep_minute = st.number_input(
        "Departure Minute",
        0, 59, 30
    )

    st.markdown("### 🕐 Arrival")

    arrival_hour = st.number_input(
        "Arrival Hour",
        0, 23, 13
    )

    arrival_minute = st.number_input(
        "Arrival Minute",
        0, 59, 20
    )

    predict = st.button(
        "✈️ Predict Flight Fare",
        use_container_width=True
    )


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">✈️ Flight Fare Prediction App</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="title-line"></div>',
    unsafe_allow_html=True
)


# =========================================================
# PREDICTION
# =========================================================

if predict:

    data = pd.DataFrame({
        "Airline": [airline],
        "Source": [source],
        "Destination": [destination],
        "Duration": [duration],
        "Total_Stops": [total_stops],
        "Journey_Day": [journey_day],
        "Journey_Month": [journey_month],
        "Dep_Hour": [dep_hour],
        "Dep_Minute": [dep_minute],
        "Arrival_Hour": [arrival_hour],
        "Arrival_Minute": [arrival_minute]
    })

    prediction = pipe.predict(data)[0]

    st.markdown(
f"""<div class="fare-card">
<div class="fare-title">💰 Estimated Flight Fare</div>
<div class="fare-price">₹ {prediction:,.0f}</div>
<div class="fare-subtitle">Your estimated ticket price</div>
</div>""",
        unsafe_allow_html=True
    )
# =========================================================
# FLIGHT SUMMARY
# =========================================================

# FLIGHT SUMMARY

st.markdown(
    '<div class="dashboard-title">📋 Flight Summary</div>',
    unsafe_allow_html=True
)

cols = st.columns(4)

cards = [
    ("✈️ Airline", airline, "Selected Airline"),
    ("🛫 Route", f"{source} → {destination}", "Flight Route"),
    ("🔄 Stops", total_stops, "Total Stops"),
    ("⏱️ Duration", f"{duration} min", "Flight Duration")
]

for col, (title, value, small) in zip(cols, cards):

    with col:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-title">{title}</div>
                <div class="info-value">{value}</div>
                <div class="info-small">{small}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# INSIGHTS
# =========================================================

st.markdown(
    '<div class="dashboard-title">📊 Flight Insights</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns(2)


with c1:

    st.markdown("#### 🛫 Journey Information")

    st.dataframe(
        pd.DataFrame({
            "Details": [
                "Airline",
                "From",
                "To",
                "Stops"
            ],
            "Value": [
                airline,
                source,
                destination,
                total_stops
            ]
        }),
        hide_index=True,
        use_container_width=True
    )


with c2:

    st.markdown("#### 🕐 Flight Timing")

    st.dataframe(
        pd.DataFrame({
            "Details": [
                "Departure",
                "Arrival",
                "Duration",
                "Journey Date"
            ],
            "Value": [
                f"{dep_hour:02d}:{dep_minute:02d}",
                f"{arrival_hour:02d}:{arrival_minute:02d}",
                f"{duration} minutes",
                f"{journey_day}/{journey_month}"
            ]
        }),
        hide_index=True,
        use_container_width=True
    )


# =========================================================
# MODEL INFO
# =========================================================

st.markdown("---")

c1, c2, c3 = st.columns(3)

c1.metric("🤖 Model", "Random Forest")
c2.metric("📈 R² Score", "0.81")
c3.metric("🎯 Prediction", "Regression")


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    '<div class="footer">✈️ Flight Fare Prediction System | Made with ❤️ using Streamlit</div>',
    unsafe_allow_html=True
)