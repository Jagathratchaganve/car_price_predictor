# train_model.py
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer

# Load dataset
df = pd.read_csv("cardekho_dataset.csv")

# Drop unnecessary columns
df = df.drop(columns=["Unnamed: 0", "car_name"])

# Define features and target
X = df.drop(columns=["selling_price"])
y = df["selling_price"]

# Numerical and categorical features
numerical_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = X.select_dtypes(include=["object"]).columns.tolist()

# Preprocessing pipelines
numerical_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='mean'))
])

categorical_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

# Combine into full preprocessing
preprocessor = ColumnTransformer([
    ('num', numerical_pipeline, numerical_cols),
    ('cat', categorical_pipeline, categorical_cols)
])

# Final pipeline with Random Forest
model_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('model', RandomForestRegressor(n_estimators=100, random_state=42))
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Fit model
model_pipeline.fit(X_train, y_train)

# ✅ Added: Accuracy metrics
print(f"Train R² Score: {model_pipeline.score(X_train, y_train):.4f}")
print(f"Test R² Score: {model_pipeline.score(X_test, y_test):.4f}")
print(f"📊 Overall Accuracy (Average R²): {(model_pipeline.score(X_train, y_train) + model_pipeline.score(X_test, y_test)) / 2:.4f}")
# Save model
joblib.dump(model_pipeline, "model/car_price_model.pkl")
print("✅ Model trained and saved as model/car_price_model.pkl")
