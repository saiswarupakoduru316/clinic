import qrcode
import json

members = [
    {
        "name": "Lakshmi",
        "address": "Vijayawada, Andhra Pradesh",
        "dob": "1998-05-10",
        "aadhaar": "123456789012",
        "gender": "Female"
    },
    {
        "name": "Ravi Kumar",
        "address": "Guntur, Andhra Pradesh",
        "dob": "1995-03-15",
        "aadhaar": "234567890123",
        "gender": "Male"
    },
    {
        "name": "Anjali",
        "address": "Hyderabad, Telangana",
        "dob": "2000-07-21",
        "aadhaar": "345678901234",
        "gender": "Female"
    },
    {
        "name": "Suresh",
        "address": "Chennai, Tamil Nadu",
        "dob": "1992-11-30",
        "aadhaar": "456789012345",
        "gender": "Male"
    },
    {
        "name": "Deepika",
        "address": "Rajahmundry, Andhra Pradesh",
        "dob": "1999-01-12",
        "aadhaar": "567890123456",
        "gender": "Female"
    }
]

for i, member in enumerate(members):
    qr = qrcode.make(json.dumps(member))
    qr.save(f"member_{i+1}.png")

print("5 QR Codes Generated Successfully!")
