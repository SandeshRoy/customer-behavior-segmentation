# 📊 Customer Behavior & Demographic Segmentation Dashboard

## 📌 Overview

This project focuses on **segmenting customers based on both behavioral and demographic features** using clustering techniques.
An interactive dashboard is built to analyze customer groups, understand purchase patterns, and generate actionable insights.

---

## 🚀 Key Features

* 🔍 **Customer Segmentation** using K-Means clustering
* 👥 **Demographic Analysis** (Age, Income)
* 🛍 **Behavior Analysis** (Spending Score)
* 📊 **Interactive Dashboard** with filters and KPIs
* 📈 **Segment Insights** for decision-making

---

## 📸 Dashboard Preview

(Add screenshots after running the app)

---

## 🧠 Business Insights

* Identifies different customer groups based on income and spending behavior
* Helps businesses target high-value customers
* Reveals spending patterns across age groups
* Supports data-driven marketing strategies

---

## 🛠️ Tech Stack

* **Python**
* **Pandas**
* **Scikit-learn**
* **Streamlit**

---

## 📂 Dataset

* Mall Customer Segmentation Dataset
* Features:

  * CustomerID
  * Gender
  * Age
  * Annual Income (k$)
  * Spending Score (1-100)

---

## ⚙️ Methodology

### 1. Data Processing

* Loaded dataset and selected relevant features
* Combined demographic and behavioral data

### 2. Clustering (K-Means)

* Applied K-Means algorithm to segment customers into clusters

### 3. Segment Labeling

* Assigned business-friendly labels such as:

  * High Spenders
  * High Income
  * Budget Customers

### 4. Visualization & Insights

* Built interactive dashboard using Streamlit
* Displayed KPIs, segment distribution, and cluster insights

---

## ▶️ How to Run the Project

### 1. Clone the repository

```bash id="clone_seg"
git clone https://github.com/SandeshRoy/customer-behavior-segmentation.git
cd customer-behavior-segmentation
```

### 2. Install dependencies

```bash id="install_seg"
pip install -r requirements.txt
```

### 3. Run the application

```bash id="run_seg"
python -m streamlit run app.py
```

---

## 💼 Project Highlights

* Combined behavioral and demographic features for segmentation
* Implemented unsupervised learning (K-Means clustering)
* Built an interactive analytics dashboard
* Generated actionable business insights from customer data

---

## 🔗 Future Improvements

* Optimize number of clusters using Elbow Method
* Improve segment labeling with advanced logic
* Enhance UI/UX design
* Deploy dashboard online

---

## 👨‍💻 Author

**Sandesh E J**
