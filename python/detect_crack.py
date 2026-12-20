import cv2
import tensorflow as tf
import joblib
import numpy as np

cnn = tf.keras.models.load_model(
    "../models/crack_cnn.keras"
)

svm = joblib.load(
    "../models/severity_svm.pkl"
)

classes = ["cracked", "normal"]

severity_names = {
    0: "Minor",
    1: "Moderate",
    2: "Major"
}

camera = cv2.VideoCapture(0)

while True:

    success, frame = camera.read()

    if not success:
        break

    image = cv2.resize(frame, (128, 128))

    input_image = np.expand_dims(image, axis=0)

    prediction = cnn.predict(input_image, verbose=0)[0]

    index = np.argmax(prediction)

    result = classes[index]
    confidence = prediction[index] * 100

    if result == "cracked":

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        resized = cv2.resize(gray, (64, 64))

        features = resized.flatten().reshape(1, -1) / 255.0

        severity = svm.predict(features)[0]

        severity = severity_names[severity]

        text = f"CRACK DETECTED: {severity}"

    else:
        text = "TRACK NORMAL"

    cv2.putText(
        frame,
        text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255) if result == "cracked" else (0, 255, 0),
        2
    )

    cv2.imshow("Railway Track Monitoring", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
