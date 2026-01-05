import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle
import os

# Create folder if it somehow disappeared
if not os.path.exists('models'):
    os.makedirs('models')
    print("Created the models folder for you.")

try:
    # 1. Load data
    df = pd.read_csv('data/study_data.csv')
    print("Step 1: Data loaded.")

    # 2. Train
    X = df[['Hours_Studied', 'Previous_Score']]
    y = df['Outcome']
    model = LogisticRegression()
    model.fit(X, y)
    print("Step 2: Model trained.")

    # 3. Save
    with open('models/study_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Step 3: FILE CREATED SUCCESSFULLY!")

except Exception as e:
    print(f"ERROR: {e}")