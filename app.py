
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title='US Used Car Sales Dashboard',
    page_icon='🚗',
    layout='wide'
)

# Load and cache the dataset
@st.cache_data
def load_data():
    return pd.read_csv('vehicles.csv')

car_data = load_data()

# Main header
st.title('US Used Car Sales Dashboard')

# Introduction
st.write("""
This application allows users to explore used car listings
in the United States through interactive data visualizations.
""")


# Key performance indicators
col1, col2, col3 = st.columns(3)

col1.metric(
    'Total Listings',
    f'{len(car_data):,}'
)

col2.metric(
    'Median Price',
    f'${car_data["price"].median():,.0f}'
)

col3.metric(
    'Median Mileage',
    f'{car_data["odometer"].median():,.0f}'
)

st.divider()

# Histogram section
st.header('Mileage Distribution')
st.write("""
Explore the distribution of vehicle mileage across used car
listings. Each bar represents the number of listings within
a specific mileage range.
""")

hist_checkbox = st.checkbox('Show histogram', value=True)

if hist_checkbox:
    fig = px.histogram(
        car_data,
        x='odometer',
        labels={'odometer': 'Mileage'},
        title='Vehicle Mileage Distribution'
    )
    fig.update_yaxes(title_text='Number of Listings')
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Scatter plot section
st.header('Mileage vs. Price')
st.write("""
Explore the relationship between vehicle mileage and asking
price. Each point represents an individual car listing.
""")

scatter_checkbox = st.checkbox('Show scatter plot', value=True)

if scatter_checkbox:
    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        labels={'odometer': 'Mileage', 'price': 'Price (USD)'},
        title='Mileage vs. Price'
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.caption(
    'Developed by João Vitor Padilha | '
    'TripleTen Data Analytics Project'
)
