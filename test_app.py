import pytest
import sqlite3
from config import db_path,table_name
import logger

@pytest.fixture(scope="module")
def df():
    """ Fixture to load the csv data into a DataFrame once per test module.
    This avoids repeated loading and ensure consistent data across all tests."""
    return logger.load_csv_to_db()

def test_load_csv_to_db():
    
    #Test if rows are correctly loaded into database
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {table_name}")
    n = cur.fetchone()[0]
    conn.close()

    assert n>0, f"No rows loaded into database! Found: {n}"
   
 
    def test_clean_total_price():
        # Test if TotalPrice column is cleaned and converted to float
        assert df["TotalPrice"].dtype == float, " 'Totalprice' is not a  float! "
      

    def test_online_order_flag():
        #Test if OnlineOrderFlag column is correctly converted to 0/1

        assert set(df["OnlineOrderFlag"].unique()).issubset({0,1}), " OnlineOrderFlag not converted to 0/1!"
       
        
    
