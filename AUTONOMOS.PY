from ultralytics import YOLO
from picamera2 import Picamera2
from gpiozero import Motor, Servo, PWMOutputDevice
import time
import cv2
import numpy as np

class AutonomousCar:
    def _init_(self):
        # Motor pins to L298N
        self.motor_left = Motor(forward=17, backward=18)
        self.motor_right = Motor(forward=22, backward=23)

        # PWM pins for speed control (connect to ENA and ENB on L298N)
        self.pwm_left = PWMOutputDevice(19)  # GPIO 19 to ENA
        self.pwm_right = PWMOutputDevice(26)  # GPIO 26 to ENB

        # Servo pin for steering
        self.servo = Servo(24)
        self.servo.mid()  # Center servo initially

        # Initialize Pi Camera
        self.picam2 = Picamera2()
        config = self.picam2.create_preview_configuration(main={"format": 'XRGB8888', "size": (640, 480)})
        self.picam2.configure(config)
        self.picam2.start()

        # Load lightweight YOLOv8n model
        self.model = YOLO("yolov8n.pt")

        self.speed_delay = 0.1  # Delay for controlling speed behavior

    def detect_and_act(self, frame):
        results = self.model(frame)
        annotated_frame = results[0].plot()

        if len(results[0].boxes) > 0:
            box = results[0].boxes.xyxy[0]
            xmin, ymin, xmax, ymax = box.tolist()
            mid_x = (xmin + xmax) / 2
            width = xmax - xmin

            # Adjust speed based on obstacle width (closer = wider = slower)
            speed = max(0.3, 1.0 - width / 640)  # Scale speed between 0.3 and 1.0
            self.pwm_left.value = speed
            self.pwm_right.value = speed

            # Steering logic based on obstacle position
            if mid_x < 213:  # Obstacle on left side
                self.servo.min()
                self.motor_left.forward()
                self.motor_right.backward()
            elif mid_x > 426:  # Obstacle on right side
                self.servo.max()
                self.motor_left.backward()
                self.motor_right.forward()
            else:
                self.servo.mid()
                self.motor_left.backward()
                self.motor_right.backward()
        else:
            # No obstacle - stop motors
            self.pwm_left.value = 0
            self.pwm_right.value = 0
            self.motor_left.stop()
            self.motor_right.stop()
            self.servo.mid()

        time.sleep(self.speed_delay)
        return annotated_frame

    def run(self):
        print("Starting Autonomous Car. Press 'q' to quit.")
        try:
            while True:
                frame = self.picam2.capture_array()
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                annotated = self.detect_and_act(frame)

                cv2.imshow("Autonomous Car Camera View", annotated)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        finally:
            print("Stopping Motors and cleaning up.")
            self.pwm_left.value = 0
            self.pwm_right.value = 0
            self.motor_left.stop()
            self.motor_right.stop()
            self.servo.mid()
            self.picam2.stop()
            cv2.destroyAllWindows()

if _name_ == "_main_":
    car = AutonomousCar()
    car.run()
