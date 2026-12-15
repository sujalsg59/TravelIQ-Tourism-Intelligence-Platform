
# 🌍 TravelIQ – Tourism Intelligence Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-0F766E?style=for-the-badge)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

## 📌 Project Overview

TravelIQ is an end-to-end Tourism Intelligence Platform that combines Data Analytics, SQL, Machine Learning, Recommendation Systems and interactive business dashboards to analyze tourism behaviour and support data-driven decision-making.

The application transforms historical tourism data into actionable business insights, predicts tourist attraction ratings, classifies tourist visit modes and generates personalized attraction recommendations.

The project integrates the complete data analytics lifecycle, from raw data preprocessing to an interactive Streamlit application.

---

## 🚀 Live Application

Experience TravelIQ – Tourism Intelligence Platform directly in your browser.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://traveliq-tourism-intelligence.streamlit.app)

**Live Demo:** [Launch TravelIQ](https://traveliq-tourism-intelligence.streamlit.app)

The deployed application provides interactive tourism analytics,
attraction performance analysis, machine learning-based rating
prediction, visit mode classification, personalized recommendations,
and model performance evaluation.

No local installation is required to explore the live application.

---

## 🎯 Business Problem

Tourism organizations often face challenges in understanding customer preferences, identifying high-performing attractions, predicting customer satisfaction and providing personalized travel recommendations.

TravelIQ addresses these challenges through:

- Tourism demand and customer behaviour analysis.
- Attraction performance monitoring.
- Geographical customer segmentation.
- Tourist rating prediction.
- Visit mode classification.
- Personalized attraction recommendations.
- Interactive business intelligence dashboards.
- Machine learning performance evaluation.

---

## 📊 Dataset Overview

| Parameter | Value |
|---|---:|
| Total Tourism Visits | 52,930 |
| Unique Tourists | 33,530 |
| Tourist Attractions | 30 |
| Source Datasets | 9 |
| Analysis Period | 2013–2022 |
| Rating Scale | 1–5 |
| Visit Mode Categories | 5 |
| Application Pages | 7 |

### Source Datasets

- Transaction
- User
- Item
- City
- Country
- Region
- Continent
- Attraction Type
- Visit Mode

The source datasets were cleaned, standardized and integrated into a centralized tourism master dataset for analytical and machine learning applications.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Database and Analytics | SQL, MySQL |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn, XGBoost |
| Recommendation Systems | Collaborative, Content-Based, Popularity-Based and Hybrid Filtering |
| Application Development | Streamlit |
| User Interface | HTML, CSS |
| Model Serialization | Joblib |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Raw Tourism Datasets] --> B[Data Cleaning and Validation]
    B --> C[Data Integration]
    C --> D[Tourism Master Dataset]
    D --> E[SQL Business Analysis]
    D --> F[Exploratory Data Analysis]
    D --> G[Feature Engineering]
    G --> H[Rating Regression]
    G --> I[Visit Mode Classification]
    D --> J[Recommendation System]
    H --> K[Model Evaluation and Persistence]
    I --> K
    J --> K
    E --> L[TravelIQ Streamlit Application]
    F --> L
    K --> L
    L --> M[Business Insights and Decision Support]
```

---

## 🔄 End-to-End Project Workflow

1. Data collection and inspection.
2. Missing value and duplicate record analysis.
3. Data cleaning and standardization.
4. Integration of nine tourism datasets.
5. Exploratory Data Analysis.
6. SQL-based business analysis.
7. Feature engineering.
8. Regression model development.
9. Classification model development.
10. Recommendation system development.
11. Model evaluation and comparison.
12. Model serialization and integration.
13. Streamlit application development.
14. Functional testing and documentation.

---

## 🖥️ Application Dashboard Overview

TravelIQ contains seven interactive application pages.

### 1. Executive Overview

Provides a high-level overview of tourism performance.

Features:

- Total tourism visits.
- Unique tourist count.
- Attraction count.
- Customer satisfaction indicators.
- Historical tourism trends.
- Business performance summaries.

![Executive Overview](screenshots/executive_overview.png)

### 2. Tourism Analytics

Analyzes historical tourism demand and customer behaviour.

Features:

- Monthly and yearly tourism trends.
- Tourist geographical distribution.
- Visit mode analysis.
- Customer segmentation.
- Tourist behaviour analysis.

![Tourism Analytics](screenshots/tourism_analytics.png)

### 3. Attraction Performance

Evaluates attraction popularity and customer satisfaction.

Features:

- Most visited attractions.
- Average attraction ratings.
- Attraction category performance.
- Attraction performance comparisons.
- Customer satisfaction analysis.

![Attraction Performance](screenshots/attraction_performance.png)

### 4. Rating Prediction

Predicts estimated tourist attraction ratings using a trained XGBoost regression model.

Features:

- Interactive tourist and attraction selection.
- Visit period selection.
- Machine learning-based rating prediction.
- Prediction input summary.

![Rating Prediction](screenshots/rating_prediction.png)

### 5. Visit Mode Prediction

Predicts the likely tourist travel mode using multiclass classification.

Supported classes:

- Family
- Friends
- Couples
- Solo
- Business

Features:

- Interactive tourist profile inputs.
- Predicted visit mode.
- Individual class scores.
- Classification score visualization.

![Visit Mode Prediction](screenshots/visit_mode_prediction.png)

### 6. Personalized Attraction Recommendations

Generates ranked attraction recommendations for existing and new tourists.

Recommendation approaches:

- Popularity-Based Recommendation.
- Content-Based Filtering.
- Collaborative Filtering.
- Hybrid Recommendation.

Features:

- Existing and new tourist profiles.
- Tourist visit history.
- Cold-start recommendation handling.
- Configurable recommendation count.
- Attraction ranking and relevance scores.

![Recommendations](screenshots/recommendations.png)

### 7. Model Performance

Provides detailed machine learning evaluation and explainability.

Features:

- Regression model comparison.
- Actual versus predicted ratings.
- Residual error analysis.
- Feature importance analysis.
- Classification evaluation.
- Recommendation model comparison.

![Model Performance](screenshots/model_performance.png)

---

## 🤖 Machine Learning Implementation

### Rating Prediction – Regression

The regression model predicts tourist satisfaction ratings based on available tourist, visit and attraction characteristics.

Models evaluated:

- Dummy Regressor
- Ridge Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

### Cross-Validation Model Comparison

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| XGBoost | 0.7173 | 0.9143 | 0.1196 |
| Random Forest | 0.7202 | 0.9201 | 0.1084 |
| Decision Tree | 0.7238 | 0.9261 | 0.0967 |
| Ridge Regression | 0.7270 | 0.9270 | 0.0949 |
| Dummy Regressor | 0.7637 | 0.9745 | -0.0003 |

XGBoost was selected based on its cross-validation performance.

### Final Regression Test Results

| Metric | Result |
|---|---:|
| Selected Model | XGBoost |
| MAE | 0.7097 |
| MSE | 0.8090 |
| RMSE | 0.8994 |
| R² Score | 0.1114 |

The selected model reduced cross-validation RMSE by approximately 6.18% compared with the baseline Dummy Regressor.

The model has limited explanatory power, highlighting the need for additional customer preference and contextual features.

---

### Visit Mode Prediction – Classification

The classification model predicts one of five tourist visit modes.

| Metric | Result |
|---|---:|
| Selected Model | XGBoost |
| Test Accuracy | 36.00% |
| Macro F1 Score | 27.09% |
| Target Classes | 5 |

The model provides exploratory customer segmentation capabilities.

The displayed class scores are not calibrated probabilities, and predictions should not be treated as guaranteed tourist behaviour.

---

### Personalized Recommendation System

The recommendation system supports multiple recommendation approaches.

| Method | Purpose |
|---|---|
| Popularity-Based | Recommend historically popular and well-rated attractions |
| Content-Based | Recommend attractions based on relevant characteristics |
| Collaborative Filtering | Generate recommendations using historical tourist interactions |
| Hybrid | Combine multiple recommendation signals |

Collaborative Filtering was identified as the best-performing recommendation approach in the implemented offline evaluation.

The system also supports cold-start recommendations for new tourists without historical interaction data.

---

## 📈 Key Business Insights

- Sacred Monkey Forest Sanctuary recorded 13,198 visits, accounting for approximately 24.93% of total historical visits.
- Waterbom Bali recorded 6,429 visits and an average rating of 4.65 out of 5.
- Historical tourism demand is concentrated among a relatively small number of attractions.
- Attractions with lower average ratings present opportunities for customer experience improvement.
- Geographical tourist segmentation can support targeted marketing campaigns.
- Historical monthly tourism patterns can support operational and seasonal planning.
- Attraction identity contributes significantly to rating prediction.
- Personalized recommendations can support attraction discovery and customer engagement.
- Limited predictive performance highlights the importance of collecting additional customer preference information.

---

## 💡 Business Recommendations

- Promote highly rated but less-visited attractions.
- Investigate customer satisfaction issues at comparatively lower-rated attractions.
- Develop geographically targeted tourism marketing campaigns.
- Use historical tourism demand patterns for operational planning.
- Explore repeat visitor incentives and customer retention programmes.
- Integrate personalized recommendations into tourism applications.
- Collect additional customer preferences and contextual information.
- Periodically evaluate and improve machine learning models.

---

## 📁 Project Structure

```text
Tourism_Experience_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── documentation/
│   ├── TravelIQ_Business_Insights_Report.docx
│   ├── TravelIQ_Technical_Documentation.docx
│   └── TravelIQ_User_Guide.docx
│
├── models/
├── notebooks/
├── outputs/
├── screenshots/
├── sql/
├── src/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📚 Project Documentation

The project includes three detailed documentation files:

1. [Business Insights and Recommendations Report](documentation/TravelIQ_Business_Insights_Report.docx)
2. [Technical Documentation](documentation/TravelIQ_Technical_Documentation.docx)
3. [Application User Guide](documentation/TravelIQ_User_Guide.docx)

These documents explain the business findings, technical implementation, machine learning results and application usage.

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/sujalsg59/TravelIQ-Tourism-Intelligence-Platform.git
```

### Step 2: Open the Project Directory

```bash
cd TravelIQ-Tourism-Intelligence-Platform
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Verify Required Artifacts

Ensure that the required processed datasets, trained models and evaluation files are available in their expected directories.

### Step 7: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

### Step 8: Access the Application

Open the following URL in your browser:

http://localhost:8501

---

## ⚠️ Project Limitations

- The project uses historical tourism data from 2013 to 2022.
- The dataset contains a limited number of attractions.
- Regression and classification models have limited predictive performance.
- Detailed customer demographic and preference information is limited.
- Recommendation quality depends on historical interaction availability.
- Offline recommendation results do not guarantee real-world engagement.
- The application is an analytical prototype rather than a production tourism platform.

---

## 🚀 Future Enhancements

- Real-time tourism data integration.
- Advanced feature engineering.
- Improved classification performance.
- Advanced recommendation algorithms.
- Customer review sentiment analysis.
- Interactive geographical attraction maps.
- Automated model retraining.
- REST API integration.
- Scalable production deployment with automated CI/CD..
- User authentication and personalized profiles.

---

## 🎓 Skills Demonstrated

- Data Cleaning and Preprocessing
- Data Quality Validation
- Exploratory Data Analysis
- SQL Business Analysis
- Data Visualization
- Feature Engineering
- Regression Modelling
- Multiclass Classification
- Recommendation Systems
- Machine Learning Evaluation
- Model Explainability
- Streamlit Application Development
- Business Intelligence
- Technical Documentation
- Git and GitHub

---

## 👨‍💻 Author

**Sujal Gavali**

Computer Engineering Graduate | Data Analytics | Business Intelligence | Machine Learning

- GitHub: [sujalsg59](https://github.com/sujalsg59)

---

## 🙏 Acknowledgements

This project was developed for educational and portfolio purposes to demonstrate the practical application of data analytics, machine learning and recommendation systems in the tourism domain.

---

⭐ If you find this project useful, consider starring the repository.
