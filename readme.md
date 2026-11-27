# Sales Data Analysis Dashboard

## Project Overview
The Sales Data Analysis Dashboard is a Python-based web application developed using Streamlit. It helps users analyze sales data, understand business performance, and visualize important sales insights through interactive charts.

## Features
- Upload CSV and Excel sales datasets
- Data cleaning and preprocessing
- Total Revenue calculation
- Total Orders and Quantity analysis
- Average Order Value calculation
- Product-wise sales analysis
- Category-wise sales distribution
- Monthly revenue analysis
- Region-wise sales analysis
- Interactive product and region filters
- Download filtered sales reports as CSV

## Technologies Used
- Python
- Pandas
- Matplotlib
- Streamlit
- OpenPyXL

## Project Structure
```text
Sales_Data_Analysis/
├── app.py
├── generate_dataset.py
├── data_exploration.py
├── data_cleaning.py
├── sales_analysis.py
├── visualization.py
├── requirements.txt
├── dataset/
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:
```bash
cd Sales_Data_Analysis
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
streamlit run app.py
```

## Dataset
The project includes a sample sales dataset containing:
- Order ID
- Order Date
- Product
- Category
- Quantity
- Unit Price
- Total Sales
- Region

## Dashboard Output
The dashboard displays interactive sales metrics and visualizations to help understand sales performance.
## Dashboard Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/datase/sales_dashboard.png)

## Project Status
Completed – Functional Streamlit Sales Dashboard.
