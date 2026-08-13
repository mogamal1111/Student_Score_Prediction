# Student Score Prediction

## Overview
This project predicts students' exam scores based on study hours and other performance-related factors, using the **Student Performance Factors** dataset from Kaggle. It was built as part of a Machine Learning internship task covering regression and evaluation metrics.

## Dataset
- **Source:** [Student Performance Factors (Kaggle)](https://www.kaggle.com/)
- **Target variable:** `Exam_Score`
- **Features:** Study hours, attendance, parental involvement, access to resources, sleep hours, previous scores, motivation level, internet access, tutoring sessions, family income, teacher quality, school type, peer influence, physical activity, learning disabilities, parental education level, distance from home, gender.

## Project Workflow
1. **Data Exploration (EDA)**
   - Checked distributions, missing values, and duplicates
   - Visualized the relationship between `Hours_Studied` and `Exam_Score`
   - Explored correlations between numerical features
   - Analyzed categorical features against the target using count plots and box plots

2. **Data Cleaning**
   - Handled missing values
   - Removed duplicate rows

3. **Encoding**
   - **Ordinal encoding** (manual mapping) for ranked categories (e.g., Low/Medium/High)
   - **Binary encoding** for Yes/No and two-category columns
   - **One-Hot encoding** for nominal categories (e.g., `Peer_Influence`)

4. **Modeling**
   - **Simple Linear Regression** — using `Hours_Studied` only
   - **Polynomial Regression** (degree 2) — using `Hours_Studied` only
   - **Multiple Linear Regression** — using all available features, built with a `scikit-learn` Pipeline (Scaling + Model)

5. **Feature Experimentation (Bonus)**
   - Tested different feature combinations to evaluate their impact on model performance

6. **Evaluation**
   - Metrics used: MAE, MSE, RMSE, R²
   - Compared all three models side by side

7. **Interactive Prediction**
   - A notebook cell that takes user input for all features and predicts the exam score using the trained model

## Results

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Simple Linear Regression | 2.45 | 3.29 | 0.232 |
| Polynomial Regression (deg=2) | 2.44 | 3.29 | 0.233 |
| Multiple Linear Regression | 0.45 | 1.80 | 0.771 |

## Key Findings
- `Hours_Studied` alone explains only ~23% of the variance in exam scores.
- Polynomial regression showed almost no improvement over simple linear regression, confirming the relationship between study hours and exam score is linear.
- Using all available features significantly improved performance (R² = 0.77), showing that exam performance depends on multiple interacting factors, not study hours alone.

## Tools & Libraries
- Python
- Pandas
- NumPy
- Matplotlib / Seaborn
- Scikit-learn
- Joblib

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open the notebook and run all cells in order.
3. Use the interactive prediction cell at the end to input custom student data and get a predicted exam score.

## Future Improvements
- Try other regression models (Random Forest, Gradient Boosting, XGBoost) for better accuracy
- Perform hyperparameter tuning (GridSearchCV / RandomizedSearchCV)
- Add cross-validation for more robust evaluation
- Deploy the model as a web app (Streamlit / Flask)
- Perform feature importance analysis to better explain predictions

## Live Demo
🔗 **Live Demo:** [Coming Soon](#)

## Author
**Mohamed Gamal**

Machine Learning & Deep Learning Engineer
- GitHub: https://github.com/mogamal1111
- LinkedIn: https://www.linkedin.com/in/mohamed-gamal-85795735b
