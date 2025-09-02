import sqlite3
import pandas as pd
import logging
from config import db_path, csv_path, table_name,log_file

#Formating log message 
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="[%(asctime)s][%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"   
)

logger = logging.getLogger(__name__)

def clean_data(df):
    """Clean decimal and booleans for SQLite. """
    #Converting decimal columns from string with commas to float
    decimal_columns = ['UnitPrice', 'TotalPrice','DiscountAmount']
    for col in decimal_columns:
        df[col]= df[col].astype(str).str.replace(',','.').astype(float)

    #Convert booleans  columns TRUE/FALSE to integers 1/0 
    bool_columns = ['OnlineOrderFlag', 'PromotionApplied','ReturnFlag']
    for col in bool_columns:
        if col in df.columns:
            df[col] = (df[col].astype(str).str.lower().map({'TRUE':1, 'FALSE':0}).fillna(0).astype(int)) 
    
    return df

def load_csv_to_db():
    """Loads csv file into a dataframe, clean the data
    and writes it to a SQLite database."""
    try:
        df = pd.read_csv(csv_path, sep=None, engine ='python')
        #clean before saving
        df = clean_data(df)
        conn = sqlite3.connect(db_path)
        df.to_sql(table_name,conn, if_exists="replace",index =False)
        conn.close()

        logger.info("csv loaded into database successfully")
        return df
    except Exception as e:
        logger.error("Error while loading csv", exc_info =True)


def analyze_data(df):
    """Performs basic analysis on the sales data: 
    Calculates total sales value and total quantity sold"""
    try:
        total_sales = df["TotalPrice"].sum()
        print("Total Sales:", total_sales)
        logger.info("Total Sales =%s", total_sales)

        total_qty = df["Quantity"].sum()
        print("Total Quantity sold:", total_qty)
        logger.info("Total Quantity Sold = %s", total_qty)

    except Exception as e:
        logger.error("Error during analysis", exc_info = True)


if __name__ == "__main__":
    df = load_csv_to_db()
    if df is not None:
        print("CSV loaded successfully, rows:", len(df))
        logger.info("CSV loaded successfully, rows=%s", len(df))
        analyze_data(df)


