# Customer Segmentation Using Unsupervised Machine Learning

## Project Overview

This project focuses on segmenting customers based on their purchasing behavior using unsupervised machine learning techniques. The objective is to identify meaningful customer groups that can help businesses design targeted marketing strategies.

## Problem Statement

Retail businesses collect large volumes of customer transaction data but often fail to utilize it effectively. This project aims to analyze customer behavior and segment customers into meaningful groups using clustering algorithms.

## Dataset

* Dataset Name: Online Retail Dataset
* Source: UCI Machine Learning Repository
* Transactions: 805,549
* Customers: 5,878
* Products: 4,631
* Countries: 41

## Data Preprocessing

* Removed missing Customer IDs
* Removed negative quantities and prices
* Converted InvoiceDate to datetime
* Created Revenue feature (Quantity × Price)

## Feature Engineering

RFM Analysis:

* Recency – Days since last purchase
* Frequency – Number of transactions
* Monetary – Total spending

Additional Features:

* Average Order Value
* Total Quantity
* Unique Products
* Purchase Intensity

## Models Used

* K-Means Clustering
* Hierarchical Clustering
* DBSCAN
* Gaussian Mixture Model (GMM)

## Model Evaluation

Evaluation Metric: Silhouette Score

 Model         Score 
 KMeans        0.227 
 Hierarchical  0.177 
 DBSCAN        0.151 
 GMM           0.156 

Best Model: K-Means

## Results

* Optimal number of clusters: 4
* Identified customer segments:

  * High-value customers
  * Regular customers
  * Low-value customers
  * Inactive customers

## Business Insights

* High-value customers contribute most of the revenue
* Regular customers can be converted into premium customers
* Low-value customers require engagement strategies
* Inactive customers need reactivation campaigns

## Tools and Technologies

* Python
* Pandas, NumPy
* Matplotlib, Seaborn
* Scikit-learn
* Jupyter Notebook / VS Code

## Project Structure

customer-segmentation/
│
├── data/
├── notebooks/
├── src/
├── results/
├── reports/
├── README.md
└── main.py

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Run the project:
python main.py

## Outputs

* Cluster visualizations (PCA, Heatmap, Count Plot)
* Model comparison results
* Customer segmentation insights

## Conclusion

K-Means clustering successfully identified meaningful customer segments. These insights can help businesses improve marketing strategies, customer retention, and revenue generation.

## Future Work

* Incorporate demographic features
* Apply advanced clustering techniques
* Implement real-time segmentation
* Integrate with CRM systems

## Author

Prudvija Jangam
Internship Project – Customer Segmentation
