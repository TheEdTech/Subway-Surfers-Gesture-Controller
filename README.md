# Python Practice — Computer Vision Projects

A collection of computer vision projects built with Python, MediaPipe and OpenCV — from gesture-controlled games to real-time eye-state detection with hardware integration.

---

## Projects

| Project | File | Description |
|---|---|---|
| Fruit Slice | `slice.py` | Webcam fruit-ninja game — swipe with your finger to slice fruits |
| Gesture Game Controller | `Subway_surfers_hand.py` | Control Subway Surfers with hand gestures |
| SmartBlink Alert | `SmartBlink Alert/main.py` | AI drowsiness detector — triggers an ESP32 buzzer when eyes are closed for 3+ seconds |

---

## Fruit Slice — Webcam Edition

A hand-controlled **Fruit Ninja-style** game. Use your **index finger as a blade** through your webcam to slice flying fruits and dodge bombs.

### Features
- Webcam-based hand tracking — your index fingertip IS the blade
- 6 fruit types: Apple, Orange, Lemon, Watermelon, Plum, Strawberry
- Bombs — slice one and it is instant game over
- Particle effects on every slice and explosion
- Combo multiplier — chain slices to build combos
- 3 lives — fruits that fall off screen cost a life
- Smooth blade trail rendered in real-time
- Live score, combo, and lives HUD

### How to Play
1. Launch the game — your webcam will open automatically
2. Hold your **index finger up** in front of the camera
3. **Swipe** through fruits to slice them — earn +10 points per fruit
4. **Avoid bombs** — hitting one ends the game immediately
5. Press **R** to restart after Game Over, **Escape** to quit

### Run

```bash
pip install pygame opencv-python mediapipe
python slice.py
```

### Controls

| Input | Action |
|---|---|
| Index finger movement | Control blade / slice fruits |
| **R** key | Restart after Game Over |
| **Escape** key | Quit game |

### Configuration

| Variable | Default | Description |
|---|---|---|
| `WIDTH / HEIGHT` | `1280 x 720` | Game window resolution |
| `FPS` | `60` | Target frame rate |
| Bomb chance | `22%` | Probability of a bomb spawning |
| `min_detection_confidence` | `0.65` | MediaPipe hand tracking sensitivity |

---

## Subway Surfers — Hand Gesture Controller

Control **Subway Surfers** entirely with your hand using a webcam. Move your hand to jump, roll, and dodge — pinch to control the cursor.

### Features
- Real-time hand tracking via MediaPipe
- Directional hand movement maps to arrow keys
- Pinch (thumb + index) to move the cursor
- Double pinch to double-click
- Visual HUD with real-time action display and zone indicators
- Low-latency key injection via pyautogui

### Run

```bash
pip install opencv-python mediapipe pyautogui
python Subway_surfers_hand.py
```

### Gesture Controls

| Gesture | Action |
|---|---|
| Hand above center box | **Jump** (?) |
| Hand below center box | **Roll** (?) |
| Hand left of center box | **Move Left** (?) |
| Hand right of center box | **Move Right** (?) |
| Pinch (thumb + index close) | **Move cursor** |
| Double pinch | **Double click** |

### Configuration

| Variable | Default | Description |
|---|---|---|
| `smoothing` | `0.5` | Cursor smoothing (0 = instant, 1 = sluggish) |
| `cooldown` | `0.5s` | Minimum time between key presses |
| `double_click_window` | `0.4s` | Max gap between pinches for double-click |
| `BOX_*` | 40–60% of frame | Center neutral zone boundaries |

---

## SmartBlink Alert — AI Eye Drowsiness Detector

A real-time **drowsiness detection system** that monitors your eyes via webcam and triggers a **hardware buzzer on an ESP32** when your eyes stay closed for 3 or more seconds. Built for driver safety and focus monitoring.

### Features
- Real-time face mesh tracking with MediaPipe (468 landmarks)
- **Eye Aspect Ratio (EAR)** algorithm to detect open/closed state
- Tracks both left and right eyes independently, averages the result
- Configurable **EAR threshold** and **closure duration** before alarm
- Sends serial commands (`OPEN` / `CLOSED`) to an **ESP32** over USB
- ESP32 controls a **physical buzzer** — alarm activates at 3 s, resets on eyes open
- Live HUD overlay: EAR value, eye state, closed timer, and buzzer status
- Graceful reset when face is lost from frame

### Hardware Required

| Component | Details |
|---|---|
| ESP32 dev board | Any variant (e.g. ESP32-WROOM-32) |
| Passive/active buzzer | Connected to ESP32 GPIO |
| USB cable | For serial communication with PC |
| Webcam | Any USB or built-in webcam |

### Run

```bash
pip install opencv-python mediapipe pyserial
```

> Set `ESP32_PORT` in `main.py` to match your COM port (e.g. `COM3`, `/dev/ttyUSB0`).

```bash
python "SmartBlink Alert/main.py"
```

### Serial Test Utility

Use `serial_test.py` to manually send `OPEN` / `CLOSED` commands to the ESP32 to verify your wiring and firmware before running the full system:

```bash
python "SmartBlink Alert/serial_test.py"
```

```
Enter OPEN or CLOSED: CLOSED
Sent: CLOSED
Enter OPEN or CLOSED: OPEN
Sent: OPEN
Enter OPEN or CLOSED: EXIT
```

### Configuration

| Variable | Default | Description |
|---|---|---|
| `ESP32_PORT` | `COM20` | Serial port of the connected ESP32 |
| `BAUD_RATE` | `115200` | Serial baud rate |
| `EAR_THRESHOLD` | `0.22` | EAR value below which eyes are considered closed |
| `CLOSED_TIME` | `3.0 s` | Duration eyes must stay closed before alarm triggers |
| `min_detection_confidence` | `0.5` | MediaPipe face detection sensitivity |
| `min_tracking_confidence` | `0.5` | MediaPipe landmark tracking sensitivity |

### How It Works

1. MediaPipe detects 468 face landmarks per frame
2. 6 specific landmarks per eye are used to compute the **Eye Aspect Ratio (EAR)**
3. `EAR = (vertical_1 + vertical_2) / (2 × horizontal)` — drops sharply when eyes close
4. If EAR stays below `0.22` for **3 continuous seconds**, `CLOSED\n` is sent over serial
5. ESP32 receives the command and activates the buzzer
6. As soon as eyes open, `OPEN\n` is sent and the buzzer turns off

---

## Tech Stack

| Technology | Purpose |
|---|---|
| MediaPipe | Hand landmark detection (21 keypoints) + Face Mesh (468 landmarks) |
| OpenCV | Webcam capture and frame rendering |
| Pygame | Game window and rendering (Fruit Slice) |
| PyAutoGUI | Simulating keyboard/mouse input (Gesture Controller) |
| PySerial | Serial communication with ESP32 (SmartBlink Alert) |
| ESP32 | Microcontroller driving the hardware buzzer (SmartBlink Alert) |
| Python | Core language |

---

## Notes

- Works best with **good lighting** and a **plain background**
- Make sure no other application is capturing the webcam before running
- Press **Q** to quit the gesture controller at any time
- For SmartBlink Alert, update `ESP32_PORT` to match your system before running
- Use `serial_test.py` to verify ESP32 connection independently

---

## License

MIT License — feel free to use, modify, and share.
