from flask import Flask, render_template, request
import os
import json
import cv2
from datetime import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# ------------------ HOME PAGE ------------------
@app.route('/')
def welcome():
    return render_template("welcome.html")


# ------------------ HAVE AADHAAR PAGE ------------------
@app.route('/have_aadhaar')
def have_aadhaar():
    return render_template("upload.html")


# ------------------ VERIFY QR ------------------
@app.route('/verify', methods=['POST'])
def verify():
    file = request.files['aadhaar_image']
    from_place = request.form['from']
    to_place = request.form['to']

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        # Read QR using OpenCV
        img = cv2.imread(filepath)
        detector = cv2.QRCodeDetector()
        data, bbox, _ = detector.detectAndDecode(img)

        if data:
            data = json.loads(data)

            address = data["address"]
            gender = data["gender"]

            date = datetime.now().strftime("%d-%m-%Y %H:%M")

            # Business Logic
            if gender.lower() == "female" and "andhra pradesh" in address.lower():
                title = "STHREE SAKTHI"
                cost = 0
            else:
                title = "NORMAL TICKET"
                cost = 120

            return render_template("ticket.html",
                                   from_place=from_place,
                                   to_place=to_place,
                                   cost=cost,
                                   date=date,
                                   title=title)

        else:
            return "QR Code Not Detected"

    return "Upload Failed"


# ------------------ DON'T HAVE AADHAAR ------------------
@app.route('/no_aadhaar')
def no_aadhaar():
    return render_template("manual_ticket.html")


@app.route('/manual_generate', methods=['POST'])
def manual_generate():
    from_place = request.form['from']
    to_place = request.form['to']

    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    return render_template("ticket.html",
                           from_place=from_place,
                           to_place=to_place,
                           cost=120,
                           date=date,
                           title="NORMAL TICKET")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
