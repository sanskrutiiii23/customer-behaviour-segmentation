# Retail Customer Behavior Segmentation & Analytics

End-to-end data analytics project analyzing **3,900 retail customer transactions** to uncover purchasing patterns, customer loyalty segments, discount behavior, shipping preferences, and demographic revenue drivers using **Python**, **PostgreSQL**, **SQL**, and **Power BI**.

---

## Power BI Dashboard

![Customer Behaviour Segmentation Power BI Dashboard](images/powerbi_dashboard.jpg)

- **KPIs:** 3.9K customers · USD 59.76 average purchase amount · 3.75 average review rating
- **Interactive Slicers:** Subscription Status, Gender, Category (`Accessories`, `Clothing`, `Footwear`, `Outerwear`), and Shipping Type
- **Dashboard Views:** Subscription split (`27%` subscribed vs `73%` non-subscribed), Revenue & Sales by Category, and Revenue & Sales by Age Group

---

## Tech Stack & Project Structure

- **Python (`pandas`, `SQLAlchemy`, `psycopg2`, `matplotlib`, `seaborn`)** — Data cleaning, feature engineering, PostgreSQL ingestion, and chart generation
- **PostgreSQL & SQL** — Business analysis across 10 analytical queries
- **Power BI** — Interactive executive segmentation dashboard

| File / Folder | Description |
| --- | --- |
| `customer_shopping_behavior.csv` | Raw retail transactions dataset (3,900 rows, 18 columns) |
| `customer_shopping_behaviour_ananlysis.ipynb` | Data cleaning, feature engineering, CSV export, and PostgreSQL upload |
| `customer_clean.csv` | Cleaned dataset (3,900 rows, 19 columns, zero missing values) |
| `analytitcs.sql` | 10 SQL business queries against `analytics_project.shopping` |
| `make_charts.py` | Generates visualization PNGs from PostgreSQL into `charts/` |
| `charts/` | Exploratory & SQL analysis charts (Q1–Q10) |
| `images/powerbi_dashboard.jpg` | Power BI dashboard screenshot |
| `Customer-behaviour-segmentation.pbix` | Power BI workbook |
| `requirements.txt` | Python dependencies |

---

## Visual Analysis (Python + PostgreSQL)

### 1. Customer Spend & Discount Behavior

| Q1. Revenue by Gender | Q2. Discount Users vs Others |
| :---: | :---: |
| ![Q1 Revenue by Gender](charts/q1_revenue_by_gender.png) | ![Q2 Discount vs Avg Spend](charts/q2_discount_vs_avg.png) |
| Male shoppers generated USD 157,890 vs USD 75,191 from female shoppers. | 839 discount users spent above the overall average purchase amount. |

### 2. Product Ratings & Shipping Preferences

| Q3. Top 5 Products by Review Rating | Q4. Average Spend by Shipping Type |
| :---: | :---: |
| ![Q3 Top Rated Products](charts/q3_top_rated_products.png) | ![Q4 Shipping Type](charts/q4_shipping_type.png) |
| Gloves (`3.86`), Sandals (`3.84`), and Boots (`3.82`) lead customer ratings. | Express shipping averages USD 60.48 compared to USD 58.46 for Standard. |

### 3. Subscriptions & Discount Dependency

| Q5. Subscribers vs Non-Subscribers | Q6. Top 5 Products by Discount Rate |
| :---: | :---: |
| ![Q5 Subscription](charts/q5_subscription.png) | ![Q6 Discount Rate](charts/q6_discount_rate.png) |
| 1,053 subscribers (USD 62,645) vs 2,847 non-subscribers (USD 170,436). | Hats (`50.0%`), Sneakers (`49.7%`), and Coats (`49.1%`) rely most on discounts. |

### 4. Customer Segments & Category Top Sellers

| Q7. Customer Segments | Q8. Top 3 Products per Category |
| :---: | :---: |
| ![Q7 Customer Segments](charts/q7_segments.png) | ![Q8 Top Items per Category](charts/q8_top_items_per_category.png) |
| 3,116 Loyal (`>10` orders), 701 Returning (`2–10`), and 83 New (`1`) customers. | Jewelry (`171`) leads Accessories; Pants (`171`) leads Clothing. |

### 5. Repeat Buyers & Age Group Revenue

| Q9. Repeat Buyers by Subscription | Q10. Revenue by Age Group |
| :---: | :---: |
| ![Q9 Repeat Buyers](charts/q9_repeat_buyers.png) | ![Q10 Revenue by Age Group](charts/q10_revenue_by_age_group.png) |
| Among repeat buyers (`>5` purchases), 958 are subscribed vs 2,518 non-subscribed. | Young Adults lead revenue (USD 62,143), followed by Middle-aged (USD 59,197). |

---

## Data Cleaning & Feature Engineering

1. **Missing Value Imputation:** Filled 37 missing `Review Rating` entries with the median rating of each `Category`.
2. **Column Standardization:** Converted all column names to `snake_case` and renamed `purchase_amount_(usd)` to `purchase_amount`.
3. **Age Group Segmentation:** Bucketed `age` into 4 equal-frequency quartiles (`Young Adult`, `Adult`, `Middle-aged`, `Senior`).
4. **Purchase Frequency Mapping:** Converted `frequency_of_purchases` into numeric days (`purchase_frequency_days`: `Weekly` = `7`, `Fortnightly`/`Bi-Weekly` = `14`, `Monthly` = `30`, `Quarterly`/`Every 3 Months` = `90`, `Annually` = `365`) with zero unmapped values.
5. **Redundancy Removal:** Dropped `promo_code_used` after confirming it matched `discount_applied` across all 3,900 rows.

---

## How to Run Locally

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Set up PostgreSQL:** Create the `analytics_project` database (default connection string in the notebook and scripts is `postgresql+psycopg2://sanskrutiborade@localhost:5432/analytics_project`; override with `DATABASE_URL` in `make_charts.py` if needed).
3. **Run the notebook:** Execute [customer_shopping_behaviour_ananlysis.ipynb](customer_shopping_behaviour_ananlysis.ipynb) to clean the raw CSV, generate `customer_clean.csv`, and load the `shopping` table into PostgreSQL.
4. **Run SQL analysis & regenerate charts:**
   - Execute the queries in [analytitcs.sql](analytitcs.sql) against `analytics_project.shopping`.
   - Regenerate all charts into `charts/`:
     ```bash
     python make_charts.py
     ```
