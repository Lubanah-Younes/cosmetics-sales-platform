# pipelines/bronze_to_silver.py
# Cleans raw data from bronze layer and saves to silver

import pandas as pd
import os

def clean_sales(df):
    """Remove duplicates and filter valid transactions"""
    df = df.drop_duplicates(subset=['transaction_id'])
    df = df[df['total_amount'] > 0]
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    return df

def clean_customers(df):
    """Standardize customer data"""
    df = df.drop_duplicates(subset=['customer_id'])
    df['city'] = df['city'].str.strip().str.title()
    return df

def clean_products(df):
    """Ensure product data integrity"""
    df = df.drop_duplicates(subset=['product_id'])
    df = df[df['unit_price'] > 0]
    return df

def run():
    """Execute bronze to silver transformation"""
    print("🔄 Running Bronze → Silver")
    
    os.makedirs('data/silver', exist_ok=True)
    
    # Load
    products = pd.read_csv('data/bronze/products.csv')
    customers = pd.read_csv('data/bronze/customers.csv')
    sales = pd.read_csv('data/bronze/sales.csv')
    
    # Clean
    products = clean_products(products)
    customers = clean_customers(customers)
    sales = clean_sales(sales)
    
    # Save
    products.to_csv('data/silver/products_clean.csv', index=False)
    customers.to_csv('data/silver/customers_clean.csv', index=False)
    sales.to_csv('data/silver/sales_clean.csv', index=False)
    
    print("✅ Silver layer ready")

if __name__ == "__main__":
    run()