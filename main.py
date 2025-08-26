# Facial Recognition Attendance System
# Install dependencies:
# pip install -r requirements.txt

import face_recognition
import cv2
import numpy as np
import csv
from datetime import datetime

# Initialize webcam
video_capture = cv2.VideoCapture(0)

# Load known faces (replace with your own images in the 'faces' folder)
person1_image = face_recognition.load_image_file("faces/person1.jpg")
person1_encoding = face_recognition.face_encodings(person1_image)[0]

person2_image = face_recognition.load_image_file("faces/person2.jpg")
person2_encoding = face_recognition.face_encodings(person2_image)[0]

person3_image = face_recognition.load_image_file("faces/person3.jpg")
person3_encoding = face_recognition.face_encodings(person3_image)[0]

# Add more if needed
known_face_encodings = [person1_encoding, person2_encoding, person3_encoding]
known_faces_names = ["Person 1", "Person 2", "Person 3"]

# List of expected attendees
students = known_faces_names.copy()

# Get current date
now = datetime.now()
current_date = now.strftime("%Y-%m-%d")

# Open CSV file to log attendance
f = open(f"{current_date}.csv", "w+", newline="")
lnwriter = csv.writer(f)
lnwriter.writerow(["Name", "Time"])

while True:
    ret, frame = video_capture.read()
    if not ret:
        break

    # Resize frame for faster processing
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # Detect faces in the frame
    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        face_distance = face_recognition.face_distance(known_face_encodings, face_encoding)
        best_match_index = np.argmin(face_distance)

        name = "Unknown"
        if matches[best_match_index]:
            name = known_faces_names[best_match_index]

        # Display name and mark attendance
        if name in known_faces_names:
            font = cv2.FONT_HERSHEY_SIMPLEX
            cv2.putText(frame, f"{name} Present", (10, 100), font, 1.5, (255, 0, 0), 3, cv2.LINE_AA)

            if name in students:
                students.remove(name)
                current_time = datetime.now().strftime("%H-%M-%S")
                lnwriter.writerow([name, current_time])

    cv2.imshow("Attendance", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
video_capture.release()
cv2.destroyAllWindows()
f.close()
