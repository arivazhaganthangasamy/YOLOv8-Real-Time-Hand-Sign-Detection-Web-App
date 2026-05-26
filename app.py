from flask import Flask, Response, render_template, jsonify
import cv2
from ultralytics import YOLO

app = Flask(__name__)

# Load YOLOv8 model
model = YOLO("weights/best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

# Store latest detected letter
current_prediction = "None"

def generate_frames():
    global current_prediction

    while True:
        success, frame = cap.read()
        if not success:
            break

        # Run YOLO inference
        results = model(frame)

        for r in results:
            boxes = r.boxes
            if boxes is not None and len(boxes) > 0:
                class_id = int(boxes.cls[0])
                current_prediction = model.names[class_id]

            annotated_frame = r.plot()

        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/prediction')
def prediction():
    return jsonify({"prediction": current_prediction})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
