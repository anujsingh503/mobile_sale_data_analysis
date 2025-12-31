# Mobile Sale Data Analysis (2021–2024)

## Business Problem
The mobile retail business operates in a highly competitive market with frequent product launches, changing customer preferences, and multiple sales channels.  
From 2021 to 2024, the company has collected large volumes of transactional sales data but lacks data-driven insights to optimize sales performance, customer engagement, and revenue growth.

## Goal of This Analysis
- Identify top-performing brands and mobile models based on sales and revenue
- Analyze yearly and monthly sales trends (2021–2024)
- Understand city-wise and day-wise sales performance
- Evaluate customer purchasing patterns and repeat customers
- Analyze payment method preferences
- Measure customer satisfaction using ratings
- Provide actionable insights to improve sales strategy, inventory planning, and customer retention

---

## Dataset Column Descriptions

| Column Name         | Description |
|--------------------|-------------|
| transaction_id     | Unique identifier for each transaction |
| day                | Day of the transaction (numeric) |
| month              | Month of the transaction |
| year               | Year of the transaction |
| day_name           | Name of the day (Monday–Sunday) |
| brand              | Mobile brand name |
| mobile_model       | Mobile phone model |
| units_sold         | Number of units sold |
| price_per_unit     | Price of one mobile unit |
| total_sale         | Total revenue from the transaction |
| customer_name      | Name of the customer |
| customer_age       | Age of the customer |
| city               | City where the sale occurred |
| payment_method     | Mode of payment (Cash, Card, UPI, etc.) |
| customer_ratings   | Customer rating (1 to 5) |

---

## Project Objectives
- Understand brand-wise and model-wise sales performance
- Identify top revenue-generating mobile models
- Analyze sales trends over time
- Study customer behavior and preferences
- Evaluate payment method usage
- Measure customer satisfaction using ratings
- Identify repeat customers

---

## Research Questions
This project answers the following questions:
1. How do total units sold vary by brand?
2. Which mobile models generate the highest revenue?
3. What is the monthly and yearly sales trend?
4. On which day of the week are mobile sales highest?
5. Which city has the highest mobile sales?
6. How does average revenue per transaction vary by city?
7. Which payment method is most commonly used?
8. Which brands receive the highest customer ratings?
9. Do certain mobile models consistently receive higher ratings?
10. Are repeat customer names present in the dataset?

---

## Tools & Technologies Used
- Python (Pandas, NumPy, Matplotlib, Seaborn)
- SQL (PostgreSQL)
- Jupyter Notebook / VS Code
- Power BI (Dashboard & Visualization)
- Microsoft Excel

---

## Key Analyses Performed
- Brand-wise total units sold analysis
- Revenue analysis by mobile model
- Monthly and yearly sales trend analysis
- City-wise sales and revenue comparison
- Average revenue per transaction by city
- Brand-wise and model-wise customer ratings
- Repeat customer identification using frequency analysis
- Data cleaning and preprocessing

---

## Key Insights (Sample)
- Some brands dominate the market in terms of units sold
- Premium mobile models generate higher revenue
- Sales peak during certain months and weekdays
- Metro cities contribute the highest total sales
- Digital payment methods are preferred by most customers
- Certain models consistently receive higher customer ratings
- Repeat customers are present, indicating customer loyalty

---

## Project Structure
Mobile-Sale-Data-Analysis/
│
├── mobile_data.py
├── mobile_data.sql
├── Sales_Mobile_Data.pbix
├── Mobile Sales Data Analysis Report.docx
├── README.md

---

## How to Run This Project
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/mobile-sale-data-analysis.git
Open the project in Jupyter Notebook or VS Code

Install required Python libraries:

bash
Copy code
pip install pandas numpy matplotlib seaborn
Run the notebook cells step by step to view analysis and insights

Future Enhancements
Sales forecasting using Machine Learning

Advanced statistical testing

Automated Power BI dashboards

Real-time data integration

Author
Anuj Singh
Data Analyst | Python | SQL | Power BI
