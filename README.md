# IoT-Based Air Quality & Pollution Monitoring Dashboard

## Project Overview

The IoT-Based Air Quality & Pollution Monitoring Dashboard is a Python-based simulation project designed to monitor environmental conditions such as Air Quality Index (AQI), Temperature, and Humidity. The system generates real-time sensor data, analyzes pollution levels, stores records in CSV format, and visualizes trends through an interactive Streamlit dashboard.

This project demonstrates how IoT monitoring systems can be developed using software simulation without requiring physical hardware components.

---

## Objectives

- Monitor Air Quality Index (AQI)
- Track Temperature and Humidity levels
- Generate pollution alerts based on AQI values
- Store environmental data for analysis
- Visualize sensor data using graphs and dashboards

---

## Features

- Virtual Sensor Simulation
- Air Quality Monitoring
- Temperature Monitoring
- Humidity Monitoring
- Pollution Alert System
- CSV Data Logging
- Interactive Dashboard
- Trend Analysis using Graphs
- Real-Time Data Visualization

---

## Technologies Used

- Python
- Pandas
- Streamlit
- Matplotlib
- CSV Data Storage

---

## Project Structure

```text
IoT-Air-Quality-Pollution

├── circuit_diagram/
├── dashboard/
│   └── dashboard.py
├── data/
│   └── air_quality_log.csv
├── docs/
├── images/
├── outputs/
├── python_simulation/
├── reports/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Working Principle

1. Virtual sensors generate AQI, Temperature, and Humidity values.
2. Python processes the generated data.
3. Pollution status is classified as:
   - Good
   - Moderate
   - Poor
   - Hazardous
4. Alert messages are generated when AQI exceeds the threshold.
5. Sensor data is stored in a CSV file.
6. Streamlit displays data and graphs through an interactive dashboard.

---

## Pollution Classification

| AQI Range | Status |
|------------|----------|
| 0 - 50 | Good |
| 51 - 100 | Moderate |
| 101 - 200 | Poor |
| Above 200 | Hazardous |

---

## Expected Outputs

- AQI Monitoring
- Temperature Monitoring
- Humidity Monitoring
- Pollution Status Detection
- Alert Generation
- CSV Data Storage
- AQI Trend Graph
- Temperature Trend Graph
- Humidity Trend Graph
- Interactive Dashboard

---

## Dashboard Outputs

The dashboard displays:

- Air Quality Data Table
- AQI Trend Graph
- Temperature Trend Graph
- Humidity Trend Graph

---

## Future Enhancements

- Real Sensor Integration (MQ135, DHT11)
- ESP32 Connectivity
- Cloud Data Storage
- Mobile Application Integration
- Email and SMS Alerts
- AI-Based Pollution Prediction

---

## Note

This project was implemented using Python-based virtual sensor simulation. No physical hardware components were used. The sensor values are generated programmatically to simulate real-world environmental monitoring conditions.


