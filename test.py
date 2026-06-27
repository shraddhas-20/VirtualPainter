import cv2
import mediapipe as mp

print("OpenCV:", cv2.__version__)
print("MediaPipe:", mp.__version__)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print(" Camera could not be opened.")
else:
    print("Camera is working!")

cap.release()