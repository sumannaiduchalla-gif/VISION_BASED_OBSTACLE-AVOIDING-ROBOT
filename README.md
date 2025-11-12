# VISION_BASED_OBSTACLE-AVOIDING-ROBOT
Raspberry Pi Vision-Based Autonomous Car
An edge-AI powered, vision-based autonomous robot using Raspberry Pi 4B, Pi Camera v1.3, L298N motor driver, YOLOv8 (Ultralytics), and Python. The project features real-time obstacle avoidance by dividing the camera view into left, center, and right regions, enabling the robot to intelligently steer and adjust speed according to the location of obstacles.

Features
Object Detection: Uses YOLOv8 (Ultralytics) to detect obstacles in the camera feed.

Smart Navigation: Camera frame is divided into left, center, and right zones. The car makes steering decisions based on which region obstacles are detected in.

Motor & Servo Control: Uses L298N driver + PWM for variable speed control and a servo for steering.

Automatic Speed Regulation: Dynamically reduces speed when obstacles are close.

Modular Python Code: Clear, class-based structure for easy extension.

Hardware Requirements
Raspberry Pi 4B

Pi Camera (version 1.3 compatible, CSI connection)

L298N Motor Driver

2 x DC Motors (connected to L298N)

1 x Servo Motor (steering)

Power Bank (for stable Pi supply)

Battery Pack (for motors)

Jumper wires, breadboard or custom PCB

GPIO Pin Connections
Raspberry Pi Pin	L298N/Servo/Cam Usage
GPIO 17	L298N IN1
GPIO 18	L298N IN2
GPIO 22	L298N IN3
GPIO 23	L298N IN4
GPIO 19 (PWM)	L298N ENA
GPIO 26 (PWM)	L298N ENB
GPIO 24 (PWM)	Servo Signal
Pi Camera Port	Pi Camera Ribbon
Software Requirements
Raspberry Pi OS (Trixie or compatible)

Python 3.8+

Ultralytics (YOLOv8)

picamera2

gpiozero

OpenCV, numpy

Install Dependencies
bash
# Clone your repo and cd into it
git clone https://github.com/yourusername/your_autonomous_car_repo.git
cd your_autonomous_car_repo

# Create venv (with system packages for libcamera picamera2)
python3 -m venv --system-site-packages venv
source venv/bin/activate

# Install packages
pip install ultralytics gpiozero opencv-python numpy
Usage
Connect your hardware as described above.

Activate your environment:

bash
source venv/bin/activate
Run the main script:

bash
python3 autonomous_car.py
View live camera and debugging info in the OpenCV window.

Press 'q' to exit and safely stop the car.

Project Structure
text
autonomous_car.py   # Main executable script
README.md           # This file
Credits
YOLOv8 Ultralytics

Raspberry Pi Foundation

OpenCV, gpiozero, picamera2

