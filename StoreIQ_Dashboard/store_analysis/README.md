# 📊 StoreIQ — Sales & Profit Intelligence Dashboard

A professional, interactive retail analytics platform built with Python (Flask) and Chart.js.

## ✨ Features

- **KPI Cards** — Total Sales, Profit, Orders, Customers at a glance
- **Interactive Filters** — Filter by Year, Region, and Category in real-time
- **Monthly Trend Charts** — Sales & Profit over time with toggle view
- **Year-over-Year Comparison** — Track annual growth
- **Category & Sub-Category Performance** — Donut charts + horizontal bar
- **Customer Segment Analysis** — Consumer, Corporate, Home Office
- **Discount Impact Analysis** — See how discounting affects margin
- **Regional Performance** — Bar chart + Radar chart
- **Top 15 States** — Ranked table with progress bars
- **Top 10 Products** — Sales, Profit, Units, Share
- **Ship Mode Mix** — Polar area chart
- **Upload Your Own Data** — CSV or Excel (Superstore format)

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate sample data (skip if using your own dataset)
```bash
python generate_data.py
```

### 3. Run the app
```bash
python app.py
```

### 4. Open browser
Navigate to: **http://localhost:5000**

## 📁 Project Structure
```
store_analysis/
├── app.py              # Flask web server
├── analytics.py        # Data analysis engine
├── generate_data.py    # Sample dataset generator
├── requirements.txt    # Python dependencies
├── data/
│   └── superstore.csv  # Dataset (auto-generated or uploaded)
└── templates/
    └── index.html      # Dashboard UI
```

## 📂 Dataset Format (Superstore)

Your CSV/Excel should contain these columns:
- `Order ID`, `Order Date`, `Ship Date`, `Ship Mode`
- `Customer ID`, `Customer Name`, `Segment`
- `Country`, `City`, `State`, `Region`
- `Category`, `Sub-Category`, `Product Name`
- `Sales`, `Quantity`, `Discount`, `Profit`

## 🎨 Design

- **Color Palette**: Sage green, warm gold, terracotta coral
- **Typography**: Playfair Display (headings) + DM Sans (body) + DM Mono (numbers)
- **Theme**: Editorial / Organic Luxury

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python + Flask |
| Data Processing | Pandas + NumPy |
| Charts | Chart.js 4.x |
| Fonts | Google Fonts |
| Styling | Pure CSS (no frameworks) |
