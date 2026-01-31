import pandas as pd
import sqlite3

# Load files
orders = pd.read_csv("orders.csv")
users = pd.read_json("users.json")

# Load SQL
conn = sqlite3.connect(":memory:")
with open("restaurants.sql", "r") as f:
    conn.executescript(f.read())

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# LEFT JOIN
final_df = orders.merge(users, on="user_id", how="left")
final_df = final_df.merge(restaurants, on="restaurant_id", how="left")

# Save final CSV
final_df.to_csv("final_food_delivery_dataset.csv", index=False)

print("✅ final_food_delivery_dataset.csv created")
