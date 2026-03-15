markdown
# POISON Cosmetics Sales Analysis 💄

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Last Updated](https://img.shields.io/badge/Last%20Updated-March%202026-brightgreen)

## 📌 Project Overview
This project simulates **4 years of sales data (2020-2024)** for POISON Cosmetics, a company specializing in hair care, makeup, and skincare products. It demonstrates a complete data science workflow including:

- Synthetic data generation
- Data cleaning and transformation (Bronze → Silver → Gold pipelines)
- Exploratory Data Analysis (Basic & Advanced)
- Interactive dashboards for key insights

> **Note**: All data is synthetic and created to protect confidentiality of actual business operations.

## 🏗️ Project Structure
📁 cosmetics-sales-platform/
├── 📁 data/
│ ├── 📁 bronze/ # Raw generated data
│ ├── 📁 silver/ # Cleaned data
│ └── 📁 gold/ # Aggregated datasets
├── 📁 notebooks/
│ ├── 01_eda_basic.ipynb # Foundational analysis
│ └── 02_eda_advanced.ipynb # Advanced insights
├── 📁 pipelines/
│ ├── bronze_to_silver.py # Data cleaning
│ ├── silver_to_gold.py # Feature engineering
│ └── run_pipeline.py # Full ETL orchestrator
├── 📁 src/
│ └── data_generator.py # Synthetic data generator
├── README.md
├── requirements.txt
└── LICENSE

text

## 📊 Key Features

### 1. Data Generation
- **38 products** across 4 categories (Hair Care, Lipstick, Face Makeup, Scrubs)
- **700 customers** with demographic information
- **~2000 transactions** covering 2020-2024
- Price range: $5–$9 per unit
- Stores: `aldalati` (Damascus), `cosmo` (Tartous), `SALSBAN` (Lattakia), `online`

### 2. Data Pipelines (ETL)
- **Bronze layer**: Raw CSV data
- **Silver layer**: Cleaned and standardized data
- **Gold layer**: Aggregated metrics and ML-ready features

### 3. Analysis Notebooks
#### Basic EDA (`01_eda_basic.ipynb`)
- Data inspection and summary statistics
- Sales by category and store
- Basic visualizations

#### Advanced EDA (`02_eda_advanced.ipynb`)
- Customer segmentation by age group
- Promotion impact analysis
- Store performance comparison
- Seasonal trend analysis (monthly/quarterly heatmaps)
- Profit margin analysis

## 📈 Interactive Dashboards

| Dashboard | Description | Link |
|-----------|-------------|------|
| **Sales by Category** | Bar chart race showing category performance over time | [View on Flourish](https://public.flourish.studio/visualisation/28068081/) |
| **Monthly Sales Trend** | Line chart of revenue from 2020–2024 | [View on Flourish](https://public.flourish.studio/visualisation/28068173/) |

## 🛠️ Technologies Used
- **Languages**: Python, SQL
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn, Flourish
- **Machine Learning**: Scikit-learn, XGBoost
- **Workflow**: Jupyter Notebooks, Git
- **Data Pipelines**: Custom ETL (Bronze/Silver/Gold)

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/cosmetics-sales-platform.git
cd cosmetics-sales-platform

# Install dependencies
pip install -r requirements.txt

# Generate synthetic data
python src/data_generator.py

# Run the full ETL pipeline
python pipelines/run_pipeline.py

# Launch Jupyter notebooks
jupyter notebook
📊 Key Insights
Metric	Value
Total Revenue	$47,423
Total Profit	$23,220
Profit Margin	48.9%
Avg Transaction	$23.74
Top Category	Face Makeup
Top Store	cosmo
Top Age Group	36-45
Promotion Impact	+16.4% sales
👩‍💻 About the ## Author

Lubanah Younes 081227

Data Scientist with 4+ years experience in the cosmetics industry, specializing in:

Sales analytics and business intelligence

Data pipeline engineering

Customer segmentation and behavior analysis

Bioinformatics and health data science

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/lubanah-younes)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/Lubanah-Younes)

📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

