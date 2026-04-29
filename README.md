📊 Sales Intelligence Dashboard

An interactive data analytics dashboard built using Python and Streamlit to analyze sales performance, identify trends, and generate actionable insights.

🚀 Live Demo
🔗 https://sales-intelligence-dashboard-adre.streamlit.app/

📌 Project Overview

This project focuses on transforming raw sales data into meaningful insights through data cleaning, analysis, and interactive visualization.

The dashboard allows users to explore:

• Sales trends over time
• Region-wise performance
• Top-performing products
• Profit vs Sales relationships

📂 Project Structure

sales-intelligence-dashboard/  
│  
├── app.py  
├── requirements.txt  
├── README.md  
│  
├── data/  
│   ├── raw/  
│   │   └── superstore.csv  
│   └── processed/  
│       └── cleaned_sales_data.csv  
│  
├── src/  
│   └── clean_data.py  
│  
├── notebooks/  
│   └── data_cleaning.ipynb  
│  
├── reports/  
│   └── report.md  
│  
└── visuals/  
    └── dashboard.png  

🧹 Data Cleaning

The dataset was preprocessed using Python:

• Removed duplicates
• Handled missing values
• Converted date formats
• Created new features (Year, Month)
• Cleaned numeric columns

📊 Features

• 📈 Sales trend analysis
• 🌍 Region-wise sales insights
• 🏆 Top products identification
• 📉 Profit vs Sales visualization
• 🎛 Interactive filters (Region, Category, Year)

🛠️ Tech Stack

• Python
• Pandas
• Matplotlib
• Seaborn
• Streamlit

⚙️ How to Run Locally

Clone the repository
git clone https://github.com/yourusername/sales-intelligence-dashboard.git  
cd sales-intelligence-dashboard  
Create virtual environment
python3 -m venv venv  
source venv/bin/activate  
Install dependencies
pip install -r requirements.txt  
Run the app
streamlit run app.py  

📸 Dashboard Preview

(Add screenshot here)

![Dashboard](visuals/dashboard.png)  

📌 Key Insights

• West region generates the highest revenue
• Sales show consistent growth over time
• A few products dominate total sales
• Some high-sales products yield low profit

🔮 Future Improvements

• Add advanced filters (City, Customer Segment)
• Integrate real-time datasets
• Implement sales prediction models
• Enhance UI/UX design
