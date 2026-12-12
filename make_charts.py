"""Make charts for the portfolio queries and save them as PNG files.

Run:  python make_charts.py
Output: charts/ folder next to this file.
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import pandas as pd
import seaborn as sns
from sqlalchemy import create_engine

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://sanskrutiborade@localhost:5432/analytics_project",
)
OUT = "charts"
os.makedirs(OUT, exist_ok=True)

engine = create_engine(DB_URL)
sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.bbox"] = "tight"

TITLE = dict(fontsize=14, fontweight="bold")
NOTE = dict(fontsize=9, color="#555555")


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path)
    plt.close(fig)
    print("saved", path)


# Q1 - revenue by gender
df = pd.read_sql("SELECT gender, SUM(purchase_amount) AS revenue FROM shopping GROUP BY gender", engine)
fig, ax = plt.subplots(figsize=(5, 4))
sns.barplot(data=df, x="gender", y="revenue", hue="gender", legend=False, ax=ax)
for i, r in df.iterrows():
    ax.text(i, r["revenue"], f"${r['revenue']:,.0f}", ha="center", va="bottom", fontsize=10)
ax.set_title("Q1. Revenue by gender", **TITLE)
ax.set_xlabel("")
ax.set_ylabel("Revenue (USD)")
save(fig, "q1_revenue_by_gender.png")

# Q2 - discount users above average vs the rest
df = pd.read_sql("""
    SELECT CASE WHEN discount_applied = 'Yes' THEN 'Used discount' ELSE 'No discount' END AS grp,
           COUNT(*) AS customers,
           ROUND(AVG(purchase_amount), 2) AS avg_spend
    FROM shopping
    GROUP BY 1
""", engine)
fig, ax = plt.subplots(figsize=(5.5, 4))
sns.barplot(data=df, x="grp", y="avg_spend", hue="grp", legend=False, ax=ax)
for i, r in df.iterrows():
    ax.text(i, r["avg_spend"], f"${r['avg_spend']:.2f}", ha="center", va="bottom", fontsize=10)
ax.set_title("Q2. Average spend: discount users vs others", **TITLE)
ax.set_xlabel("")
ax.set_ylabel("Average purchase (USD)")
save(fig, "q2_discount_vs_avg.png")

# Q3 - top 5 products by review rating
df = pd.read_sql("""
    SELECT item_purchased, ROUND(AVG(review_rating::numeric), 2) AS avg_rating
    FROM shopping
    GROUP BY item_purchased
    ORDER BY AVG(review_rating) DESC
    LIMIT 5
""", engine)
fig, ax = plt.subplots(figsize=(6, 3.8))
sns.barplot(data=df, y="item_purchased", x="avg_rating", color="#4C72B0", ax=ax)
ax.set_xlim(3.5, 4.0)
ax.set_title("Q3. Top 5 products by average review rating", **TITLE)
ax.set_ylabel("")
ax.set_xlabel("Average rating (out of 5)")
save(fig, "q3_top_rated_products.png")

# Q4 - shipping type average spend
df = pd.read_sql("""
    SELECT shipping_type, ROUND(AVG(purchase_amount), 2) AS avg_spend
    FROM shopping
    WHERE shipping_type IN ('Standard', 'Express')
    GROUP BY shipping_type
""", engine)
fig, ax = plt.subplots(figsize=(5, 4))
sns.barplot(data=df, x="shipping_type", y="avg_spend", hue="shipping_type", legend=False, ax=ax)
for i, r in df.iterrows():
    ax.text(i, r["avg_spend"], f"${r['avg_spend']:.2f}", ha="center", va="bottom", fontsize=10)
ax.set_ylim(0, 70)
ax.set_title("Q4. Average purchase by shipping type", **TITLE)
ax.set_xlabel("")
ax.set_ylabel("Average purchase (USD)")
save(fig, "q4_shipping_type.png")

# Q5 - subscribers vs non-subscribers
df = pd.read_sql("""
    SELECT subscription_status, COUNT(*) AS customers,
           ROUND(AVG(purchase_amount), 2) AS avg_spend,
           SUM(purchase_amount) AS revenue
    FROM shopping
    GROUP BY subscription_status
""", engine)
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
sns.barplot(data=df, x="subscription_status", y="avg_spend", hue="subscription_status",
            legend=False, ax=axes[0])
for i, r in df.iterrows():
    axes[0].text(i, r["avg_spend"], f"${r['avg_spend']:.2f}", ha="center", va="bottom", fontsize=10)
axes[0].set_title("Average spend")
axes[0].set_xlabel("Subscribed")
axes[0].set_ylabel("USD")

sns.barplot(data=df, x="subscription_status", y="revenue", hue="subscription_status",
            legend=False, ax=axes[1])
for i, r in df.iterrows():
    axes[1].text(i, r["revenue"], f"${r['revenue']:,.0f}", ha="center", va="bottom", fontsize=10)
axes[1].set_title("Total revenue")
axes[1].set_xlabel("Subscribed")
axes[1].set_ylabel("USD")
axes[1].yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter("{x:,.0f}"))
fig.suptitle("Q5. Subscribers vs non-subscribers", **TITLE)
save(fig, "q5_subscription.png")

# Q6 - products with the highest discount rate
df = pd.read_sql("""
    SELECT item_purchased,
           ROUND(100.0 * SUM(CASE WHEN discount_applied = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS discount_rate
    FROM shopping
    GROUP BY item_purchased
    ORDER BY discount_rate DESC
    LIMIT 5
""", engine)
fig, ax = plt.subplots(figsize=(6, 3.8))
sns.barplot(data=df, y="item_purchased", x="discount_rate", color="#DD8452", ax=ax)
ax.set_title("Q6. Top 5 products by discount rate", **TITLE)
ax.set_ylabel("")
ax.set_xlabel("Share of orders with a discount (%)")
save(fig, "q6_discount_rate.png")

# Q7 - customer segments
df = pd.read_sql("""
    SELECT CASE
               WHEN previous_purchases = 1 THEN 'New'
               WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
               ELSE 'Loyal'
           END AS segment,
           COUNT(*) AS customers
    FROM shopping
    GROUP BY 1
    ORDER BY customers DESC
""", engine)
fig, ax = plt.subplots(figsize=(5.5, 4))
sns.barplot(data=df, x="segment", y="customers", hue="segment", legend=False, ax=ax)
for i, r in df.iterrows():
    ax.text(i, r["customers"], f"{r['customers']:,}", ha="center", va="bottom", fontsize=10)
ax.set_title("Q7. Customer segments by previous purchases", **TITLE)
ax.set_xlabel("")
ax.set_ylabel("Customers")
save(fig, "q7_segments.png")

# Q8 - top 3 items inside each category
df = pd.read_sql("""
    WITH item_counts AS (
        SELECT category, item_purchased, COUNT(*) AS total_orders,
               ROW_NUMBER() OVER (PARTITION BY category ORDER BY COUNT(*) DESC) AS item_rank
        FROM shopping
        GROUP BY category, item_purchased
    )
    SELECT * FROM item_counts WHERE item_rank <= 3 ORDER BY category, item_rank
""", engine)
fig, ax = plt.subplots(figsize=(8, 4.2))
sns.barplot(data=df, y="item_purchased", x="total_orders", hue="category", dodge=False, ax=ax)
ax.set_title("Q8. Top 3 products in each category", **TITLE)
ax.set_ylabel("")
ax.set_xlabel("Orders")
ax.legend(title="", loc="lower right")
save(fig, "q8_top_items_per_category.png")

# Q9 - repeat buyers by subscription status
df = pd.read_sql("""
    SELECT subscription_status, COUNT(*) AS repeat_buyers,
           ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct
    FROM shopping
    WHERE previous_purchases > 5
    GROUP BY subscription_status
""", engine)
fig, ax = plt.subplots(figsize=(5.5, 4))
sns.barplot(data=df, x="subscription_status", y="repeat_buyers", hue="subscription_status",
            legend=False, ax=ax)
for i, r in df.iterrows():
    ax.text(i, r["repeat_buyers"], f"{r['repeat_buyers']:,} ({r['pct']}%)",
            ha="center", va="bottom", fontsize=10)
ax.set_title("Q9. Repeat buyers (more than 5 previous purchases)", **TITLE)
ax.set_xlabel("Subscribed")
ax.set_ylabel("Customers")
save(fig, "q9_repeat_buyers.png")

# Q10 - revenue by age group
df = pd.read_sql("""
    SELECT age_group, SUM(purchase_amount) AS revenue
    FROM shopping
    GROUP BY age_group
    ORDER BY revenue DESC
""", engine)
fig, ax = plt.subplots(figsize=(6, 4))
sns.barplot(data=df, x="age_group", y="revenue", hue="age_group", legend=False, ax=ax)
for i, r in df.iterrows():
    ax.text(i, r["revenue"], f"${r['revenue']:,.0f}", ha="center", va="bottom", fontsize=9)
ax.set_title("Q10. Revenue by age group", **TITLE)
ax.set_xlabel("")
ax.set_ylabel("Revenue (USD)")
save(fig, "q10_revenue_by_age_group.png")

print("done")
