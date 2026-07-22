import pandas as pd
import joblib
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Get the project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
dataset_path = os.path.join(BASE_DIR, "dataset", "scam_dataset.csv")

# Models folder
models_path = os.path.join(BASE_DIR, "models")

# Create models folder if it doesn't exist
os.makedirs(models_path, exist_ok=True)

# Load dataset
data = pd.read_csv(dataset_path)

X = data["text"]
y = data["label"]

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()
X_vector = vectorizer.fit_transform(X)

# Train the model
model = LogisticRegression()
model.fit(X_vector, y)

# Save the trained model
joblib.dump(model, os.path.join(models_path, "scam_model.pkl"))
joblib.dump(vectorizer, os.path.join(models_path, "vectorizer.pkl"))

print("✅ Model trained successfully!")
print("✅ Files saved inside the models folder.")