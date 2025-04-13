from cmu_graphics import *
import cv2
import mediapipe as mp
import threading
from PIL import Image
from types import SimpleNamespace

# Global container for sharing data between threads.
poseData = SimpleNamespace(keypoints={}, frame=None, dimensions=(640,480))

# ------------------ Initialize MediaPipe ------------------
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
# You can adjust the detection and tracking confidence if needed.
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

# ------------------ Start the Webcam ------------------
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open the webcam.")
    exit()

def cameraThread():
    # Continuously capture frames, detect pose, and update shared data.
    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        # Get the original frame dimensions.
        height, width, _ = frame.shape
        poseData.dimensions = (width, height)

        # Convert the frame from BGR to RGB.
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame to detect pose landmarks.
        results = pose.process(rgb)
        keypoints = {}

        if results.pose_landmarks:
            # (Optional) Draw landmarks on the original frame for debugging:
            mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
            landmarks = results.pose_landmarks.landmark

            for idx, lm in enumerate(landmarks):
                # Convert normalized coordinates to pixel positions.
                x = int(lm.x * width)
                y = int(lm.y * height)
                # Landmark name (like "left_shoulder", "right_knee", etc.)
                name = mp_pose.PoseLandmark(idx).name.lower()
                keypoints[name] = (x, y)

        # Update the shared data.
        poseData.keypoints = keypoints
        poseData.frame = rgb

        # Print the keypoints to the console.
        print(keypoints)

# Start the camera capture in a daemon thread.
threading.Thread(target=cameraThread, daemon=True).start()

# ------------------ Helpers for CMU Graphics ------------------
def getCMUImage(frame):
    """
    Convert an RGB numpy array to a CMU Graphics image
    (using Pillow to convert first to a PIL image).
    """
    if frame is None:
        return None
    pilImg = Image.fromarray(frame)
    return CMUImage(pilImg)

def drawShape(app):
    pass

# ------------------ CMU Graphics Callbacks ------------------
def onAppStart(app):
    app.timerDelay = 50   # roughly 20 FPS
    app.image = None
    app.gameOver = False
    app.timer = 10
    app.stepCount = 0
    app.score = 0
def onStep(app):
    if not app.gameOver:
        if poseData.frame is not None:
            app.image = getCMUImage(poseData.frame)
        app.stepCount += 1
        if app.stepCount % 20 == 0:
            app.timer -= 1
            if app.timer == 0:
                app.gameOver = True

def redrawAll(app):
    # Draw the camera image if available.
    if app.image:
        drawImage(app.image, 0, 0, width=app.width, height=app.height)
    else:
        drawLabel('No image yet!', app.width/2, app.height/2, size=20, fill="red")

    # If keypoints are available and frame dimensions known,
    # scale them to the current display size.
    if poseData.keypoints and poseData.dimensions:
        origWidth, origHeight = poseData.dimensions
        scaleX = app.width / origWidth
        scaleY = app.height / origHeight
        for (x, y) in poseData.keypoints.values():
            drawCircle(x * scaleX, y * scaleY, 5, fill='cyan')
    if not app.gameOver:
        drawLabel('Hole in the Wall!', app.width/2, 20, size=20, fill='white')
        drawLabel(app.timer, app.width - 50, 20, size = 20, fill = 'white')
        drawLabel(f'Score: {app.score}', app.width/2, 50, size=20, fill='white')
    if app.gameOver:
        drawLabel('GAME OVER', app.width/2, app.height/2 - 20, size=40, fill='red')
        drawLabel(f'Score: {app.score}', app.width/2, app.height/2 - 50, size=40, fill='red')
        buttonWidth, buttonHeight = 100, 40
        buttonX = app.width/2 - buttonWidth/2
        buttonY = app.height/2 + 20
        drawRect(buttonX, buttonY, buttonWidth, buttonHeight, fill='lightBlue', border='black')
        drawLabel('Restart', app.width/2, buttonY + buttonHeight/2, size=20, fill='black')
    else:
        drawShape(app)

def onMousePress(app, mouseX, mouseY):
    if app.gameOver:
        buttonWidth, buttonHeight = 100, 40
        buttonX = app.width/2 - buttonWidth/2
        buttonY = app.height/2 + 20
        if (buttonX <= mouseX <= buttonX + buttonWidth and 
            buttonY <= mouseY <= buttonY + buttonHeight):
            app.gameOver = False
            app.timer = 10
            app.stepCount = 0

runApp()
