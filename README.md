#  Smart Attendance System using Computer Vision

##  Problem Statement

Manual attendance marking in classrooms is time-consuming and prone to errors. Maintaining records manually can lead to inefficiency and mistakes.

---

##  Solution

This project uses Computer Vision (OpenCV) to detect faces in real-time using a webcam and allows attendance to be marked with a key press. The attendance is stored automatically with timestamps in a CSV file.

---

##  Features

* Real-time face detection using webcam
* Displays number of faces detected
* Manual attendance marking (press 'S')
* Prevents duplicate entries
* Stores attendance with timestamp
* Simple and user-friendly interface

---

##  Technologies Used

* Python
* OpenCV
* CSV File Handling

---

##  How to Run

1. Install required libraries:
   pip install opencv-python

2. Run the program:
   python main.py

3. Controls:

   * Press **S** → Mark attendance
   * Press **Q** → Quit application

---

##  Project Structure

CV_Smart_Attendance_System/
│── main.py
│── attendance.csv
│── README.md
│── face_detection.png
│── attendance_output.png
│── terminal_output.png

---

##  Output

### Face Detection

![Face Detection](face_detection.png)

### Attendance File

![Attendance](attendance_output.png)

### Terminal Output

![Terminal Output](terminal_output.png)

---

##  Result

The system successfully detects faces in real-time and records attendance with timestamps in a CSV file.

---

##  Challenges Faced

* Installing and configuring OpenCV
* Avoiding multiple attendance entries
* Managing real-time webcam input

---

##  Future Improvements

* Face recognition (identify specific person)
* GUI-based interface
* Database integration
* Mobile or web-based system

---

##  Conclusion

This project demonstrates how Computer Vision can be applied to automate real-world tasks like attendance management. It provides a simple and efficient solution using basic CV techniques.

---

 
