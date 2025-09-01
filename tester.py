import sqlite3
from config import db_path,table_name
import logger

def test_load():
    """Tests the csv loading and data cleaning process.
    verifies that rows havebeen successfully inserted into SQLite database.
    Raises:AssertionError:If no rows are found."""

    df = logger.load_csv_to_db()

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM { table_name}")
    n = cur.fetchone()[0]
    conn.close()
    assert n>0, "No rows loaded into database!"
    print("Test 1 passed:Rows loaded into database =", n)

    #Check  total price column cleaned and converted to float
    
    assert df["TotalPrice"].dtype == float, "TotalPrice is not float!"
    print("Test 2 Passed: TotalPrice cleaned to float.")

if __name__ == "__main__":
    test_load()

   
