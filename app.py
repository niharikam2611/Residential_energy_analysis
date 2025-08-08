from analytics import load_energy_data,visualize_daily_usage,usage_by_appliance,hourly_base_usage # type: ignore
import streamlit as st
# if name=="main":
#     df=load_energy_data()
#     visualize_daily_usage(df)
#     usage_by_appliance(df)
#     hourly_base_usage(df)

#---Dashboard Header ---#
st.markdown("<h1 style='text-align:center;'>🏡AI Smart Energy Console</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Detect •Forecast •Optimize ⚙</h3>", unsafe_allow_html=True)
# --- Custom CSS for Metric Boxes --- #
st.markdown("""
    <style>
    .metric-box {
        background-color: #1f2937;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        text-align: center;
        color: white;
        margin-top: 10px;
    }
    .metric-box h4 {
        font-size: 1.6rem;
        color: white;
        margin: 0;
    }
    .metric-box h2 {
        font-size: 1.0rem;
        margin: 5px 0 0 0;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# === Load Data ===#
df = load_energy_data()
#---Metric Cards----
col1,col2,col3=st.columns(3)
with col1:
    st.markdown(f"<div class='metric-box'><h4>Total Usage</h4><h2>{round(df['total_usage'].sum(),2)} kWh</h2></div>", unsafe_allow_html=True)
with col2:
    avg_day=round(df.groupby(df['timestamp'].dt.date)['total_usage'].sum().mean(),2)
    st.markdown(f"<div class='metric-box'><h4>Average Daily Usage</h4><h2>{avg_day} kWh</h2></div>", unsafe_allow_html=True)
with col3:
    ac_pct=round((df['ac_usage'].sum() / df['total_usage'].sum()) * 100, 1)
    st.markdown(f"<div class='metric-box'><h4>AC Usage</h4><h2>{ac_pct}%</h2></div>", unsafe_allow_html=True)
# === Charts ===#
st.markdown("## Daily Usage Trend")
st.pyplot(visualize_daily_usage(df))

st.markdown("## Appliance-Based Usage")
st.pyplot(usage_by_appliance(df))


st.markdown("## Hourly Usage Pattern")
st.pyplot(hourly_base_usage(df))