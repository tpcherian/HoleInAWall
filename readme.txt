Our project is named "Hole in the Wall" and was created using Python. The objective of our game is to match 
the sillouette with the shape of your body before the timmer runs out. Each level will have a random image
and the player has a set time depending on the difficultly they choose beforehand. If the player is
successful in being within the sillouette they will be awarded 100 points and will advance to another
random image. This will continue until the player is unable to match the sillouete within the givin time 
which in that case would result in game over displaying your final score. To complete the project, we used
a few different resources. These include:

- cmu_graphics to design home/game screens
- opencv-Python to use frames from the camera
- mediapipe to detect poses in camera
- Pillow for image loading
-Threading used to keep graphics and camera in a separate thread so they can work together on one output screen
-SimpleNameSpace() to store location of body parts

Link to video:
https://www.youtube.com/watch?v=n77B6UHDK9M
