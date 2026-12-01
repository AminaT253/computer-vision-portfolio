import cv2
import mediapipe as mp
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Gesture_recognition(Node):
    def __init__(self):
        super().__init__('gesture_recognition')
        self.publisher = self.create_publisher(String, '/gesture', 10)
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.5, min_tracking_confidence=0.5)
        self.mp_drawing = mp.solutions.drawing_utils
        self.cap = cv2.VideoCapture(0)
        self.timer = self.create_timer(0.1, self.process_frame)

    def classify_gesture(self, hand_landmarks):
        landmarks = hand_landmarks.landmark
        fingers = {'index': (8, 6), 'middle': (12, 10), 'ring': (16, 14), 'pinky': (20, 18)}
        extended = {}
        for finger, (tip, pip) in fingers.items():
            extended[finger] = landmarks[tip].y < landmarks[pip].y
        if all(extended.values()):
            return 'OPEN_PALM'
        if not any(extended.values()):
            return 'FIST'
        if extended['index'] and extended['middle'] and not extended['ring'] and not extended['pinky']:
            return 'PEACE'
        return 'UNKNOWN'

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            print('Connection Error')
            return
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        gesture = 'NO_HAND'
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                gesture = self.classify_gesture(hand_landmarks)
        msg = String()
        msg.data = gesture
        self.publisher.publish(msg)
        cv2.putText(frame, f'Gesture: {gesture}', (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow('ROS2 Gesture Recognition', frame)
        cv2.waitKey(1)

    def destroy_node(self):
        self.cap.release()
        cv2.destroyAllWindows()
        self.hands.close()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = Gesture_recognition()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
