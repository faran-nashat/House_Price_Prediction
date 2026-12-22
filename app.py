import streamlit as st

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠"
)

st.title("🏠 House Price Prediction")
st.write("Enter the house details to predict its price.")

# Model values from Google Colab
intercept = -3.1336496489

area_coef = 0.0533693883
bedrooms_coef = 1.0893243002
bathrooms_coef = 1.0208080902
age_coef = 0.5459218784
distance_coef = -3.0361285224

# User inputs
area = st.number_input(
    "Area (Square Feet)", min_value=100, value=1200
)

bedrooms = st.number_input(
    "Number of Bedrooms", min_value=1, value=3
)

bathrooms = st.number_input(
    "Number of Bathrooms", min_value=1, value=2
)

age = st.number_input(
    "House Age (Years)", min_value=0, value=5
)

distance = st.number_input(
    "Distance to City (KM)", min_value=0.0, value=5.0
)

if st.button("Predict House Price"):

    price = (
        intercept
        + area * area_coef
        + bedrooms * bedrooms_coef
        + bathrooms * bathrooms_coef
        + age * age_coef
        + distance * distance_coef
    )

    st.success("Prediction completed!")

    st.subheader(f"Estimated House Price: ₹{price:.2f} Lakhs")