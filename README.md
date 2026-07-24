# Jar — Growth Intern Assignment

Data analysis and strategic write-up submitted for the Growth Intern role at Jar.

## 📁 Repository Structure

```
Jar-Growth-Intern-Assignment/
├── Report.pdf              # Full assignment report (Q1, Q2, Q3)
├── sales_analysis.py        # Python script used for all Q1 calculations
├── charts/                  # Visualizations generated from the analysis
│   ├── chart1_category.png       — Category-wise sales vs profit margin
│   ├── chart2_furniture_target.png — Furniture target vs actual sales trend
│   └── chart3_states.png         — Top 5 states: sales vs profit margin
└── output/                  # Intermediate CSV outputs from the analysis
    ├── part1_category_summary.csv
    ├── part1_subcategory_summary.csv
    ├── part2_furniture_target_trend.csv
    ├── part2_target_vs_actual.csv
    ├── part3_top5_states.csv
    └── part3_city_summary.csv
```

## 📊 What's Inside

**Question 1 — Sales Analysis** (Python / pandas)
- **Part 1:** Merged `List of Orders` and `Order Details` on Order ID; computed total sales, average profit per order, and profit margin by category and sub-category. Identified Clothing as the top-margin category (8.03%) and Furniture as the weakest (1.81%, driven by loss-making Tables).
- **Part 2:** Corrected a data-formatting issue in the Sales Target sheet (custom `mmm-d` date format where the day digit encodes the year) and analyzed Furniture target month-over-month change vs actual sales achievement, finding a mismatch between flat linear targets and seasonal demand spikes.
- **Part 3:** Identified the top 5 states by order count and compared sales/profit performance, flagging Punjab as the only top-5 state with a net-negative profit margin.

**Question 2 — App Exploration**
Five things the Jar app does well (low entry barrier, automation, trust-building custody/insurance, etc.) and five areas for improvement (fee transparency, withdrawal reliability, support responsiveness, etc.), based on hands-on exploration and current app-store feedback.

**Question 3 — Product Exploration**
A strategic write-up on new business opportunities Jar could pursue (diversified micro-SIPs, micro-insurance, gold-backed credit, jewellery marketplace expansion, embedded B2B auto-save) that build on its existing automation and trust with its user base.

## 🛠️ Tech Used
- Python (pandas, numpy) for data merging and analysis
- Matplotlib for visualizations
- Excel/openpyxl for reading source data

## 👤 Author
**Aarohi**
B.Tech (CSE-AI), Pranveer Singh Institute of Technology
