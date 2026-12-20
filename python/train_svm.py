
import cv2
import numpy as np
import os
import joblib

from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

DATASET = "../severity_dataset"

labels = {
    "minor": 0,
    "moderate": 1,
    "major": 2
}

X = []
y = []

for category, label in labels.items():

    folder = os.path.join(DATASET, category)

    for filename in os.listdir(folder):

        path = os.path.join(folder, filename)

        image = cv2.imread(path)

        if image is None:
            continue

        image = cv2.resize(image, (64, 64))
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        features = gray.flatten() / 255.0

        X.append(features)
        y.append(label)

X = np.array(X)
y = np.array(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = make_pipeline(
    StandardScaler(),
    SVC(kernel="rbf", probability=True)
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print(classification_report(y_test, predictions))

joblib.dump(model, "../models/severity_svm.pkl")

print("Severity model saved!")
