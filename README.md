## Automated Data Processing Pipeline

## Overview:

This project automates the process of loading a CSV file(Christmas_Sales_and_Trends_1.csv),cleaning and transforming the data and then loading it into a SQLite database called (sales.db).

## Files

- Christmas_Sales_and_Trends_1.csv - The CSV file with sales data.
- config.py - Contains configuration settings , i.e. path to csv, path to db, log file and table name.
- logger.py - Main script that loads CSV file, processes the data, and loads it into database. cleans and preprocess the data(eg, handling missing values, type conversion).Validates key columns(e.g, TotalPrice, OnlineOrderFlag)
- sales.db - SQLite database where the cleaned data is stored.
- tester.py - A test script to check if the database loading works correctly.
- test_app.py - pytest, test to check if data cleaning works properly.(eg., type conversion, null handling, value validation).
Run test_app.py using: terminal : pytest test_app.py
- requirements.txt - Python package dependencies. (pip install -r requirements.txt)
- app.log - Log file where the processes and errors are logged.
- Screenshot(Task Scheduler Setup) _ Screenshot shows the Task Scheduler setup used to automate the execution of the logger.py script. Although the task Scheduler was configures to run the script on every Sunday, but for the purpose of project submission , the script was executed manually. Upon execution, the output was successfully logged in the 
app.log, confirming the automation logic works as intended.

# Outcome

The pipeline successfully loads and process the sales data, stores it in a structured SQLite database, and pass all automated tests written with pytest. Logs provide transparency and traceability, making the system reliable and maintainable. 