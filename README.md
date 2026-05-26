# YOLOv8 Real-Time Hand Sign Detection Web App

This project is a Flask-based web application that performs real-time hand sign/letter detection using a YOLOv8 model and webcam feed.

The application:
- Captures live video from the webcam
- Runs YOLOv8 inference on each frame
- Displays annotated video with detections
- Shows the latest predicted letter/sign

---

# Features

- Real-time webcam streaming
- YOLOv8 object detection
- Flask web interface
- Live prediction API
- Annotated detection output

---

# Project Structure

```bash
project/
│
├── app.py
├── requirements.txt
├── weights/
│   └── best.pt
│
├── templates/
│   └── index.html
│
└── static/
```

---

# Installation

## 1. Clone the Repository

```bash
git clone <your-repository-url>
cd project
```

---

## 2. Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Model Setup

Place your trained YOLOv8 model inside:

```bash
weights/best.pt
```

---

# Run the Application

```bash
python app.py
```

---

# Open in Browser

Visit:

```bash
http://127.0.0.1:5000
```

---

# API Endpoint

## Get Current Prediction

```bash
GET /prediction
```

### Example Response

```json
{
  "prediction": "A"
}
```

---

# Technologies Used

- Python
- Flask
- OpenCV
- YOLOv8 (Ultralytics)
- PyTorch

---

# Notes

- Ensure webcam access is enabled.
- Press `CTRL + C` in terminal to stop the server.
- For better performance, use a GPU-enabled PyTorch installation.

---

# Future Improvements

- Add confidence scores
- Support multiple detections
- Deploy on cloud/server
- Add frontend UI enhancements
- Store prediction history

---

# License

This project is for educational and research purposes.