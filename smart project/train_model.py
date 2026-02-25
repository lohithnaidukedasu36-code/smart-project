"""
Flood Prediction Model Training Script
This script trains the model with rainfall data and saves it for deployment
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import joblib

# Load Dataset
print("Loading dataset...")
data = pd.read_excel('flood dataset.xlsx', engine='openpyxl')
print(f"Dataset shape: {data.shape}")
print(data.head())

# Check for missing values
print("\nChecking for missing values...")
print(data.isnull().sum())

# Data cleaning
data = data.dropna()
print(f"Dataset shape after cleaning: {data.shape}")

# Split dataset into independent (X) and dependent (y) variables
print("\nPreparing features and target...")
X = data.drop('flood', axis=1)  # Target column is 'flood'
y = data['flood']

# Split data into train and test sets
print("Splitting data into train and test sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Feature scaling
print("Applying feature scaling...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
joblib.dump(scaler, 'transform.save')
print("Scaler saved as 'transform.save'")

# Model Building and Training
print("\n" + "="*50)
print("Training Models...")
print("="*50)

models = {}

# Decision Tree
print("\n1. Training Decision Tree Classifier...")
dt_clf = DecisionTreeClassifier(random_state=42)
dt_clf.fit(X_train_scaled, y_train)
dt_pred = dt_clf.predict(X_test_scaled)
dt_acc = accuracy_score(y_test, dt_pred)
models['DecisionTree'] = dt_acc
print(f"Decision Tree Accuracy: {dt_acc:.4f}")

# Random Forest
print("\n2. Training Random Forest Classifier...")
rf_clf = RandomForestClassifier(random_state=42)
rf_clf.fit(X_train_scaled, y_train)
rf_pred = rf_clf.predict(X_test_scaled)
rf_acc = accuracy_score(y_test, rf_pred)
models['RandomForest'] = rf_acc
print(f"Random Forest Accuracy: {rf_acc:.4f}")

# KNN
print("\n3. Training KNN Classifier...")
knn_clf = KNeighborsClassifier()
knn_clf.fit(X_train_scaled, y_train)
knn_pred = knn_clf.predict(X_test_scaled)
knn_acc = accuracy_score(y_test, knn_pred)
models['KNN'] = knn_acc
print(f"KNN Accuracy: {knn_acc:.4f}")

# XGBoost (using GradientBoostingClassifier)
print("\n4. Training Gradient Boosting Classifier...")
xgb_clf = GradientBoostingClassifier(random_state=42)
xgb_clf.fit(X_train_scaled, y_train)
xgb_pred = xgb_clf.predict(X_test_scaled)
xgb_acc = accuracy_score(y_test, xgb_pred)
models['XGBoost'] = xgb_acc
print(f"XGBoost Accuracy: {xgb_acc:.4f}")

# Compare models and save the best
print("\n" + "="*50)
print("Model Comparison Results:")
print("="*50)
for model_name, accuracy in models.items():
    print(f"{model_name}: {accuracy:.4f}")

best_model_name = max(models, key=models.get)
best_accuracy = models[best_model_name]
print(f"\nBest Model: {best_model_name} with accuracy {best_accuracy:.4f}")

# Save the best model
if best_model_name == 'DecisionTree':
    joblib.dump(dt_clf, 'floods.save')
    y_pred = dt_pred
elif best_model_name == 'RandomForest':
    joblib.dump(rf_clf, 'floods.save')
    y_pred = rf_pred
elif best_model_name == 'KNN':
    joblib.dump(knn_clf, 'floods.save')
    y_pred = knn_pred
else:
    joblib.dump(xgb_clf, 'floods.save')
    y_pred = xgb_pred

print(f"Best model saved as 'floods.save'")

# Display detailed metrics
print("\n" + "="*50)
print("Detailed Performance Metrics:")
print("="*50)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\n" + "="*50)
print("Training Complete! Model ready for deployment.")
print("="*50)
