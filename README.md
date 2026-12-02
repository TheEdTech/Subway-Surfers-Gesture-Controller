# Subway Surfers Hand Gesture Controller

A Python webcam controller that uses MediaPipe to track your hand and PyAutoGUI to send keyboard and mouse inputs to Subway Surfers. OpenCV shows the hand landmarks, the neutral zone, and the current action.

## Setup

Install the dependencies and run the controller from the repository folder.

```bash
python -m pip install opencv-python mediapipe pyautogui
python Subway_surfers_hand.py
```

Open Subway Surfers separately. Once the webcam window opens, focus the game window so it receives the arrow keys. To quit, focus the webcam window and press **Q**.

## Controls

| Gesture | Action |
| --- | --- |
| Move your index fingertip above the center box | Jump (Up arrow) |
| Move your index fingertip below the center box | Roll (Down arrow) |
| Move your index fingertip left or right of the center box | Change lanes (Left or Right arrow) |
| Bring your thumb and index finger together | Move the cursor |
| Pinch twice within 0.4 seconds | Double-click |

Return your fingertip to the center box before repeating the same direction.

## License

MIT License.
