# NYC 311 Complaints Data Analysis ( + learning Copilot) 
**Project learning to also use Copilot • Data Cleaning Exploratory Data Analysis • Data Cleaning • Python • Pandas • Visualization**

This project analyzes real NYC 311 service request data (300,000+ rows) to uncover patterns in citizen complaints across New York City. It demonstrates skills in **data cleaning**, **feature engineering**, **groupby analysis**, **EDA**, and **data visualization** — all essential for Data Analyst and Data Scientist roles.

---

## 🚀 Key Skills Demonstrated

- **Python for Data Analysis**  
- **Pandas** (data wrangling, aggregation, filtering, indexing)  
- **Matplotlib** (data visualization)  
- **Exploratory Data Analysis (EDA)**  
- **Feature Engineering** (date parsing, year extraction)  
- **Data Cleaning & Preprocessing**  
- **Insights communication**  
- **Reproducible scripting** (`analysis.py`, `visualize.py`)  
- **Git/GitHub workflow**  
- **Working with real-world messy data**

These terms match **recruiter + ATS (Applicant Tracking System) keywords** for data roles.

---

## 📂 Project Structure

nyc311-pandas-analysis/
│
├── analysis.py # Main analysis & data cleaning script
├── visualize.py # Creates charts from analysis outputs
├── requirements.txt # Dependencies (Pandas, Matplotlib)
├── outputs/ # Generated CSVs + PNG visualization
│ ├── top_complaints_all_years.csv
│ ├── complaints_by_borough_all_years.csv
│ └── top_complaints_chart.png
└── data/ # Raw dataset (ignored in Git)

---

## 🧠 Objective

Analyze NYC 311 complaints to answer:

1. **What are the most common complaint types?**  
2. **Which boroughs generate the most complaints?**  
3. **What patterns emerge in quality-of-life complaints?**

This mimics real tasks performed in **data science**, **business intelligence**, and **operations analytics** roles.

---

## 📊 Insights & Findings

### **Top 10 Complaint Types**

From `top_complaints_all_years.csv` and `top_complaints_chart.png`:

- Blocked Driveway  
- Illegal Parking  
- Noise – Street/Sidewalk  
- Noise – Commercial  
- Derelict Vehicle  
- Noise – Vehicle  
- Animal Abuse  
- Traffic  
- Homeless Encampment  
- Noise – Park  

These categories dominate quality-of-life issues in NYC.

---

### Complaints by Borough

| Borough        | Complaints |
|----------------|------------|
| Brooklyn       | 98,307     |
| Queens         | 80,641     |
| Manhattan      | 66,131     |
| Bronx          | 40,702     |
| Staten Island  | 12,343     |

Brooklyn and Queens account for the highest volume of complaints.

---

## 🔧 Methods & Techniques Used

### **Data Cleaning**
- Handled missing data  
- Selected relevant columns  
- Parsed and standardized date fields  
- Created new features (e.g., `year`)  

### **EDA (Exploratory Data Analysis)**
- Frequency counts  
- Groupby aggregations  
- Ranking complaint types  
- Borough-level analysis  

### **Visualization**
- Created a bar chart of top complaint types  
- Demonstrated ability to turn analysis → visuals → insights  

---

## 📈 Example Visualization

Saved in: `outputs/top_complaints_chart.png`
<img width="544" height="337" alt="Screenshot 2025-12-05 at 8 19 42 PM" src="https://github.com/user-attachments/assets/f021f515-c37b-4331-9435-53cd856c3a02" />

This chart ranks the top 10 complaint categories in NYC.

---

## 🧪 How to Run the Project

Install dependencies:
bash
pip install -r requirements.txt

-------------------------------------------
🎯 What This Project Shows:

This project demonstrates:
Ability to work with real-world messy data
Strong Pandas data manipulation skills
Competence in exploratory data analysis
Skill in generating visual insights
Understanding of the end-to-end data workflow
Clear documentation and reproducible analysis
Use of Python, Pandas, Matplotlib, and GitHub

🔮 Future Enhancements:

Planned improvements:
Time-series analysis
Geospatial mapping (lat/long)
Interactive dashboards (Streamlit)
More advanced EDA and segmentation
Predictive modeling of complaint categories

👤 Author
Mohamed Abdirahman
Data Analyst • Data Science Enthusiast
Skilled in Python, Pandas, SQL, Visualization, and Data Modeling
