# ==========================================
# Customer Segmentation Main Script
# ==========================================

import pandas as pd

def main():
    print("Customer Segmentation Project Started")

    # Load processed data
    try:
        df = pd.read_csv("data/processed/customer_features_scaled.csv", index_col=0)
        print("Data loaded successfully")
    except Exception as e:
        print("Error loading data:", e)
        return

    # Basic info
    print("Dataset Shape:", df.shape)
    print("Columns:", df.columns.tolist())

    print("Clustering already performed in notebooks")
    print("Results saved in results/ folder")

    print("Project execution completed successfully")

if __name__ == "__main__":
    main()