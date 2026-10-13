# ?? Python Practice — Computer Vision Projects

Two hand-tracking projects built with Python, MediaPipe and OpenCV that let you control games using gestures or your finger as a blade.

---

## Projects

| Project | File | Description |
|---|---|---|
| ?? Fruit Slice | `slice.py` | Webcam fruit-ninja game — swipe with your finger to slice fruits |
| ?? Gesture Game Controller | `Subway_surfers_hand.py` | Control Subway Surfers with hand gestures |

---

## ?? Fruit Slice — Webcam Edition

A hand-controlled **Fruit Ninja-style** game. Use your **index finger as a blade** through your webcam to slice flying fruits and dodge bombs.

### Features
- ??? Webcam-based hand tracking — your index fingertip IS the blade
- ?? 6 fruit types: Apple, Orange, Lemon, Watermelon, Plum, Strawberry
- ?? Bombs — slice one and it is instant game over
- ? Particle effects on every slice and explosion
- ?? Combo multiplier — chain slices to build combos
- ?? 3 lives — fruits that fall off screen cost a life
- ?? Smooth blade trail rendered in real-time
- ?? Live score, combo, and lives HUD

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

## ?? Subway Surfers — Hand Gesture Controller

Control **Subway Surfers** entirely with your hand using a webcam. Move your hand to jump, roll, and dodge — pinch to control the cursor.

### Features
- ??? Real-time hand tracking via MediaPipe
- ???????? Directional hand movement maps to arrow keys
- ?? Pinch (thumb + index) to move the cursor
- ?? Double pinch to double-click
- ?? Visual HUD with real-time action display and zone indicators
- ? Low-latency key injection via pyautogui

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
| ?? Pinch (thumb + index close) | **Move cursor** |
| ?? Double pinch | **Double click** |

### Configuration

| Variable | Default | Description |
|---|---|---|
| `smoothing` | `0.5` | Cursor smoothing (0 = instant, 1 = sluggish) |
| `cooldown` | `0.5s` | Minimum time between key presses |
| `double_click_window` | `0.4s` | Max gap between pinches for double-click |
| `BOX_*` | 40–60% of frame | Center neutral zone boundaries |

---

## ??? Tech Stack

| Technology | Purpose |
|---|---|
| MediaPipe | Hand landmark detection (21 keypoints) |
| OpenCV | Webcam capture and frame rendering |
| Pygame | Game window and rendering (Fruit Slice) |
| PyAutoGUI | Simulating keyboard/mouse input (Gesture Controller) |
| Python | Core language |

---

## ?? Notes

- Works best with **good lighting** and a **plain background**
- Make sure no other application is capturing the webcam before running
- Press **Q** to quit the gesture controller at any time

---

## ?? License

MIT License — feel free to use, modify, and share.
