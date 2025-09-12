 Data Science Internship Projects – Oasis Infobyte (Shashank G)
This repository contains three end-to-end Data Science projects completed as part of the AICTE-approved Oasis Infobyte Virtual Internship Program. Each project demonstrates skills in data preprocessing, model building, evaluation, and visualization using Python and popular ML libraries.

 Projects Overview
Task	Project Name	Description
1️⃣	Email Spam Detection	Binary classification of SMS messages into spam or ham using Logistic Regression
2️⃣	Car Price Prediction	Regression model to estimate used car selling prices based on features like age, fuel, and kms driven
3️⃣	Unemployment Analysis	Visual analytics project exploring unemployment rates across Indian states using heatmaps and time trends
✅ Folder Structure
.
├── Task-1-Email-Spam-Detection/
│   ├── dataset/
│   ├── results/
│   ├── spam_classifier.py
│   ├── README.md
│   └── requirements.txt
│
├── Task-2-Unemployment-Analysis/
│   ├── dataset/
│   ├── results/
│   ├── unemployment_analysis.py
│   ├── README.md
│   └── requirements.txt
│
├── Task-3-Car-Price-Prediction/
│   ├── dataset/
│   ├── results/
│   ├── car_price_predictor.py
│   ├── README.md
│   └── requirements.txt


---

 Installation
To install all dependencies for all projects at once, run:

pip install -r requirements.txt
Or, run inside any individual task folder:
pip install -r Task-1-Email-Spam-Detection/requirements.txt

---
 1. Email Spam Detection

Goal: Classify messages as spam or ham using Logistic Regression
Dataset: SMS Spam Collection Dataset
Tech Stack: scikit-learn, pandas, matplotlib, seaborn
Highlight: Applied threshold tuning to improve spam detection recall

 Final Results
Metric	Value
Accuracy	97.85%
Spam Recall	91.33%
Spam F1-Score	91.95%

---
 2. Unemployment Analysis

Goal: Visualize and analyze unemployment trends across Indian states
Dataset: Unemployment in India (CMIE)
Tech Stack: pandas, matplotlib, seaborn
Highlight: State-wise heatmap, urban vs rural boxplot, top 10 states ranked by unemployment

📈 Visualizations Saved
Plot	Filename
National Unemployment Trend (Line)	results/national_unemployment_trend.png
State-wise Heatmap	results/statewise_heatmap.png
Latest State-wise Barplot	results/statewise_barplot_latest.png
Urban vs Rural Comparison	results/urban_vs_rural_boxplot.png
Labour Participation Trend	results/labour_participation_trend.png
Top 10 Highest Unemployment States	results/top10_unemployment_states.png

---
 3. Car Price Prediction

Goal: Predict selling price of used cars using regression
Dataset: Car Price Prediction - Used Cars
Tech Stack: scikit-learn, joblib, pandas, seaborn
Highlight: Achieved high accuracy using feature engineering (car age) and ensemble modeling

 Final Results
Metric	Value
R² Score	95.81%
RMSE	0.9824

 Author
 Shashank G
 Final-Year B.Tech CSE 
 GitHub:Shashank240924 
 LinkedIn:shashank-g-aa5369268

---

 Acknowledgements

Oasis Infobyte for providing a structured internship framework
Kaggle for open-access datasets
