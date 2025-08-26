# Facial Recognition Attendance System

A simple real-time attendance tracking system using **Python**, **OpenCV**, and the **face_recognition** library.  
It detects faces from a webcam feed, identifies registered individuals, and logs their attendance into a CSV file with timestamps.

## Features
- **Real-Time Recognition** – Detects and recognizes faces through the webcam feed.
- **Automatic Attendance Logging** – Saves attendance with date and timestamp in a `.csv` file.
- **Customizable Face Database** – Easily add or remove registered individuals by adding their images to the `faces/` folder.
- **Contactless** – No need for ID cards or fingerprint scanners.

## Tech Stack
- **Python 3.7+**
- **OpenCV** – Video capture and rendering.
- **face_recognition** – Facial encoding and matching.
- **NumPy** – Numerical operations.
- **CSV & datetime** – Data logging and timestamp handling.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/facial-recognition-attendance.git
   cd facial-recognition-attendance
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Add face images to the `faces/` folder:
   ```
   faces/person1.jpg
   faces/person2.jpg
   faces/person3.jpg
   ```

## Usage
```bash
python main.py
```
- The system will open the webcam.
- If a registered face is detected, it will display `"Name Present"` on the video feed.
- Attendance will be logged in a CSV file named with the current date (e.g., `2025-08-12.csv`).
- Press **`q`** to quit.

## Project Structure
```
facial-recognition-attendance/
│
├── faces/                   # Images of registered individuals
│   ├── person1.jpg
│   ├── person2.jpg
│
├── sample_output/           # Example attendance logs
│   └── sample.csv
│
├── main.py                   # Main program
├── requirements.txt
├── README.md
└── .gitignore
```

## Example Output
**CSV File:**
```
Name,Time
Person 1,09-30-15
Person 2,09-31-42
```

## Future Improvements
- Improve accuracy in low-light environments.
- Add support for multiple camera sources.
- Integrate with cloud-based databases.
- Add a GUI dashboard for managing attendance records.

## Disclaimer
This repository contains **dummy images** for demonstration purposes.  
Replace them with your own dataset for actual use.
