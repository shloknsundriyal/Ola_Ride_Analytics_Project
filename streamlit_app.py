import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Ola Ride Insights", layout="wide")

st.markdown("""
<style>
.stApp {background-color: #0f172a; color: white;}
h1, h2, h3, h4 {color: white;}
</style>
""", unsafe_allow_html=True)

# KPI Card
def kpi_card(title, value, color="#1e3a8a"):
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, {color}, #2563eb);
    padding: 20px; border-radius: 15px; text-align: center; color: white;">
    <h5>{title}</h5>
    <h2>{value}</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>🚖 Ola Ride Insights Dashboard</h1>", unsafe_allow_html=True)

df = pd.read_csv("finally_ola.csv")


st.sidebar.header("Filters")

vehicle_filter = st.sidebar.multiselect(
    "Select Vehicle Type",
    df['vehicle_type'].unique(),
    default=df['vehicle_type'].unique()
)

filtered_df = df[df['vehicle_type'].isin(vehicle_filter)]

page = st.sidebar.radio("📂 Select View", [
    "Overall", "Vehicle Type", "Revenue", "Cancellation", "Ratings"
])

if page == "Overall":
    st.header("📊 Overall Analysis")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rides", len(filtered_df))
    col2.metric("Revenue", f"₹ {filtered_df['booking_value'].sum():,}")
    col3.metric("Avg Distance", round(filtered_df['ride_distance'].mean(), 2))
    col4.metric("Customer Cancels", filtered_df['canceled_rides_by_customer'].sum())

    col1, col2 = st.columns(2)

    with col1:
        trend = filtered_df.groupby('date_only')['booking_id'].count().reset_index()
        fig = px.line(trend, x='date_only', y='booking_id')
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        status = filtered_df['booking_status'].value_counts().reset_index()
        status.columns = ['booking_status', 'count']
        fig = px.bar(status, x='booking_status', y='count')
        st.plotly_chart(fig, use_container_width=True)

elif page == "Vehicle Type":
    st.header("🚗 Vehicle Analysis")

    vehicle = filtered_df.groupby('vehicle_type')['ride_distance'].mean().reset_index()
    fig = px.bar(vehicle, x='vehicle_type', y='ride_distance')
    st.plotly_chart(fig, use_container_width=True)

elif page == "Revenue":
    st.header("💰 Revenue")

    col1, col2 = st.columns(2)

    with col1:
        revenue = filtered_df.groupby('payment_method')['booking_value'].sum().reset_index()
        fig = px.bar(revenue, x='payment_method', y='booking_value')
        st.plotly_chart(fig)

    with col2:
        top = filtered_df.groupby('customer_id')['booking_value'].sum().reset_index().sort_values(by='booking_value', ascending=False).head(5)
        fig = px.bar(top, x='customer_id', y='booking_value')
        st.plotly_chart(fig)

elif page == "Cancellation":
    st.header("❌ Cancellation")

    cancel_df = pd.DataFrame({
        "Type": ["Customer", "Driver"],
        "Count": [
            filtered_df['canceled_rides_by_customer'].sum(),
            filtered_df['canceled_rides_by_driver'].sum()
        ]
    })

    fig = px.bar(cancel_df, x='Type', y='Count')
    st.plotly_chart(fig)

    reasons = filtered_df['incomplete_rides_reason'].value_counts().reset_index()
    reasons.columns = ['Reason', 'Count']

    fig = px.bar(reasons, x='Reason', y='Count')
    st.plotly_chart(fig)

elif page == "Ratings":
    st.header("⭐ Ratings")

    col1, col2 = st.columns(2)

    col1.metric("Customer Rating", round(filtered_df['customer_rating'].mean(), 2))
    col2.metric("Driver Rating", round(filtered_df['driver_ratings'].mean(), 2))

    ratings = filtered_df.groupby('vehicle_type')['customer_rating'].mean().reset_index()
    fig = px.bar(ratings, x='vehicle_type', y='customer_rating')
    st.plotly_chart(fig)

st.markdown("---")
st.subheader("📋 Data Preview")
st.dataframe(filtered_df.head(100))