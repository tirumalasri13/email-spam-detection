import joblib
import os

base_path = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_path, '..', 'spam_model.pkl')

model = joblib.load(model_path)

def check_email(text):
    prediction = model.predict([text])[0]
    label = "SPAM!!" if prediction == 1 else "HAM (Clean) "
    print(f"\nResult: {label}")

if __name__ == "__main__":
    user_input = input("Enter the email text to test: ")
    check_email(user_input)