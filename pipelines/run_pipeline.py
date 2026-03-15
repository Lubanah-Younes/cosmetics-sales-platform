# pipelines/run_pipeline.py
# Runs the complete ETL pipeline

import bronze_to_silver
import silver_to_gold

def main():
    print("=" * 50)
    print("🚀 POISON Cosmetics - Full Pipeline")
    print("=" * 50)
    
    bronze_to_silver.run()
    silver_to_gold.run()
    
    print("\n✅ Pipeline completed successfully")

if __name__ == "__main__":
    main()