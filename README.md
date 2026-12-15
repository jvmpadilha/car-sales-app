

# US Used Car Sales Dashboard

## Overview

An interactive web application for exploring used car
listings in the United States, developed as part of
the TripleTen Data Analytics program.

The project combines exploratory data analysis (EDA)
with an interactive Streamlit dashboard.

## Live Demo

[Access the Dashboard](https://car-sales-app-ojkz.onrender.com/)

Note: The application is hosted on Render's free tier
and may take some time to load after inactivity.

## Technologies Used

- Python
- pandas
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub
- Render

## Features

- Interactive vehicle mileage histogram.
- Interactive mileage versus price scatter plot.
- Dynamic indicators for total listings, median price,
  and median mileage.
- Cached dataset loading.
- Independent visualization controls.

## Key Findings

- The dataset contains 51,525 vehicle listings.
- 15.32% of listings have missing odometer values.
- 43,633 records were used for mileage-based analysis.
- Median vehicle price: $9,000.
- Median odometer value: 113,000.
- Pearson correlation between mileage and price: -0.420,
  indicating a moderate negative linear relationship.

## Project Structure

    car-sales-app/
    ├── .streamlit/
    ├── notebooks/
    │   └── EDA.ipynb
    ├── .gitignore
    ├── app.py
    ├── requirements.txt
    ├── vehicles.csv
    └── README.md

## Running Locally

Clone the repository:

    git clone https://github.com/jvmpadilha/car-sales-app.git
    cd car-sales-app

Create a virtual environment:

    python -m venv .venv

Activate the environment on Windows:

    .\.venv\Scripts\Activate.ps1

Install the dependencies:

    python -m pip install -r requirements.txt

Run the application:

    python -m streamlit run app.py

## Exploratory Data Analysis

The complete analysis is available in
[EDA.ipynb](notebooks/EDA.ipynb).

To execute the notebook locally, install the additional
Jupyter dependencies:

    python -m pip install ipykernel nbformat

## Limitations

- Missing odometer values may introduce selection bias.
- Potential outliers were retained.
- The odometer measurement unit was not confirmed.
- Correlation does not imply causation.

## Author

**João Vitor Martins Padilha**

Information Systems undergraduate | 42 Porto &
TripleTen student

[LinkedIn](https://www.linkedin.com/in/joao-vitor-padilha-26a070250/)
