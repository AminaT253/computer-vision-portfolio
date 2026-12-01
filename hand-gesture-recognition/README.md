# Hand Gesture Recognition with ROS 2
A webcam-based ROS 2 Python node using OpenCV and MediaPipe hand landmarks.

## Method
The node tracks one hand and compares the vertical coordinates of four fingertips and proximal interphalangeal joints. It classifies OPEN_PALM, FIST, PEACE, UNKNOWN and NO_HAND, displays landmarks and publishes a std_msgs/msg/String on /gesture using a 0.1-second timer.

## Run
Use a sourced ROS 2 environment with rclpy and std_msgs and a compatible Python environment containing OpenCV and a MediaPipe release that supports the legacy mp.solutions.hands API.
```bash
python3 gesture_recognition.py
```
In another sourced terminal:
```bash
ros2 topic echo /gesture
```
Press Ctrl+C to stop. The rule-based classifier assumes an upright hand and does not check the thumb. Recognition may vary with hand orientation and lighting.
