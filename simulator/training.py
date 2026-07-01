import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, f1_score, precision_score, recall_score,confusion_matrix
)

data = pd.read_csv('data/final_dataset.csv')
data.columns = data.columns.str.strip()
data = data.dropna()
data['label'] = data['label'].map({'BENIGN' : 0, 'ATTACK':1})

X = data.drop(['timestamp','label'], axis=1)
y = data['label']
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.30,random_state=42)
# Training model
rf_model = RandomForestClassifier(n_estimators=50,random_state=42)
rf_model.fit(X_train,y_train)
rf_predict =rf_model.predict(X_test)
# Evaluate Random Forest
rf_accuracy = accuracy_score(y_test, rf_predict)
rf_f1 = f1_score(y_test, rf_predict)
rf_precision = precision_score(y_test, rf_predict)
rf_recall = recall_score(y_test, rf_predict)
cm = confusion_matrix(y_test, rf_predict)
print('\nRandom Forest Metrics:')
print(f'Accuracy: {rf_accuracy:.4f}')
print(f'F1 Score: {rf_f1:.4f}')
print(f'Precision: {rf_precision:.4f}')
print(f'Recall: {rf_recall:.4f}')
print(f'Confusion Matrix: {cm}')
# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(rf_model, "models/ddos_model.pkl")