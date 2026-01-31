# Food Delivery Data Analysis 🍽️📊

This project analyzes a food delivery dataset by integrating data from multiple sources and extracting meaningful business insights. The analysis was performed as part of a hackathon task.

## 📂 Dataset Description

The dataset consists of three different file formats:

- **orders.csv** – Order and transaction details  
- **users.json** – User information (city, membership type)  
- **restaurants.sql** – Restaurant details (cuisine, rating)

These datasets were merged using **LEFT JOINs** to create a final consolidated dataset.

## 🔗 Data Integration Logic

- `orders.user_id = users.user_id`
- `orders.restaurant_id = restaurants.restaurant_id`
- Join type used: **LEFT JOIN**

Final output file:final_food_delivery_dataset.csv
---
## 📊 Analysis Performed

The following insights were derived from the final dataset:

- City-wise revenue analysis
- Gold vs Regular membership spending behavior
- Cuisine-wise average order value
- High-value customer identification
- Restaurant rating vs revenue analysis

---
## 🧠 Key Insights

- **Bangalore** generated the highest revenue from Gold members  
- **Italian cuisine** has the highest average order value  
- Restaurants with ratings **4.1 – 4.5** generated the highest total revenue  
- A strong number of users spent more than ₹1000 in total  

---
## 🛠️ Tools & Technologies

- Python
- Pandas
- SQLite
- Google Colab / Jupyter Notebook

---

## 📁 Files in this Repository

- `food_delivery_analysis.ipynb` – Main analysis notebook  
- `final_food_delivery_dataset.csv` – Merged dataset  
- `README.md` – Project documentation  
- `requirements.txt` – Required Python libraries  

---
## ✅ Conclusion

This project demonstrates practical data integration, analysis, and insight generation using real-world datasets.