# 🎭 Face Recognition Attendance System

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green)](https://opencv.org/)
[![DeepFace](https://img.shields.io/badge/DeepFace-0.0.79-orange)](https://github.com/serengil/deepface)

A robust face recognition-based attendance system that automatically marks attendance when it recognizes registered faces and stores the data in a CSV file. Built with Python, OpenCV, and DeepFace.

## 📋 Table of Contents
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [🚀 Installation](#-installation)
- [⚙️ Configuration](#%EF%B8%8F-configuration)
- [💻 Usage](#-usage)
- [📊 Attendance Data](#-attendance-data)
- [📁 Project Structure](#-project-structure)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [🙋 FAQ](#-faq)

## ✨ Features

- Real-time face detection and recognition
- Automatic attendance marking with timestamps
- Duplicate entry prevention (one entry per person per day)
- Simple CSV-based storage
- Easy to add/remove known faces
- Works with standard webcams

## 📋 Prerequisites

- Python 3.13 or higher
- Webcam
- At least 2GB RAM (4GB recommended)
- Internet connection (for first-time model downloads)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/face-recognition-attendance.git
   cd face-recognition-attendance
   ```

2. **Create and activate a virtual environment (recommended)**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

### Adding Known Faces
1. Create a folder named `known_faces` in the project directory (if it doesn't exist)
2. Add clear, front-facing images of people you want to recognize
3. Name each image with the person's name (e.g., `john_doe.jpg` or `elon_musk.png`)
   - The system will use the filename (without extension) as the person's name
   - For best results, use high-quality images with good lighting

## 💻 Usage

1. **Run the attendance system**
   ```bash
   python face_attendance.py
   ```

2. **System Behavior**
   - The system will access your default webcam
   - It will detect and recognize faces in real-time
   - When a known face is recognized, attendance will be automatically marked
   - The video feed will display recognition results with bounding boxes and names

3. **Controls**
   - Press `q` to quit the application
   - Press `r` to reload known faces without restarting

## 📊 Attendance Data

- Attendance records are stored in `attendance/attendance.csv`
- Each entry includes:
  - `Name`: Name of the recognized person
  - `Date`: Date of attendance (YYYY-MM-DD)
  - `Time`: Time of attendance (HH:MM:SS)

### Sample CSV Output
```csv
Name,Date,Time
John Doe,2025-10-30,09:15:30
Jane Smith,2025-10-30,09:20:15
```

## 📁 Project Structure
```
face-recognition-attendance/
├── attendance/
│   └── attendance.csv       # Attendance records
├── known_faces/             # Directory for known face images
│   ├── john_doe.jpg
│   └── jane_smith.jpg
├── face_attendance.py       # Main application
├── requirements.txt         # Python dependencies
└── README.md                # This file
```


## 📸 Screenshots

### Face Detection in Action
![Face Detection](screenshots/action_face_recognition.png)
*The system detecting and recognizing faces in real-time*

### Attendance Record
![Attendance Record](screenshots/attendance_record.png)
*Sample attendance records in CSV format*

### Known Faces Directory
![Known Faces](screenshots/known_faces_sample.png)
*Example of how to organize known face images*

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋 FAQ

### Q: The system doesn't recognize faces accurately. What can I do?
A: Try these steps:
- Ensure good lighting conditions
- Use clear, front-facing images in the `known_faces` directory
- Make sure the face is clearly visible and not obstructed
- Try different angles and expressions in your reference images

### Q: Can I use this with multiple webcams?
A: Yes, you can modify the `cv2.VideoCapture(0)` line in the code to use a different camera index.

### Q: How do I reset the attendance records?
A: Simply delete the `attendance.csv` file in the `attendance` directory, and it will be recreated when you run the application again.

### Q: Can I use this on a Raspberry Pi?
A: Yes, but you may need to adjust the camera settings and potentially use lighter models for better performance on limited hardware.

### Q: How can I improve recognition accuracy?
A: 
- Add multiple images of the same person from different angles
- Ensure good lighting conditions during both registration and recognition
- Use high-resolution images (minimum 300x300 pixels)
- Keep the camera at eye level
- Avoid backlighting or harsh shadows
