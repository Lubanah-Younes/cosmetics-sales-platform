# src/data_generator.py
# POISON Cosmetics - Sales Data Generator
# Simulates 5 years of transaction data (2020-2024)
# All dates are before 2024-09-08 - NO 2025 DATES

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

print("🚀 POISON Cosmetics Data Generator")
print("📊 Generating 5-year sales simulation (2020-2024)")

# ============================================
# 1. PRODUCT CATALOG
# ============================================
print("\n📦 Loading product catalog...")

PRODUCT_CATALOG = {
    'Hair Care': [
        'Strengthening Shampoo', 'Repair Conditioner', 'Intensive Hair Mask',
        'Argan Oil Serum', 'Keratin Treatment', 'Damage Repair Oil',
        'Scalp Therapy', 'Leave-in Cream', 'Hair Spray'
    ],
    'Lipstick': [
        'Matte Red - Scarlet', 'Matte Red - Crimson', 'Matte Red - Burgundy',
        'Satin Rose', 'Satin Nude', 'Satin Pink',
        'Glossy Red', 'Glossy Berry', 'Glossy Coral'
    ],
    'Face Makeup': [
        'Liquid Foundation - Light', 'Liquid Foundation - Medium', 'Liquid Foundation - Dark',
        'BB Cream - Light', 'BB Cream - Medium', 'BB Cream - Dark',
        'Concealer - Light', 'Concealer - Medium', 'Concealer - Dark',
        'Setting Powder', 'Primer - Matte', 'Primer - Glow'
    ],
    'Scrubs': [
        'Sugar Body Scrub - Vanilla', 'Sugar Body Scrub - Coconut',
        'Coffee Body Scrub - Mint', 'Salt Body Scrub - Sea Breeze',
        'Face Scrub - Gentle', 'Face Scrub - Exfoliating',
        'Lip Scrub - Sugar', 'Lip Scrub - Berry'
    ]
}

products = []
sku = 1

for category, items in PRODUCT_CATALOG.items():
    for item in items:
        # Standard POISON pricing ($5-$9)
        retail_price = round(random.uniform(5.0, 9.0), 2)
        wholesale_cost = round(retail_price * random.uniform(0.4, 0.6), 2)
        
        products.append({
            'product_id': f'P{str(sku).zfill(4)}',
            'product_name': item,
            'category': category,
            'unit_price': retail_price,
            'unit_cost': wholesale_cost,
            'profit_margin': round(retail_price - wholesale_cost, 2)
        })
        sku += 1

products_df = pd.DataFrame(products)
print(f"✅ Loaded {len(products_df)} products")

# ============================================
# 2. CUSTOMER DATABASE - ALL DATES BEFORE 2024-09-08
# ============================================
print("\n👥 Building customer database (all dates before 2024-09-08)...")

CITIES = ['Damascus', 'Lattakia', 'Tartous']
AGE_GROUPS = ['18-25', '26-35', '36-45', '46-60']

customers = []
# Generate 700 customers with account creation dates between 2020 and 2024-09-08
for i in range(1, 701):
    # Random date between 2020-01-01 and 2024-09-08
    year = random.choice([2020, 2021, 2022, 2023, 2024])
    if year == 2024:
        # For 2024, only up to September 8
        month = random.randint(1, 9)
        if month == 9:
            day = random.randint(1, 8)
        else:
            day = random.randint(1, 28)
    else:
        month = random.randint(1, 12)
        day = random.randint(1, 28)
    
    # Ensure valid date
    try:
        account_date = datetime(year, month, day)
    except:
        # Fallback to a safe date
        account_date = datetime(year, 1, 15)
    
    customers.append({
        'customer_id': f'C{str(i).zfill(5)}',
        'age_group': random.choice(AGE_GROUPS),
        'city': random.choice(CITIES),
        'account_created': account_date
    })

customers_df = pd.DataFrame(customers)
print(f"✅ Registered {len(customers_df)} customers")
print(f"   Earliest account: {customers_df['account_created'].min().date()}")
print(f"   Latest account: {customers_df['account_created'].max().date()}")

# ============================================
# 3. SALES TRANSACTIONS - BALANCED BY YEAR
# ============================================
print("\n💰 Generating 2,000 sales transactions...")

STORES = [
    {'name': 'aldalati', 'city': 'Damascus'},
    {'name': 'cosmo', 'city': 'Tartous'},
    {'name': 'SALSBAN', 'city': 'Lattakia'},
    {'name': 'online', 'city': 'Online'}
]

# Define operating periods
OPERATING_YEARS = {
    2020: (datetime(2020, 3, 4), datetime(2020, 12, 31)),
    2021: (datetime(2021, 1, 1), datetime(2021, 12, 31)),
    2022: (datetime(2022, 1, 1), datetime(2022, 12, 31)),
    2023: (datetime(2023, 1, 1), datetime(2023, 12, 31)),
    2024: (datetime(2024, 1, 1), datetime(2024, 9, 8))
}

transactions = []
transaction_id = 1

for year, (start, end) in OPERATING_YEARS.items():
    days_in_period = (end - start).days + 1
    # Target ~400 transactions per year (total 2000)
    yearly_volume = 400 + random.randint(-20, 20)
    
    print(f"   • {year}: generating {yearly_volume} transactions...")
    
    for _ in range(yearly_volume):
        # Random date within the year's operating period
        random_day = random.randint(0, days_in_period - 1)
        tx_date = start + timedelta(days=random_day)
        
        # Random selections
        product = products_df.sample(1).iloc[0]
        customer = customers_df.sample(1).iloc[0]
        store = random.choice(STORES)
        
        # Purchase details
        quantity = random.randint(1, 6)
        
        # 20% chance of discount
        if random.random() < 0.2:
            discount = random.choice([0.10, 0.15, 0.20, 0.25, 0.30])
        else:
            discount = 0.0
        
        final_price = product['unit_price'] * (1 - discount)
        total = final_price * quantity
        profit = (final_price - product['unit_cost']) * quantity
        
        transactions.append({
            'transaction_id': f'T{str(transaction_id).zfill(8)}',
            'date': tx_date,
            'product_id': product['product_id'],
            'product_name': product['product_name'],
            'category': product['category'],
            'customer_id': customer['customer_id'],
            'customer_city': customer['city'],
            'store_name': store['name'],
            'store_city': store['city'],
            'quantity': quantity,
            'unit_price': round(final_price, 2),
            'discount': discount,
            'total_amount': round(total, 2),
            'profit': round(profit, 2)
        })
        
        transaction_id += 1

transactions_df = pd.DataFrame(transactions)
transactions_df = transactions_df.sort_values('date').reset_index(drop=True)

print("\n📊 Transaction summary:")
print(f"   • Total records: {len(transactions_df):,}")
print(f"   • Period: {transactions_df['date'].min().date()} to {transactions_df['date'].max().date()}")
print(f"   • Total revenue: ${transactions_df['total_amount'].sum():,.2f}")

# Verify no 2025 dates
print("\n🔍 Verifying dates (checking for 2025)...")
years_in_data = transactions_df['date'].dt.year.unique()
print(f"   Years present: {sorted(years_in_data)}")
if 2025 in years_in_data:
    print("   ❌ ERROR: 2025 dates found!")
else:
    print("   ✅ PASS: No 2025 dates")

# ============================================
# 4. EXPORT
# ============================================
print("\n💾 Exporting datasets...")
os.makedirs('data/bronze', exist_ok=True)

products_df.to_csv('data/bronze/products.csv', index=False)
customers_df.to_csv('data/bronze/customers.csv', index=False)
transactions_df.to_csv('data/bronze/sales.csv', index=False)

print("""
╔══════════════════════════════════════════════════════════╗
║              POISON COSMETICS - DATA EXPORT              ║
╠══════════════════════════════════════════════════════════╣
║  ✅ All dates are before 2024-09-08                      ║
║  ✅ No 2025 or 2026 dates                                ║
╚══════════════════════════════════════════════════════════╝

Location: data/bronze/
   • products.csv  - {} products
   • customers.csv - {} customers
   • sales.csv     - {} transactions

Date distribution by year:
   2020: {} transactions
   2021: {} transactions
   2022: {} transactions
   2023: {} transactions
   2024: {} transactions

All files generated successfully.
""".format(
    len(products_df), len(customers_df), len(transactions_df),
    len(transactions_df[transactions_df['date'].dt.year == 2020]),
    len(transactions_df[transactions_df['date'].dt.year == 2021]),
    len(transactions_df[transactions_df['date'].dt.year == 2022]),
    len(transactions_df[transactions_df['date'].dt.year == 2023]),
    len(transactions_df[transactions_df['date'].dt.year == 2024])
))