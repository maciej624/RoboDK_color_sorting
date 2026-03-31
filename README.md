# 🤖 RoboDK Vision Sorting: OpenCV + ABB IRB 1200

![Project Demo](demo.gif)

## 📌 Overview
This is a robotics project demonstrating the integration of **Computer Vision (OpenCV)** with **Robot Simulation (RoboDK)**. 
The system uses a standard laptop webcam to detect the color of an object (Red, Green, or Blue) in real-time. Based on the detected color, a Python script commands an simulated ABB IRB 1200 robot arm to pick up a cube and sort it into the corresponding colored bin.

## ✨ Features
* **Real-time Color Detection:** Utilizes OpenCV and HSV color space masking to reliably identify red, green, and blue objects.
* **Mirror View:** The webcam feed is flipped horizontally for a more intuitive, mirror-like user interaction.
* **RoboDK API Integration:** Controls a simulated robot arm, gripper (RobotiQ 2F-85), and dynamic objects (cubes) directly from Python.
* **Automated Pick & Place:** The robot dynamically selects the correct drop-off target based on the live camera input.

## 🛠️ Tech Stack
* **Simulation Environment:** RoboDK
* **Programming Language:** Python 3
* **Libraries:** * `opencv-python` (Vision)
  * `numpy` (Array operations & color masking)
  * `robodk` (Robot API)

## 🚀 How to Run
1. Clone this repository to your local machine.
2. Install the required Python libraries:
   ```bash
   pip install robodk opencv-python numpy
