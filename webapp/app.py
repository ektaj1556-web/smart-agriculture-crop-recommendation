import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(page_title="Smart Agriculture", page_icon="🌱", layout="wide")

df = pd.read_csv("../data/cleaned_dataset.csv")
model = joblib.load("../models/best_model.joblib")

st.markdown("""
<style>
.stApp {background:#f4f8f3;}
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#123d2b,#286b47);
}
[data-testid="stSidebar"] * {color:white;}
[data-testid="stSidebar"] h1 {font-size:31px;font-weight:900;}
[data-testid="stSidebar"] label {
    font-size:19px !important;font-weight:800 !important;
    padding:9px;
}
[data-testid="stSidebar"] label:hover {
    background:#43845a;border-radius:10px;
}

.page-heading {
    text-align:center;color:#17452f;
    font-size:38px;font-weight:900;
}
.page-subtitle {
    text-align:center;color:#607765;
    font-size:17px;margin-bottom:20px;
}
.banner {
    background:linear-gradient(100deg,#17452f,#70a878);
    color:white;padding:22px;border-radius:16px;
    text-align:center;font-size:23px;font-weight:900;
    margin-bottom:20px;
}

/* KPI CARDS */
[data-testid="stMetric"] {
    background:white;padding:18px;
    border:2px solid #a0c6a8;
    border-left:6px solid #34784a;
    border-radius:16px;
    box-shadow:0 4px 12px #17452f20;
}
[data-testid="stMetricLabel"] {
    font-size:18px !important;font-weight:800 !important;
}
[data-testid="stMetricValue"] {
    font-size:27px !important;font-weight:900 !important;
}

/* MAIN INPUT CONTAINER */
[data-testid="stVerticalBlockBorderWrapper"] {
    background:#ffffff !important;
    border:3px solid #286b47 !important;
    border-radius:18px !important;
    padding:16px !important;
    box-shadow:0 5px 15px #17452f25 !important;
}

/* SLIDER LABELS */
.stSlider label, .stSlider label p {
    color:#17452f !important;
    font-size:19px !important;
    font-weight:900 !important;
}

/* BLACK SLIDER */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background:#222222 !important;
    border:2px solid #111111 !important;
}
.stSlider [data-baseweb="slider"] div[data-testid="stTickBar"] {
    background:#333333 !important;
}

/* PREDICTION BUTTON */
.stButton button {
    background:linear-gradient(90deg,#17452f,#398653);
    color:white;border:2px solid #17452f;
    border-radius:12px;font-size:19px;
    font-weight:900;padding:12px;
}
.stButton button:hover {
    background:#43875a;color:white;
}

/* PREDICTION RESULT */
.result-card {
    background:linear-gradient(135deg,#e5f5e8,#ffffff);
    border:3px solid #398653;
    border-radius:20px;padding:25px;
    text-align:center;
    box-shadow:0 6px 18px #17452f25;
    margin-top:18px;
}
.result-title {
    color:#286b47;font-size:21px;font-weight:800;
}
.result-crop {
    color:#17452f;font-size:36px;
    font-weight:900;margin-top:10px;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("<h1>🌱 AgriSmart</h1>", unsafe_allow_html=True)
    st.markdown("### SMART FARMING SYSTEM")
    st.markdown("---")

    page = st.radio("NAVIGATION", [
        "📊 Crop Dashboard",
        "⚗️ Soil Analysis",
        "🌾 Crop Prediction"
    ])

    st.markdown("---")
    st.markdown(
        "<div style='text-align:center;font-size:85px;margin-top:20px;'>🪴</div>",
        unsafe_allow_html=True
    )
    st.markdown("<h3 style='text-align:center;'>Grow More</h3>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Grow Better • Farm Smarter</p>", unsafe_allow_html=True)

# COMMON VALUES
total_records = len(df)
crop_types = df["label"].nunique()
avg_rainfall = df["rainfall"].mean()
avg_temperature = df["temperature"].mean()

# PAGE 1: DASHBOARD
if page == "📊 Crop Dashboard":
    st.markdown("<div class='page-heading'>🌱 Smart Agriculture Dashboard</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-subtitle'>Data-driven insights for smarter farming</div>", unsafe_allow_html=True)
    st.markdown("<div class='banner'>🚜 Smart Farming • Better Crops • Better Future</div>", unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("📋 Total Records",f"{total_records:,}")
    c2.metric("🌾 Crop Types",crop_types)
    c3.metric("🌧️ Average Rainfall",f"{avg_rainfall:.2f}")
    c4.metric("🌡️ Average Temperature",f"{avg_temperature:.2f} °C")

    st.subheader("🌾 Crop Performance Analysis")
    crop = st.selectbox("Select Crop",["All"]+sorted(df["label"].unique()))
    filtered = df if crop=="All" else df[df["label"]==crop]

    left,right = st.columns(2)
    with left:
        chart = filtered.groupby("label")["NPK_total"].mean().reset_index()
        fig = px.bar(chart,x="label",y="NPK_total",title="Average NPK by Crop")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        distribution = filtered["label"].value_counts().reset_index()
        distribution.columns = ["Crop","Count"]
        fig = px.pie(distribution,names="Crop",values="Count",
                     hole=0.45,title="Crop Distribution")
        st.plotly_chart(fig,use_container_width=True)

# PAGE 2: SOIL ANALYSIS
elif page == "⚗️ Soil Analysis":
    st.markdown("<div class='page-heading'>⚗️ Soil Analysis</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-subtitle'>Understand soil nutrients for healthy crop growth</div>", unsafe_allow_html=True)
    st.markdown("<div class='banner'>🌿 Soil Health • Nutrient Analysis</div>", unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)
    c1.metric("🌱 Average Nitrogen",round(df["N"].mean(),2))
    c2.metric("🌿 Average Phosphorus",round(df["P"].mean(),2))
    c3.metric("🍃 Average Potassium",round(df["K"].mean(),2))

    st.subheader("Soil Nutrient Comparison")
    nutrient_data = df.groupby("label")[["N","P","K"]].mean().reset_index()
    fig = px.bar(nutrient_data,x="label",y=["N","P","K"],
                 barmode="group",title="Average NPK Levels by Crop")
    st.plotly_chart(fig,use_container_width=True)
    st.info("These values represent the average nutrient levels in the crop dataset.")

# PAGE 3: CROP PREDICTION
elif page == "🌾 Crop Prediction":
    st.markdown("<div class='page-heading'>🌾 Crop Prediction</div>", unsafe_allow_html=True)
    st.markdown("<div class='page-subtitle'>Find a suitable crop using soil and weather conditions</div>", unsafe_allow_html=True)
    st.markdown("<div class='banner'>🌱 Enter Your Farm Details</div>", unsafe_allow_html=True)

    input_columns = ["N","P","K","temperature","humidity","ph","rainfall"]
    input_labels = [
        "🌿 Nitrogen (N)","🌱 Phosphorus (P)","🍃 Potassium (K)",
        "🌡️ Temperature (°C)","💧 Humidity (%)","🧪 Soil pH",
        "🌧️ Rainfall (mm)"
    ]

    values = {}

    with st.container(border=True):
        st.markdown("<h3 style='text-align:center;color:#17452f;'>Soil and Weather Information</h3>",unsafe_allow_html=True)
        left,right = st.columns(2)

        for i,column in enumerate(input_columns):
            minimum = float(df[column].min())
            maximum = float(df[column].max())
            default = float(df[column].mean())

            if column in ["N","P","K"]:
                minimum,maximum = int(minimum),int(maximum)
                default = int(round(default))
                step = 1
            else:
                step = 0.1

            target = left if i%2==0 else right
            with target:
                with st.container(border=True):
                    values[column] = st.slider(
                        input_labels[i],minimum,maximum,default,
                        step=step,key="input_"+column
                    )

        predict = st.button("🌾 Predict Suitable Crop",use_container_width=True)

    if predict:
        input_data = pd.DataFrame([[
            values["N"],values["P"],values["K"],
            values["temperature"],values["humidity"],
            values["ph"],values["rainfall"],
            values["N"]+values["P"]+values["K"],
            values["N"]/(values["P"]+1)
        ]],columns=model.feature_names_in_)

        prediction = model.predict(input_data)[0]

        st.markdown(
            f"<div class='result-card'>"
            f"<div style='font-size:48px;'>🌱</div>"
            f"<div class='result-title'>YOUR RECOMMENDED CROP</div>"
            f"<div class='result-crop'>{prediction.capitalize()}</div>"
            f"<p style='color:#55705e;font-size:16px;'>"
            f"Based on your soil and weather conditions</p>"
            f"</div>",
            unsafe_allow_html=True
        )
        
        