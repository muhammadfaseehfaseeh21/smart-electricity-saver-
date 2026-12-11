
# ⚡ Smart Electricity Saver

## Project Overview
Smart Electricity Saver is an MVP project designed to help users monitor electricity consumption and estimate their electricity costs through an interactive dashboard.

The dashboard allows users to enter electricity units and per-unit tariff manually. It automatically calculates the estimated energy cost.

## Features

1. **Editable Electricity Units**
   - Users can manually enter consumed electricity units during the MVP demonstration.
   - Automatic meter readings will be supported after hardware integration.

2. **Manual Per Unit Tariff**
   - Users can enter their electricity rate per unit.

3. **Automatic Estimated Bill**
   - The system calculates the estimated energy cost automatically.

   Formula:
   Estimated Energy Cost = Units Consumed × Per Unit Tariff

4. **Weekly Consumption Graph**
   - Displays sample daily electricity consumption from Monday to Sunday.
   - Will support automatic updates after hardware and database integration.

5. **High Consumption Alert**
   - Displays an alert when sample daily consumption exceeds the user's selected limit.

6. **Electricity Saving Tips**
   - Provides practical suggestions to reduce electricity consumption.

## Technologies Used

- Python
- Streamlit
- Pandas

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## How to Use

1. Open the Smart Electricity Saver dashboard.
2. Enter electricity units in the sidebar.
3. Enter the per-unit electricity tariff.
4. The estimated energy cost will be calculated automatically.
5. View the weekly consumption graph.
6. Set a daily consumption alert limit.
7. Read electricity-saving tips.

## Example Calculation

- Electricity Units: 100
- Per Unit Tariff: Rs. 40

Estimated Energy Cost:

100 × 40 = Rs. 4,000

Note: This is an estimated energy cost. Taxes, fixed charges, and other bill components are not included.

## Hardware Integration (Future Development)

The future hardware-based system will include:

- Energy Meter / Measurement Circuit
- ESP32 Microcontroller
- Wi-Fi Communication
- Database for storing daily readings

After hardware integration, actual electricity consumption readings will be sent automatically to the dashboard.

## Current MVP Limitations

- Electricity units are entered manually.
- Weekly graph uses sample data.
- Alerts are based on sample daily readings.
- Saving tips are predefined.
- Real hardware integration is not yet implemented.

## Future Improvements

- Automatic real-time electricity monitoring.
- Automatic weekly and monthly consumption history.
- Individual appliance monitoring.
- AI-based electricity-saving recommendations.
- More detailed electricity bill estimation.

## Project Type

Entrepreneurship / Minimum Viable Product (MVP)

---

Developed as a Smart Electricity Saver project.
