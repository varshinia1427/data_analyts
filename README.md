HR Employee Attrition Prediction

Project Overview
This project focuses on predicting employee attrition using Machine Learning and Python.

The main objective is to analyze employee information and develop a Logistic Regression model to identify possible employee attrition.

Dataset Information
- Dataset: IBM HR Employee Attrition Dataset
- Records: 1,470
- Features: 35
- Target Variable: Attrition
- Missing Values: 0

Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

Machine Learning Algorithm
Logistic Regression was used to predict whether an employee is likely to leave the organization.

Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 75.17% |
| Precision | 34.88% |
| Recall | 63.83% |
| F1 Score | 45.11% |
| ROC-AUC | 80.32% |

Project Features
- Data preprocessing
- Numerical and categorical feature handling
- Training and testing data splitting
- Logistic Regression model development
- Model evaluation
- Confusion matrix visualization
- ROC curve visualization
- Model saving using Joblib
Project Structure

HR-Employee-Attrition-Prediction/
│
├── cleaned_hr_data.csv
├── hr_attrition_prediction.py
├── week4_outputs/
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   ├── model_metrics.txt
│   └── hr_attrition_model.pkl
│
└── README.md

Key Learning Outcomes
- Understanding HR analytics.
- Learning predictive analytics.
- Building a machine learning model.
- Evaluating classification performance.
- Understanding precision, recall, F1-score and ROC-AUC.

Conclusion
This project demonstrates how machine learning can be applied to HR analytics to study employee attrition patterns.

The model achieved 75.17% accuracy and 80.32% ROC-AUC.


