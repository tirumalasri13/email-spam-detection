import pandas as pd
import os
from sklearn.model_selection import train_test_split
from .model import build_complex_pipeline

base_path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(base_path, '..', 'data', 'emails.csv')

df = pd.read_csv(data_path)

# This line removes any rows where the email body or label is missing
df = df.dropna(subset=['Body', 'Label'])

# Converting to string to ensure the AI doesn't get confused by numbers
df['Body'] = df['Body'].astype(str)

X_train, X_test, y_train, y_test = train_test_split(df['Body'], df['Label'], test_size=0.2, random_state=42)

model_pipeline = build_complex_pipeline()
model_pipeline.fit(X_train, y_train)

accuracy = model_pipeline.score(X_test, y_test)
print(f"Model Training Complete.")
print(f"Accuracy: {accuracy * 100:.2f}%")

import joblib
model_save_path = os.path.join(base_path, '..', 'spam_model.pkl')
joblib.dump(model_pipeline, model_save_path)
print(f"Model saved to {model_save_path}")