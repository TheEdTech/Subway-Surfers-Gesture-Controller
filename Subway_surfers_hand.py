import cv2
import mediapipe as mp
import pyautogui
import time
import math

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0  # removes delay between pyautogui calls

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 0.5
last_action = None

# Pinch / click state
pinch_active = False
last_pinch_time = 0
pinch_count = 0
double_click_window = 0.4  # seconds between two pinches to count as double click

# Smoothing for cursor
smooth_x = 0
smooth_y = 0
smoothing = 0.5  # 0 = no smoothing, 1 = too laggy

def send_key(key, action_name):
    global last_action_time, last_action
    if action_name != last_action:
        pyautogui.press(key)
        last_action_time = time.time()
        last_action = action_name
        return action_name
    return action_name

def get_distance(lm, p1, p2, w, h):
    x1, y1 = int(lm[p1].x * w), int(lm[p1].y * h)
    x2, y2 = int(lm[p2].x * w), int(lm[p2].y * h)
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# --- Center box boundaries ---
BOX_LEFT   = 0.40
BOX_RIGHT  = 0.60
BOX_TOP    = 0.35
BOX_BOTTOM = 0.65

# Screen size for mouse mapping
screen_w, screen_h = pyautogui.size()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    action = "None"

    bx1 = int(BOX_LEFT   * w)
    bx2 = int(BOX_RIGHT  * w)
    by1 = int(BOX_TOP    * h)
    by2 = int(BOX_BOTTOM * h)

    if results.multi_hand_landmarks:
        hand_lm = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand_lm, mp_hands.HAND_CONNECTIONS)

        # Index tip = 8, Thumb tip = 4
        index_x = hand_lm.landmark[8].x
        index_y = hand_lm.landmark[8].y
        thumb_x = hand_lm.landmark[4].x
        thumb_y = hand_lm.landmark[4].y

        # Midpoint between thumb and index
        mid_x = (index_x + thumb_x) / 2
        mid_y = (index_y + thumb_y) / 2

        ix = int(index_x * w)
        iy = int(index_y * h)
        tx = int(thumb_x * w)
        ty = int(thumb_y * h)
        mx = int(mid_x * w)
        my = int(mid_y * h)

        # Draw thumb and index dots
        cv2.circle(frame, (ix, iy), 10, (0, 255, 255), -1)   # index - yellow
        cv2.circle(frame, (tx, ty), 10, (255, 0, 255), -1)   # thumb - purple
        cv2.circle(frame, (mx, my), 8,  (255, 255, 255), -1) # midpoint - white

        # Draw line between them
        pinch_dist = get_distance(hand_lm.landmark, 4, 8, w, h)
        line_color = (0, 255, 0) if pinch_dist < 40 else (255, 0, 255)
        cv2.line(frame, (tx, ty), (ix, iy), line_color, 2)
        cv2.putText(frame, f"dist:{int(pinch_dist)}", (tx, ty - 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, line_color, 1)

        now = time.time()

        # --- Pinch detection ---
        if pinch_dist < 40:
            # Only move cursor while pinching
            mouse_x = int(mid_x * screen_w)
            mouse_y = int(mid_y * screen_h)
            smooth_x = smooth_x * smoothing + mouse_x * (1 - smoothing)
            smooth_y = smooth_y * smoothing + mouse_y * (1 - smoothing)
            pyautogui.moveTo(smooth_x, smooth_y)
            action = "CURSOR 🖱️"

            if not pinch_active:
                pinch_active = True

                if (now - last_pinch_time) < double_click_window and last_pinch_time != 0:
                    # Second pinch = double click
                    pyautogui.doubleClick()
                    action = "DOUBLE CLICK ✅"
                    pinch_count = 0
                    last_pinch_time = 0
                else:
                    # First pinch — start timer
                    pinch_count = 1
                    last_pinch_time = now

        else:
            # Fingers open — reset pinch, do NOT move mouse at all
            pinch_active = False

        # --- Game gesture detection (only when NOT pinching) ---
        if pinch_dist >= 40:
            wrist_x = hand_lm.landmark[8].x
            wrist_y = hand_lm.landmark[8].y

            wx = int(wrist_x * w)
            wy = int(wrist_y * h)
            cv2.circle(frame, (wx, wy), 12, (0, 255, 255), -1)

            if wrist_y < BOX_TOP:
                action = send_key("up", "JUMP ↑")
            elif wrist_y > BOX_BOTTOM:
                action = send_key("down", "ROLL ↓")
            elif wrist_x < BOX_LEFT:
                action = send_key("left", "LEFT ←")
            elif wrist_x > BOX_RIGHT:
                action = send_key("right", "RIGHT →")
            else:
                last_action = None
                action = "None"

    # --- Draw center box ---
    if action == "DOUBLE CLICK ✅":
        box_color = (255, 255, 255)   # white on double click
    elif action == "CURSOR 🖱️":
        box_color = (255, 255, 0)     # yellow when moving cursor
    elif action == "None":
        box_color = (0, 255, 0)       # green when neutral
    else:
        box_color = (0, 140, 255)     # orange when game action

    cv2.rectangle(frame, (bx1, by1), (bx2, by2), box_color, 2)

    # Zone labels
    cv2.putText(frame, "CENTER", (bx1 + 10, by1 + 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, box_color, 1)
    cv2.putText(frame, "JUMP",   (bx1 + 10, by1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 140, 255), 1)
    cv2.putText(frame, "ROLL",   (bx1 + 10, by2 + 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 140, 255), 1)
    cv2.putText(frame, "L",      (bx1 - 25, h // 2),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 140, 255), 2)
    cv2.putText(frame, "R",      (bx2 + 8,  h // 2),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 140, 255), 2)

    # Pinch hint
    cv2.putText(frame, "Pinch=Move  DoublePinch=Click", (10, h - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)

    # HUD
    cv2.rectangle(frame, (0, 0), (w, 60), (0, 0, 0), -1)
    cv2.putText(frame, f"Action: {action}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 0), 2)

    cv2.imshow("Subway Surfers - Hand Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()