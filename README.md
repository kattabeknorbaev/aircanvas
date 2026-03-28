# 🎨 AirCanvas: Virtual Vision Stylus
**Day 2 (Easy) - Build Orcas Challenge**

AirCanvas is a computer vision application that transforms your hand into a digital paintbrush using real-time hand tracking. By calculating the Euclidean distance between your thumb and index finger, it simulates a resistive touchscreen interface in 3D space.

## 🚀 Features
- **Pinch-to-Draw:** Tracks the distance between Index (Landmark 8) and Thumb (Landmark 4) tips to trigger "Pen Down" events.
- **Persistent Canvas:** Uses NumPy and bitwise operations to overlay drawings on a live 1280x720 webcam feed without frame flickering.
- **Virtual UI:** Interactive color selection zones (Red/Blue) and a "Clear" zone integrated into the top of the video frame.
- **Modern Tech Stack:** Fully compatible with **Python 3.13** using the latest **MediaPipe Tasks API**.

## 🛠️ Tech Stack
- **Python 3.13.x**
- **OpenCV:** High-speed video I/O and bitwise frame merging.
- **MediaPipe Tasks:** Hand Landmarker (AI Vision Model).
- **NumPy:** Matrix manipulation for the coordinate drawing canvas.

## 📂 Project Structure
- `main.py`: The core application and gesture logic.
- `test_cam.py`: Hardware verification script for webcam access.
- `hand_landmarker.task`: The pre-trained AI model (MediaPipe).
- `README.md`: Project documentation.

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/kattabeknorbaev/aircanvas.git](https://github.com/kattabeknorbaev/aircanvas.git)
   cd aircanvas
