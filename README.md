# Hole in the Wall

A webcam-controlled Python game where players match body poses to on-screen silhouettes before time runs out. OpenCV captures the camera feed, MediaPipe estimates body landmarks, and CMU Graphics renders the game.

[Watch the project demo](https://www.youtube.com/watch?v=n77B6UHDK9M)

<img src="holeinthewall.png" alt="Hole in the Wall title artwork" width="720">

## Gameplay

- **One player:** match a randomly selected pose before the countdown ends. Each successful pose earns 100 points.
- **Difficulty settings:** Easy gives 15 seconds per pose, Medium 10 seconds, and Hard 5 seconds.
- **Two players:** players take turns completing five poses; the shorter completion time wins.
- **Calibration:** align with the reference pose before the game begins.
- **Feedback:** sound effects, confetti, and a gallery of captured poses accompany gameplay.

The pose-matching logic scales detected camera coordinates into the game canvas and checks the distance between selected body landmarks and each silhouette's target points.

## Technology

| Tool | Role |
| --- | --- |
| Python | Game state, timing, scoring, and event handlers |
| OpenCV | Webcam capture and frame processing |
| MediaPipe Pose | Body-landmark detection |
| CMU Graphics | Drawing and the interactive application loop |
| Pillow | Image loading and frame conversion |
| Pygame | Background music and sound effects |

Camera processing runs in a background thread while the graphics loop handles gameplay and rendering.

## Run locally

The repository includes a bundled CMU Graphics runtime for **macOS and Windows with Python 3.8–3.12**. Use **Python 3.11** for the setup below. A webcam and an available audio device are required.

```bash
git clone https://github.com/tpcherian/HoleInAWall.git
cd HoleInAWall
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install "mediapipe==0.10.21" pillow pygame
python src/main.py
```

On Windows, create the environment with `py -3.11 -m venv .venv` and activate it with `.venv\Scripts\activate`.

MediaPipe 0.10.21 is used here for its legacy `mp.solutions.pose` API and includes an OpenCV dependency. [Release files are available for Python 3.9–3.12.](https://pypi.org/project/mediapipe/0.10.21/) Run the launch command from the **repository root**, because images and audio are loaded using relative paths.

Allow camera access if your operating system requests it. Stand far enough back for the required body landmarks to fit in the camera frame, choose a mode, and follow the calibration prompt.

### Compatibility notes

- The bundled graphics loader rejects Python 3.13 and newer and does not support Linux.
- Installing a different MediaPipe release may require migrating from the legacy pose API.
- A camera that cannot be opened causes the current program to exit; audio initialization also depends on the local machine.
- The source was reviewed and parsed during the documentation update. Live webcam gameplay and this full dependency setup were not re-tested.

## Team and contributions

This was a three-person **15-112** course project at Carnegie Mellon University, created by **Thomas, Luke, and Srikar**.

Thomas's documented contributions include:

- Aligning detected body landmarks with the reference poses and fixing an inverted camera view.
- Helping implement the initial camera tracking and required-landmark checks.
- Building two-player mode with Luke, including timers and game logic.
- Improving calibration/timer behavior, game-screen graphics, and successful-pose confetti.

See [contributions.txt](contributions.txt) for the original breakdown of each team member's work. Camera integration, gameplay, visuals, and other components were shared across the team.

## Files and credits

| Path | Contents |
| --- | --- |
| `src/main.py` | Camera pipeline, pose matching, game state, and screens |
| `src/cmu_graphics/` | Bundled course graphics runtime and dependencies |
| Root `.png` files | Silhouettes, title artwork, and visual effects |
| Root `.wav` files | Background music and success sound |
| `readme.txt` | Original project overview and demo link |
| `contributions.txt` | Team contributions |
| `citations.txt` | Source and AI-assistance acknowledgments |
| `video-demo.txt` | Additional project recording link |

The original project acknowledges ChatGPT assistance for parts of the camera/MediaPipe integration, coordinate scaling, image work, color blending, and sound setup. Code comments preserve more specific acknowledgments. Background music is credited in [citations.txt](citations.txt).
