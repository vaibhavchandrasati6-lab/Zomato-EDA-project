# 🍽 Zomato Restaurant Data Analysis (EDA)

A complete Exploratory Data Analysis (EDA) project on the Zomato dataset to uncover customer ordering behavior, restaurant performance, ratings distribution, and spending patterns.

This project demonstrates practical use of **Pandas, NumPy, Matplotlib, and Seaborn** for real-world business problem solving.

---

## 📌 Objective

The objective of this project is to analyze restaurant data and extract meaningful business insights that can help Zomato:

* Understand customer ordering trends
* Compare online vs offline performance
* Analyze ratings distribution
* Identify high-vote restaurant categories
* Study spending behavior of customers

---

## 📂 Project Structure

```
Zomato-EDA-Project/
│
├── Zomato data.csv
├── zomato_analysis.py
|___ images
├── requirements.txt
└── README.md
```

---

## 🛠 Technologies Used

* Python 3.x
* NumPy
* Pandas
* Matplotlib
* Seaborn


---

## 🧹 Data Cleaning Performed

* Removed invalid rating values ("NEW", "-")
* Converted ratings into float format
* Cleaned cost column by removing commas
* Handled missing values
* Converted relevant columns to proper data types

---

## 📊 Business Questions Answered

1️⃣ What type of restaurant do the majority of customers order from?

2️⃣ How many votes has each type of restaurant received?

3️⃣ What ratings do most restaurants receive?

4️⃣ What is the average spending of couples ordering online?

5️⃣ Which mode (online/offline) has received the maximum rating?

6️⃣ Which type of restaurant receives more offline orders?

---

## 📈 Analysis & Visualizations

* Countplot of restaurant types
* Votes analysis using groupby
* Ratings distribution (Histogram)
* Spending pattern analysis
* Online vs Offline rating comparison (Boxplot)
* Heatmap for restaurant type vs online orders

---

## 🔎 Key Insights

* Certain restaurant categories dominate customer orders.
* Online orders tend to receive competitive ratings.
* High-vote restaurants often belong to specific categories.
* Spending varies depending on restaurant type and ordering mode.

---

## ▶ How to Run This Project

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/Zomato-EDA-Project.git
```

### 2️⃣ Navigate to project folder

```
cd Zomato-EDA-Project
```

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Run the notebook

```
jupyter notebook zomato_analysis.ipynb
```

---

## 🚀 Future Improvements

* Build interactive dashboard (Streamlit / Power BI)
* Perform sentiment analysis on reviews
* Apply machine learning for rating prediction
* Deploy analysis as a web app

---

## 👨‍💻 Author

**Vaibhav Chandra Sati**
Aspiring Data Scientist | Python | Pandas | Visualization

---
