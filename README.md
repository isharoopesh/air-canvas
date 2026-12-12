# Air Canvas 🎨

An interactive air-drawing application built using Python, OpenCV, and MediaPipe. It allows users to draw on a virtual canvas using hand gestures in front of a webcam, without touching a screen or using a mouse.

## ✨ Features

- Real-time hand detection and tracking.
- Draw using index finger movements.
- Five drawing colours: Red, Blue, Green, Yellow, and White.
- Gesture-based colour selection.
- Eraser functionality.
- Clear canvas option.
- Save drawings as PNG images.
- Three brush sizes: Small, Medium, and Large.
- Visual highlighting of selected tools.
- On-screen save confirmation.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

## 📋 Requirements

- Python 3.13
- Webcam
- VS Code (recommended)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/isharoopesh/air-canvas.git
```

### 2. Navigate to the project folder

```bash
cd air-canvas
```

### 3. Install the required libraries

```bash
py -m pip install opencv-python mediapipe numpy
```

### 4. Download the MediaPipe hand landmark model

Download `hand_landmarker.task` and place it in the project folder.

### 5. Run the application

```bash
py air_canvas.py
```

## 🖐️ How to Use

- **Draw:** Raise your index finger while keeping your middle finger down.
- **Select tools:** Raise both your index and middle fingers and move your index fingertip over a toolbar button.
- **Choose colours:** Select any of the five colour buttons.
- **Erase:** Select the Eraser button.
- **Clear:** Select Clear to remove all drawings.
- **Save:** Select Save to store your drawing as a PNG image.
- **Change brush size:** Select Small, Medium, or Large.

Press **Q** to close the application.

## 📁 Project Structure

```text
air_canvas/
│
├── air_canvas.py
├── hand_landmarker.task
├── README.md
└── air_canvas_<timestamp>.png
```

## 🎯 Learning Outcomes

Through this project, I explored:

- Computer Vision fundamentals.
- Real-time hand landmark detection.
- Image processing using OpenCV.
- Gesture-based interaction.
- Working with MediaPipe Tasks.
- Drawing and image manipulation using NumPy.

## 👩‍💻 Author

**Isha Roopesh**

GitHub: [@isharoopesh](https://github.com/isharoopesh)