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

        keypoints = {
            'left_shoulder': (int(landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER].x * width),
                              int(landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER].y * height)),
            'right_shoulder': (int(landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER].x * width),
                               int(landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER].y * height)),
            'left_elbow': (int(landmarks[mp_pose.PoseLandmark.LEFT_ELBOW].x * width),
                           int(landmarks[mp_pose.PoseLandmark.LEFT_ELBOW].y * height)),
            'right_elbow': (int(landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW].x * width),
                            int(landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW].y * height)),
            'left_wrist': (int(landmarks[mp_pose.PoseLandmark.LEFT_WRIST].x * width),
                           int(landmarks[mp_pose.PoseLandmark.LEFT_WRIST].y * height)),
            'right_wrist': (int(landmarks[mp_pose.PoseLandmark.RIGHT_WRIST].x * width),
                            int(landmarks[mp_pose.PoseLandmark.RIGHT_WRIST].y * height)),
        }

        print(keypoints)  # Optional: See output in console

    # Show the frame
    cv2.imshow('Webcam Pose Detection', frame)

    # Exit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release everything
cap.release()
cv2.destroyAllWindows()
