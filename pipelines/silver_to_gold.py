# pipelines/silver_to_gold.py
# Creates aggregated datasets from cleaned data

import pandas as pd
import os
import numpy as np

def create_monthly_agg(sales):
    """Monthly sales summary"""
    sales['year_month'] = sales['date'].dt.to_period('M')
    monthly = sales.groupby('year_month').agg({
        'total_amount': ['sum', 'mean', 'count'],
        'profit': 'sum'
    }).round(2)
    monthly.columns = ['revenue', 'avg_transaction', 'transactions', 'profit']
    return monthly.reset_index()

def create_category_agg(sales):
    """Sales by product category"""
    cats = sales.groupby('category').agg({
        'total_amount': 'sum',
        'profit': 'sum',
        'quantity': 'sum'
    }).round(2).sort_values('total_amount', ascending=False)
    return cats.reset_index()

def create_store_agg(sales):
    """Store performance metrics"""
    stores = sales.groupby(['store_name', 'store_city']).agg({
        'total_amount': 'sum',
        'profit': 'sum',
        'transaction_id': 'count'
    }).round(2).sort_values('total_amount', ascending=False)
    stores.columns = ['revenue', 'profit', 'transactions']
    return stores.reset_index()

def run():
    """Execute silver to gold transformation"""
    print("🔄 Running Silver → Gold")
    
    os.makedirs('data/gold', exist_ok=True)
    
    # Load cleaned data
    sales = pd.read_csv('data/silver/sales_clean.csv', parse_dates=['date'])
    
    # Create aggregates
    monthly = create_monthly_agg(sales)
    categories = create_category_agg(sales)
    stores = create_store_agg(sales)
    
    # Save
    monthly.to_csv('data/gold/monthly_sales.csv', index=False)
    categories.to_csv('data/gold/category_sales.csv', index=False)
    stores.to_csv('data/gold/store_sales.csv', index=False)
    
    print("✅ Gold layer ready")

if __name__ == "__main__":
    run()