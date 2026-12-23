# Smart Agriculture Crop Recommendation System

## Project Description
This project recommends suitable crops based on soil nutrients and environmental conditions using Machine Learning.

## Project Features
- Soil nutrient analysis (N, P, K).
- Crop recommendation using Machine Learning.
- Data visualization dashboard.
- Live crop prediction interface.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit

## Machine Learning Models
- Logistic Regression
- Decision Tree
- Random Forest

## Best Model
Random Forest was selected as the best-performing model based on the model comparison.

## Project Folder Structure
- data – Raw and cleaned datasets
- notebooks – Data science pipeline notebook
- models – Saved machine learning model
- webapp – Streamlit application
- report – Final project report

## How to Run the Application
1. Install the required libraries using:
   `pip install -r requirements.txt`
2. Open the webapp folder.
3. Run:
   `python -m streamlit run app.py`

## Project Output
The system displays a crop recommendation based on the given soil and environmental input values.