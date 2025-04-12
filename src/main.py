from cmu_graphics import * 
import cv2
import mediapipe as mp
#lines 5-41 from chatgpt
# Initialize MediaPipe pose
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
pose = mp_pose.Pose()

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process the frame and detect pose
    results = pose.process(rgb)

    # Draw pose landmarks
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )
        landmarks = results.pose_landmarks.landmark
        height, width, _ = frame.shape

        keypoints = {}
    for idx, lm in enumerate(landmarks):
        x = int(lm.x * width)
        y = int(lm.y * height)
        name = mp_pose.PoseLandmark(idx).name.lower()  # e.g., 'left_knee'
        keypoints[name] = (x, y)

    print(keypoints)
    # Show the frame
    cv2.imshow('Webcam Pose Detection', frame)

    # Exit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release everything
cap.release()
cv2.destroyAllWindows()
