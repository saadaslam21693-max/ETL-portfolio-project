import pandas as pd
import logging as log
log.basicConfig(
    filename="../logs/cleaning_pipeline.log",
    level=log.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

log.info("Cleaning pipeline started")

# Load dataset
df = pd.read_csv("../data/raw/superstore.csv")
try:
    # ---------------------------
    # Extract
    # ---------------------------

    df= pd.read_csv("../data/raw/superstore.csv")
    log.info(f"Rows loaded: {len(df)}")

    # ---------------------------
    # Drop useless column
    # ---------------------------
    df=df.drop(columns=["记录数"])
    log.info("Dropped column: 记录数")

    # ---------------------------
    # Convert date columns
    # ---------------------------
    df["Order.Date"] = pd.to_datetime(df["Order.Date"])
    df["Ship.Date"] = pd.to_datetime(df["Ship.Date"])
    log.info("Converted date column to datetime")

    # ---------------------------
    # Save cleaned dataset
    # ---------------------------
    df.to_csv("../data/processed/sales_cleaned.csv", index=False)
    log.info("Cleaned dataset saved")

except Exception as e:
    log.error(f"Pipeline failed: {str(e)}")