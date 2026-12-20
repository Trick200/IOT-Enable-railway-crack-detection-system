# IOT-Enable-railway-crack-detection-system-🚆 AI-Enabled IoT-Based Railway Track Crack Detection and Train Safety System

📌 Project Overview

The AI-Enabled IoT-Based Railway Track Crack Detection and Train Safety System is designed to identify railway track cracks and potential obstacles using Artificial Intelligence and Internet of Things (IoT) technologies.

The system combines camera-based crack detection, machine learning-based severity classification and sensor monitoring to identify track defects and generate alerts for railway monitoring authorities.

The main objective is to improve railway safety by detecting track abnormalities and providing early warnings.

🎯 Objectives

- Detect railway track cracks using image processing and CNN.
- Classify crack severity into Minor, Moderate and Major using SVM.
- Monitor track conditions using ultrasonic and IR sensors.
- Capture railway track images using a camera.
- Obtain location information using GPS.
- Send monitoring data and alerts using ESP8266.
- Display detection results through a monitoring dashboard.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
TensorFlow / Keras| CNN model development
OpenCV| Image processing and camera integration
Scikit-learn| SVM severity classification
NumPy| Numerical operations
Arduino Uno| Sensor data collection
Ultrasonic Sensor| Obstacle detection
IR Sensor| Track condition monitoring
Camera| Railway track image capture
GPS| Location tracking
ESP8266| Wireless communication
Flask| Web monitoring dashboard

🏗️ System Architecture

1. Data Collection: Camera and sensors collect railway track information.
2. Image Processing: OpenCV processes captured track images.
3. Crack Detection: CNN identifies normal and cracked track images.
4. Severity Classification: SVM classifies detected cracks into minor, moderate and major categories.
5. Sensor Monitoring: Arduino collects ultrasonic and IR sensor readings.
6. Location Tracking: GPS provides the location of detected abnormalities.
7. Alert Communication: ESP8266 transmits monitoring information.
8. Dashboard: Flask displays track monitoring information and alerts.

📂 Project Structure

Railway-Crack-Detection/
│
├── arduino/
│   └── railway_sensors.ino
│
├── dataset/
│   ├── normal/
│   └── cracked/
│
├── severity_dataset/
│   ├── minor/
│   ├── moderate/
│   └── major/
│
├── models/
│   ├── crack_cnn.keras
│   └── severity_svm.pkl
│
├── python/
│   ├── train_cnn.py
│   ├── train_svm.py
│   ├── detect_crack.py
│   ├── sensor_monitor.py
│   └── dashboard.py
│
├── requirements.txt
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL
cd Railway-Crack-Detection

2. Install dependencies

pip install -r requirements.txt

3. Train the CNN model

cd python
python train_cnn.py

4. Train the SVM model

python train_svm.py

5. Start the monitoring dashboard

python dashboard.py

Open the browser:

http://127.0.0.1:5000

6. Run crack detection

python detect_crack.py

7. Run sensor monitoring

python sensor_monitor.py

Configure the Arduino serial port according to your computer before running sensor monitoring.

🔍 Expected System Output

The prototype is designed to identify and display:

- Normal railway track condition.
- Crack detected.
- Crack severity: Minor, Moderate or Major.
- Ultrasonic sensor readings.
- Obstacle detection alerts.
- Railway track monitoring information.

🚀 Future Enhancements

- Integrate GPS coordinates into the dashboard.
- Implement wireless communication using ESP8266.
- Improve CNN accuracy using a larger railway crack dataset.
- Integrate CNN feature extraction with SVM severity classification.
- Add real-time notifications to railway monitoring authorities.
- Develop a more comprehensive railway monitoring interface.

⚠️ Project Status

Prototype implementation and further hardware integration in progress.

The current software components require labelled datasets and hardware testing. This prototype is intended for academic demonstration and is not certified for operational railway safety or train control.

👩‍💻 Developed By

Nithya Shree

MCA – Artificial Intelligence and Machine Learning

D.R. M.G.R. Educational and Research Institute, Chennai

GitHub: https://github.com/Trick200

Portfolio: https://trick200.github.io/

---

⭐ If you find this project interesting, consider giving the repository a star!
