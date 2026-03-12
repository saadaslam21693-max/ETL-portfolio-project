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

    # --------------------------------
    # Business Transformations
    # --------------------------------

    # Profit Margin
    df["Profit Margin"]= df["Profit"]/df["Sales"]

    # Shipping Delay
    df["Shipping Days"] = (df["Ship.Date"] - df["Order.Date"]).dt.days

    # Profit Per Unit
    df["Profit Per Unit"] = df["Profit"] / df["Quantity"]

    # Net Revenue
    df["Net Sales"] = df["Sales"] - df["Discount"]

    log.info("Business transformations completed")

    # ---------------------------
    # Save cleaned dataset
    # ---------------------------
    df.to_csv("../data/processed/superstore_cleaned.csv", index=False)
    log.info("Cleaned dataset saved")

except Exception as e:
    log.error(f"Pipeline failed: {str(e)}")