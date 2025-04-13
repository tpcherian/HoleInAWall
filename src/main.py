from cmu_graphics import *
import cv2
import mediapipe as mp
import threading
from PIL import Image
from types import SimpleNamespace
import random

#dictionaries of body location of images
locationOneLocations = {'left_ear': (585,219), 'right_ear': (540,220), 'right_shoulder': (525,271),
                            'left_shoulder': (598,274), 'right_wrist': (397,284), 'left_wrist': (728,287)}
locationTwoLocations = {'left_ear': (533,244), 'right_ear': (592,245), 'right_shoulder': (508,310),
                            'left_shoulder': (616,310), 'right_wrist': (422,224), 'left_wrist': (696,222)}
locationFourLocations = {'left_ear': (600,298), 'right_ear': (565,286), 'right_shoulder': (550,333),
                            'left_shoulder': (607,356), 'right_wrist': (485,191), 'left_wrist': (694,453)}
locationFiveLocations = {'left_ear': (568,295), 'right_ear': (525,298), 'right_shoulder': (512,335),
                            'left_shoulder': (589,332), 'right_wrist': (422,244), 'left_wrist': (694,258)}
locationSixLocations = {'left_ear': (559,294), 'right_ear': (500,284), 'right_shoulder': (480,346),
                            'left_shoulder': (573,344), 'right_wrist': (438,179), 'left_wrist': (701,366)}


#images:
imageOne = CMUImage(Image.open("positionTwo.png"))
imageTwo = CMUImage(Image.open("positionOne.png"))
imageFour = CMUImage(Image.open("poseFour.png"))
imageFive = CMUImage(Image.open("poseFive.png"))
imageSix = CMUImage(Image.open("poseSix.png"))

posesLibrary = [{'name': 'Pose 1', 'image': imageOne, 'keypoints': locationOneLocations}, 
                {'name': 'Pose 2', 'image': imageTwo, 'keypoints': locationTwoLocations},
                {'name': 'Pose 4', 'image': imageFour, 'keypoints': locationFourLocations},
                {'name': 'Pose 5', 'image': imageFive, 'keypoints': locationFiveLocations},
                {'name': 'Pose 6', 'image': imageSix, 'keypoints': locationSixLocations}]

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
        #print(keypoints)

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

def distance(x0, x1, y0, y1):
    return ((x1-x0) ** 2 + (y1-y0) ** 2) ** 0.5

def getTimer(difficulty):
    if difficulty == 'Easy':
        return 15
    elif difficulty == 'Medium':
        return 10
    elif difficulty == 'Hard':
        return 5
    else:
        return 10
    
def drawPicture(app):
    if not app.pausing:
        drawImage(app.currentPose['image'], app.width/2 - 200, app.height/2 - 250, width=500, height=700)

def checkForCompletion(app): #chatgpt helped me with scaling
    if not poseData.keypoints or not poseData.dimensions:
        return False

    camWidth, camHeight = poseData.dimensions
    scaleX = app.width / camWidth
    scaleY = app.height / camHeight

    for bodyPart in app.currentPose['keypoints']:
        if bodyPart not in poseData.keypoints:
            return False  

        targetX, targetY = app.currentPose['keypoints'][bodyPart]
        rawX, rawY = poseData.keypoints[bodyPart]
        playerX = rawX * scaleX
        playerY = rawY * scaleY

        dist = distance(targetX, playerX, targetY, playerY)
        #print(f"{bodyPart}: dist = {int(dist)}")  

        if dist > 50:  
            return False

    return True



# ------------------ CMU Graphics  ------------------
def onAppStart(app):
    app.timerDelay = 50   # roughly 20 FPS
    app.image = None
    app.gameOver = False
    app.difficulty = 'easy'
    app.timer = getTimer(app.difficulty)
    app.stepCount = 0
    app.score = 0
    app.screen = 'home'
    app.currentPose = random.choice(posesLibrary)
    app.justScored = False
    app.pausing = False
    app.pauseCounter = 0

def onStep(app):
    if app.screen == 'game':
        if app.pausing:
            app.pauseCounter -= 1
            if app.pauseCounter <= 0:
                app.pausing = False
                app.currentPose = random.choice(posesLibrary)
        if not app.gameOver:
            if poseData.frame is not None:
                app.image = getCMUImage(poseData.frame)
            app.stepCount += 1
            if checkForCompletion(app):
                if not app.justScored:
                    app.score += 100
                    app.timer = getTimer(app.difficulty)
                    app.justScored = True
                    app.pausing = True
                    app.pauseCounter = 40
            else:
                app.justScored = False
            if app.stepCount % 20 == 0:
                app.timer -= 1
                if app.timer == 0:
                    app.gameOver = True


def redrawAll(app):
    if app.screen == 'home':
        drawRect(0, 0, app.width, app.height, fill="black")
        drawLabel("Hole in the Wall!", app.width/2, app.height/2 - 120, size=40, fill="white")
        buttonWidth, buttonHeight = 150, 50
        easyX = app.width/2 - buttonWidth/2
        easyY = app.height/2 - 20 - buttonHeight
        drawRect(easyX, easyY, buttonWidth, buttonHeight, fill="lightBlue", border="white")
        drawLabel("Easy", app.width/2, easyY + buttonHeight/2, size=20, fill="black")
        medY = app.height/2 - buttonHeight/2
        drawRect(easyX, medY, buttonWidth, buttonHeight, fill="lightBlue", border="white")
        drawLabel("Medium", app.width/2, medY + buttonHeight/2, size=20, fill="black")
        hardY = app.height/2 + 20
        drawRect(easyX, hardY, buttonWidth, buttonHeight, fill="lightBlue", border="white")
        drawLabel("Hard", app.width/2, hardY + buttonHeight/2, size=20, fill="black")
        return
    elif app.screen == 'game':
        # Draw the camera image if available.
        if app.image:
            drawImage(app.image, 0, 0, width=app.width, height=app.height)
        else:
            drawLabel('No image yet!', app.width/2, app.height/2, size=20, fill="red")

        # If keypoints are available and frame dimensions known, scale them to the current display size.
        if poseData.keypoints and poseData.dimensions:
            origWidth, origHeight = poseData.dimensions
            scaleX = app.width / origWidth
            scaleY = app.height / origHeight
            for (x, y) in poseData.keypoints.values():
                drawCircle(x * scaleX, y * scaleY, 5, fill='cyan')
        if not app.gameOver:
            drawLabel('Hole in the Wall!', app.width/2, 20, size=20, fill='white')
            # for i in locationOneLocations:
            #     x, y = locationOneLocations[i]
            #     drawCircle(x, y, 10, fill = 'yellow')
            drawLabel(app.timer, app.width - 50, 20, size = 20, fill = 'white')
            drawLabel(f'Score: {app.score}', app.width/2, 50, size=20, fill='white')
            #sizing images
            drawPicture(app)
        if app.gameOver:
            drawLabel('GAME OVER', app.width/2, app.height/2 - 20, size=40, fill='red')
            drawLabel(f'Score: {app.score}', app.width/2, app.height/2 - 50, size=40, fill='red')
            buttonWidth, buttonHeight = 100, 40
            buttonX = app.width/2 - buttonWidth/2
            buttonY = app.height/2 + 20
            drawRect(buttonX, buttonY, buttonWidth, buttonHeight, fill='lightBlue', border='black')
            drawLabel('Restart', app.width/2, buttonY + buttonHeight/2, size=20, fill='black')
        else:
            drawPicture(app)

def onMousePress(app, mouseX, mouseY):
    if app.screen == 'home':
        buttonWidth, buttonHeight = 150, 50
        easyX = app.width/2 - buttonWidth/2
        easyY = app.height/2 - 20 - buttonHeight
        medY = app.height/2 - buttonHeight/2
        hardY = app.height/2 + 20
        if easyX <= mouseX <= easyX + buttonWidth and easyY <= mouseY <= easyY + buttonHeight:
            app.difficulty = 'Easy'
        elif easyX <= mouseX <= easyX + buttonWidth and medY <= mouseY <= medY + buttonHeight:
            app.difficulty = 'Medium'
        elif easyX <= mouseX <= easyX + buttonWidth and hardY <= mouseY <= hardY + buttonHeight:
            app.difficulty = 'Hard'
        else:
            return
        app.timer = getTimer(app.difficulty)
        app.screen = 'game'

    elif app.screen == 'game':
        print(mouseX, mouseY)
        if app.gameOver:
            buttonWidth, buttonHeight = 100, 40
            buttonX = app.width/2 - buttonWidth/2
            buttonY = app.height/2 + 20
            if (buttonX <= mouseX <= buttonX + buttonWidth and 
                buttonY <= mouseY <= buttonY + buttonHeight):
                app.gameOver = False
                app.screen = 'home'
                app.stepCount = 0
                app.score = 0
                app.timer = getTimer(app.difficulty)
                app.currentPose = random.choice(posesLibrary)
                app.justScored = False
                app.pausing = False
                app.pauseCounter = 0

runApp(width=1024, height=768)

