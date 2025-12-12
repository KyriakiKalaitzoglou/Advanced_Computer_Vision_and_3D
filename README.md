# Advanced Computer Vision and AR Project

This project was developed for the Advanced Computer Vision module.
It implements real-time object detection, augmented reality (AR) overlays, user interaction, activity detection, and a Unity-based 3D hand tracking demo using YOLOv8, OpenCV, and MediaPipe.

## 1. Project Overview

The system captures a live camera feed, detects objects in real time using a pre-trained YOLOv8 model, and overlays augmented reality-style panels that display object information.
It also supports user interaction through mouse clicks, allowing the user to view an information card about a selected object.
Additionally, it includes both movement-based and context-based activity detection for the person class, and a 3D Unity demo showing real-time hand tracking using MediaPipe and UDP communication.

## 2. Features

### Task 1 – Object Detection

* Uses the pre-trained YOLOv8 Nano model (`yolov8n.pt`) provided by Ultralytics.
* The model is trained on the COCO dataset (80 classes).
* This project focuses on detecting five object types:

  * Person
  * Bottle
  * Laptop
  * Cup
  * Book

### Task 2 – AR-Style Overlay

* Displays color-coded bounding boxes and information panels over each detected object.
* Each class has a different color for clarity:

  * Green – Person
  * Blue – Bottle
  * Orange – Laptop
  * Pink – Cup
  * Yellow – Book

### Task 3 – User Interaction

* The user can click on any detected object.
* An information card appears on the right side of the window, showing:

  * Object name
  * Confidence score
  * Short description

### Task 4 – Activity Detection

* Detects basic human activity based on object movement:

  * Moving or Still
* Adds context-based reasoning depending on nearby objects:

  * Person + Book → Reading
  * Person + Laptop → Working
  * Person + Cup or Bottle → Drinking
  * Person only → Standing

### Task 5 – Optional Extension

* Implements context-aware reasoning that combines detections to infer a more intelligent activity.
* No extra models are needed; it uses rule-based logic based on YOLOv8 outputs.

### Task 6 – 3D Hand Tracking (Unity Integration)

* Adds a 3D demonstration using Python and Unity.
* The Python script `src/AGProject3.py` uses **cvzone.HandTrackingModule** (MediaPipe) to detect 21 hand landmarks.
* The landmarks are sent via UDP to Unity on port **5052**.
* In Unity, `UDPReceive.cs` listens for the data and `handtracking.cs` visualizes 21 spheres to represent the hand joints in 3D space.
* This satisfies the 3D requirement of the module.

## 3. Technologies Used

* Python 3.10+
* OpenCV
* Ultralytics YOLOv8
* NumPy
* cvzone (MediaPipe hand tracking)
* Unity (3D visualization)

## 4. Installation and Running the Program

### Running the YOLO Object Detection and AR System

1. Clone or download the repository:

   ```bash
   git clone <your_repo_link>
   cd Advanced_CV_Project
   ```
2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS / Linux
   venv\Scripts\activate         # Windows
   ```
3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Run the main program:

   ```bash
   python src/main.py
   ```
5. Press **ESC** to exit the program.

### Running the 3D Hand Tracking Demo (Unity)

1. Open your Unity project.
2. Ensure the **Manager** GameObject has:

   * `UDPReceive` (port **5052**)
   * `handtracking` (linked to 21 Point GameObjects)
3. Press **Play** in Unity.
4. In your terminal, activate the same virtual environment and run:

   ```bash
   cd ~/Desktop/Advanced_CV_Project
   source venv/bin/activate        # macOS
   python src/AGProject3.py
   ```
5. The Python script opens your webcam and sends hand landmark data to Unity.
6. Unity displays a 3D point representation of your hand in real time.

## 5. Folder Structure

```
Advanced_CV_Project/
│
├── src/
│   ├── main.py
│   ├── detector.py
│   ├── overlay.py
│   ├── activity.py
│   └── AGProject3.py
│
├── assets/
│   ├── screenshot1.png
│   ├── screenshot2.png
│   ├── screenshot3.png
│   └── hand_3D.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Example Outputs

* `screenshot1.png` – Live YOLO detection with AR overlays
* `screenshot2.png` – Info card after selecting an object
* `screenshot3.png` – Combined context and movement activity (e.g., “Reading, still”)
* `hand_3D.png` – 3D hand representation in Unity

## 7. Future Improvements

* Extend Unity component to use 3D meshes or skeletal animation.
* Integrate full body pose detection.
* Add gesture-based or voice interaction.
* Improve synchronization between Python and Unity.

## 8. Author

**Kyriaki Kalaitzoglou**
Advanced Computer Vision – Semester Project (2025)

