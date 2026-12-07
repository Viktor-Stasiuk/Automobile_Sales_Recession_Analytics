# Automobile Sales & Economic Recession Analytics (EDA, Geospatial Map & Interactive Dash Dashboard)

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Matplotlib & Seaborn](https://img.shields.io/badge/Matplotlib%20%26%20Seaborn-Visualizations-4c8cbf)
![Folium](https://img.shields.io/badge/Folium-Geospatial%20Choropleth-77B829)
![Plotly Dash](https://img.shields.io/badge/Plotly%20Dash-Interactive%20Dashboard-3F4F75?logo=plotly&logoColor=white)

## Project Overview

An end-to-end data visualization and interactive reporting project analyzing historical automobile sales data (**1980–2023**) for **XYZAutomotives** across six economic recession periods (including the 1981–82 recession, 2007–09 Great Recession, and the 2020 Covid-19 downturn).

The project consists of two integrated components:
1. **Exploratory Visual Analysis (`notebooks/automobile_sales_recession_analysis.ipynb`)** — 10 visual analyses built with **Matplotlib**, **Seaborn**, and **Folium** (including a US states choropleth map using GeoJSON boundaries).
2. **Interactive Executive Dashboard (`dashboard/app.py`)** — a reactive web application built with **Plotly** and **Dash**, allowing stakeholders to toggle dynamically between **Recession Period Statistics** and **Yearly Statistics** (1980–2023).

---

## Key Analytical Insights

- **Severe Recession Impact on Overall Demand:** Average automobile sales drop sharply during recession years compared to non-recession periods, with steep declines visible in 1981–82, 1991, 2000–01, 2007–09, and 2020.
- **Luxury vs. Budget Resilience:** Discretionary segments (**ExecutiveCar** and **Sports**) suffer the steepest contractions during recessions, while practical, lower-priced segments (**SuperMiniCar**, **SmallFamilyCar**, **MediumFamilyCar**) retain stronger demand.
- **Advertising Budget Strategy:** **82.7%** of total advertising expenditure occurred during non-recession periods vs. **17.3%** during recessions. During downturns, ad spend shifted heavily toward affordable segments (**SmallFamilyCar** 25.2%, **MediumFamilyCar** 24.4%, **SuperMiniCar** 22.4%).
- **Macroeconomic Drivers:** Lower GDP, higher unemployment rates (notably above 3%), lower consumer confidence, and higher vehicle prices all correlate with reduced recession-era vehicle sales.
- **Seasonality:** Non-recession sales exhibit notable spikes in **April** and **December**.

---

## Dashboard Previews

### Recession Period Statistics
![Recession Period Statistics Dashboard](images/dashboard_recession_statistics.png)

### Yearly Statistics Report
![Yearly Statistics Dashboard](images/dashboard_yearly_statistics.png)

---

## Repository Structure

```text
automobile-sales-recession-analytics/
├── dashboard/
│   └── app.py                                   # Interactive Plotly Dash web application
├── data/
│   └── us-states.json                           # US states GeoJSON for Folium choropleth
├── images/
│   ├── dashboard_recession_statistics.png       # Recession report view preview
│   └── dashboard_yearly_statistics.png          # Yearly report view preview
├── notebooks/
│   └── automobile_sales_recession_analysis.ipynb # Full EDA notebook (Matplotlib, Seaborn, Folium)
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

---

## Getting Started

### 1. Clone the Repository & Install Dependencies
```bash
git clone https://github.com/<your-username>/automobile-sales-recession-analytics.git
cd automobile-sales-recession-analytics
pip install -r requirements.txt
```

### 2. Run the Exploratory Analysis Notebook
```bash
jupyter notebook notebooks/automobile_sales_recession_analysis.ipynb
```

### 3. Launch the Interactive Plotly Dash Dashboard
```bash
python dashboard/app.py
```
Then open `http://127.0.0.1:8050/` in your browser.

---

## Author & Credential

**Viktor Stasiuk** — Data Analytics & Visualization  
Completed as part of the IBM **Data Visualization with Python: Hands-On Projects** certification on Coursera (Dec 5, 2026).  
Certificate Verification: [https://coursera.org/verify/NY72ZST00GYO](https://coursera.org/verify/NY72ZST00GYO)
