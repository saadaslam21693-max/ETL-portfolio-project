import pandas as pd
import logging as log
log.basicConfig(
    filename="../logs/cleaning_pipeline.log",
    level=log.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

log.info("Cleaning pipeline started")

# --------------------------------
# Extract
# --------------------------------
def extract_data():
    log.info("Extract step started")
    df = pd.read_csv("../datasets/superstore.csv")
    log.info(f"Rows loaded: {len(df)}")
    return df
# --------------------------------
# Clean
# --------------------------------
def clean_data(df):
    log.info("Cleaning step started")
    df = df.drop(columns=["记录数"])
    df["Order.Date"] = pd.to_datetime(df["Order.Date"])
    df["Ship.Date"] = pd.to_datetime(df["Ship.Date"])
    log.info("Cleaning completed")
    return df

# --------------------------------
# Transform
# --------------------------------
def transform_data(df):
    log.info("Transformation step started")
    df["Profit Margin"] = df["Profit"] / df["Sales"]
    df["Shipping Days"] = (
        df["Ship.Date"] - df["Order.Date"]
    ).dt.days
    df["Profit Per Unit"] = df["Profit"] / df["Quantity"]
    df["Net Sales"] = df["Sales"] - df["Discount"]
    log.info("Transformation completed")
    return df
# --------------------------------
# Validate
# --------------------------------
def validate_data(df):
    log.info("Validation step started")
    if (df["Sales"] < 0).any():
        raise ValueError("Negative sales detected")
    if (df["Quantity"] <= 0).any():
        raise ValueError("Invalid quantity detected")
    if (df["Ship.Date"] < df["Order.Date"]).any():
        raise ValueError("Invalid shipping date detected")
    log.info("Validation completed")
# --------------------------------
# Load
# --------------------------------
def load_data(df):

    log.info("Load step started")

    df.to_csv("../outputs/sales_final.csv", index=False)

    log.info("Final dataset exported")


# --------------------------------
# Pipeline Runner
# --------------------------------
def main():

    try:
        df = extract_data()
        df = clean_data(df)
        validate_data(df)
        df = transform_data(df)
        load_data(df)
        log.info("ETL pipeline completed successfully")

    except Exception as e:

        log.error(f"Pipeline failed: {str(e)}")


# --------------------------------
# Run pipeline
# --------------------------------
if __name__ == "__main__":
    main()